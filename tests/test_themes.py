from augraph.comention import company_aliases, text_mentions
from augraph.themes import match_themes


def test_theme_rules_hit_the_named_examples():
    assert any(rule.name == "regulation" for rule in match_themes("SEC probe looks at accounting"))
    assert any(rule.name == "rates" for rule in match_themes("Fed signals a rate cut"))
    assert any(rule.name == "tariffs" for rule in match_themes("New tariffs on chips"))
    assert any(rule.name == "ai_capex" for rule in match_themes("Hyperscaler AI capex keeps climbing"))
    assert match_themes("The cafeteria menu changed") == []


def test_bare_word_ticker_is_not_a_mention():
    assert text_mentions("ALL the analysts agree", "ALL", []) is False
    assert text_mentions("Watch $ALL into the print", "ALL", []) is True
    assert text_mentions("Target the gains", "TGT", company_aliases("Target Corporation")) is False
    assert text_mentions("Nvidia raises data center spending", "NVDA", company_aliases("NVIDIA Corporation")) is True
