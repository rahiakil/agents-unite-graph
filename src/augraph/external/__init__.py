"""External history for the sentiment graph.

Rows use source_class ``external:<name>@<version>`` and ``use_in_analysis`` false.
They are not Agents Unite ledger claims. The nightly rebuild does not load them.
"""

from augraph.external.records import source_class

__all__ = ["source_class"]
