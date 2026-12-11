"""Strategy interface. ``weights`` may use only information known at that session's close."""

from __future__ import annotations

from augraph.backtest.panel import Panel


class Strategy:
    id = ""
    name = ""

    def param_grid(self) -> list[dict]:
        return [{}]

    def weights(self, panel: Panel, params: dict):
        raise NotImplementedError
