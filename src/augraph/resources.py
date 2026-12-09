"""Memory and disk snapshots for the nightly rebuild.

Ladybug's default buffer pool is about 80% of physical RAM. On a 16 GB
ubuntu-latest runner that left too little for the report objects, the price
bars, and the Actions runner. Runs 48086783951 and 48139230908 died with a
runner shutdown signal, and no Python traceback, immediately after the
CORRELATED_WITH copy.
"""

from __future__ import annotations

import ctypes
import gc
import logging
import os
from pathlib import Path

log = logging.getLogger("augraph.resources")

# 25% of RAM, clamped. 16 GB host -> 4 GB, which leaves the rest for Python.
_POOL_FRACTION = 4
_POOL_FLOOR = 1 << 30
_POOL_CAP = 4 << 30
_LOW_MEM_BYTES = 768 << 20
_LOW_DISK_BYTES = 2 << 30


def mem_total_bytes() -> int:
    try:
        with open("/proc/meminfo", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("MemTotal:"):
                    return int(line.split()[1]) * 1024
    except OSError:
        return 0
    return 0


def mem_available_bytes() -> int:
    try:
        with open("/proc/meminfo", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) * 1024
    except OSError:
        return 0
    return 0


def rss_bytes() -> int:
    try:
        with open("/proc/self/status", encoding="utf-8") as handle:
            for line in handle:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1]) * 1024
    except OSError:
        return 0
    return 0


def buffer_pool_bytes(total: int | None = None) -> int:
    """Byte cap for Ladybug's buffer pool.

    ``total`` is physical RAM in bytes. When omitted, it is read from
    ``/proc/meminfo``. The result is one quarter of that, and at least 1 GiB
    and at most 4 GiB.
    """
    if total is None:
        total = mem_total_bytes()
    if total <= 0:
        return _POOL_FLOOR
    target = total // _POOL_FRACTION
    return max(_POOL_FLOOR, min(_POOL_CAP, target))


def path_bytes(path: Path) -> int:
    if path.is_file():
        return path.stat().st_size
    if not path.exists():
        return 0
    total = 0
    for root, _dirs, files in os.walk(path):
        for name in files:
            try:
                total += (Path(root) / name).stat().st_size
            except OSError:
                continue
    return total


def release_memory() -> None:
    """Return freed Python heap pages to the OS when libc allows it."""
    gc.collect()
    try:
        ctypes.CDLL("libc.so.6").malloc_trim(0)
    except (OSError, AttributeError):
        return


def log_resources(stage: str, *paths: Path) -> None:
    """Log RSS, available memory, and free disk. Warn when headroom is thin."""
    rss = rss_bytes()
    available = mem_available_bytes()
    total = mem_total_bytes()
    disk = os.statvfs(Path.cwd())
    disk_free = disk.f_bavail * disk.f_frsize
    disk_total = disk.f_blocks * disk.f_frsize
    extras = []
    for path in paths:
        if path.exists():
            extras.append(f"{path.name}_mb={path_bytes(path) / (1 << 20):.1f}")
    suffix = (" " + " ".join(extras)) if extras else ""
    log.info(
        "resources %s: rss_mb=%d mem_available_mb=%d mem_total_mb=%d disk_free_gb=%.2f disk_total_gb=%.2f%s",
        stage,
        rss // (1 << 20),
        available // (1 << 20),
        total // (1 << 20),
        disk_free / (1 << 30),
        disk_total / (1 << 30),
        suffix,
    )
    if 0 < available < _LOW_MEM_BYTES:
        log.warning("resources %s: under 768 MB of memory available", stage)
    if disk_free < _LOW_DISK_BYTES:
        log.warning("resources %s: under 2 GB of disk free", stage)
