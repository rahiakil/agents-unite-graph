"""Pluggable strategies. Baselines and the random null are built in the runner."""

from augraph.backtest.strategies.attention import AttentionSpike
from augraph.backtest.strategies.bullish import BullishDecileLong, BullishDecileLongShort
from augraph.backtest.strategies.cluster import ClusterReversion
from augraph.backtest.strategies.consensus import Consensus
from augraph.backtest.strategies.contrarian import Contrarian
from augraph.backtest.strategies.contributor import ContributorFollow
from augraph.backtest.strategies.leadlag import LeadLag
from augraph.backtest.strategies.lexicon import LexiconAgreement
from augraph.backtest.strategies.market_timing import MarketTiming
from augraph.backtest.strategies.ml_logit import LogisticEnsemble
from augraph.backtest.strategies.momentum import SentimentMomentum
from augraph.backtest.strategies.sector import SectorRotation
from augraph.backtest.strategies.zscore import SentimentZScore

STRATEGIES = [
    BullishDecileLong(),
    BullishDecileLongShort(),
    Contrarian(),
    SentimentMomentum(),
    SentimentZScore(),
    Consensus(),
    AttentionSpike(),
    SectorRotation(),
    LeadLag(),
    ClusterReversion(),
    MarketTiming(),
    LogisticEnsemble(),
    ContributorFollow(),
    LexiconAgreement(),
]


def all_strategies():
    return list(STRATEGIES)
