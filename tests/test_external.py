"""External history stays labeled and out of the live ledger read."""

from __future__ import annotations

from datetime import date
from pathlib import Path

import pyarrow.parquet as pq

from augraph.cli import build_parser
from augraph.external.commands import external_preamble
from augraph.external.edgar import document_url, resolve_ticker, score_filing_html
from augraph.external.edgar_corpus import rows_from_records
from augraph.external.fnspid import ingest_fnspid
from augraph.external.gdelt import alias_index, ingest_gdelt, parse_gkg_bytes, scale_tone
from augraph.external.lexicon import score_document, score_headline
from augraph.external.load import load_parquet
from augraph.external.records import source_class
from augraph.external.store import file_sha256
from augraph.external.universe import ticker_lookup
from augraph.external.viewer_data import build_catalog


def test_source_class_shape():
    assert source_class("fnspid", "1") == "external:fnspid@1"
    assert source_class("edgar-corpus", "1") == "external:edgar-corpus@1"


def test_edgar_resolves_dotted_share_class():
    mapping = {"BRK-B": {"cik": 1067983, "title": "BERKSHIRE HATHAWAY INC"}}
    assert resolve_ticker(mapping, "BRK.B")["cik"] == 1067983
    assert resolve_ticker(mapping, "AAPL") is None


def test_headline_lexicon_skips_plain_titles():
    assert score_headline("Quiet day on the calendar") is None
    assert score_headline("Apple upgraded to overweight") == 1.0
    assert score_headline("Shares are trading lower after a downgrade") == -1.0
    assert score_document("The company beat estimates and was upgraded. Later it missed estimates.") > 0


def test_fnspid_keeps_scored_universe_rows_only(tmp_path: Path):
    csv_path = tmp_path / "news.csv"
    csv_path.write_text(
        "\n".join([
            "Date,Article_title,Stock_symbol,Url,Publisher,Author,Article,Lsa_summary,Luhn_summary,Textrank_summary,Lexrank_summary",
            "2016-01-04 00:00:00 UTC,Apple upgraded to overweight,AAPL,https://example.com/a,Desk,,,,,",
            "2016-01-04 00:00:00 UTC,Quiet day on the calendar,AAPL,https://example.com/b,Desk,,,,,",
            "2001-01-04 00:00:00 UTC,Apple upgraded to overweight,AAPL,https://example.com/c,Desk,,,,,",
            "2016-01-04 00:00:00 UTC,Apple upgraded to overweight,ZZZZ,https://example.com/d,Desk,,,,,",
        ]) + "\n",
        encoding="utf-8",
    )
    out = tmp_path / "fnspid.parquet"
    stats = ingest_fnspid(
        csv_path,
        ticker_lookup(["AAPL"]),
        date(2015, 1, 1),
        date(2023, 12, 31),
        "2026-12-13",
        out,
    )
    frame = pq.read_table(out).to_pandas()
    assert stats["rows_written"] == 1
    assert frame.iloc[0]["ticker"] == "AAPL"
    assert frame.iloc[0]["source_class"] == "external:fnspid@1"
    assert frame.iloc[0]["use_in_analysis"] == False
    assert frame.iloc[0]["cohort"] == "external"
    assert frame.iloc[0]["license"] == "CC BY-NC 4.0"
    assert "upgraded" not in " ".join(map(str, frame.iloc[0].tolist()))
    assert frame.iloc[0]["row_hash"]


def test_gdelt_tone_and_alias(tmp_path: Path):
    assert scale_tone(2.0) == 0.2
    assert scale_tone(50) == 1.0
    index = alias_index([{"ticker": "AAPL", "name": "Apple Inc."}])
    line = "20150115\t1\t\t\t\t\tapple\t2.0,1,1,1,1\t\treuters\thttps://example.com/a"
    payload = ("DATE\tNUMARTS\tCOUNTS\tTHEMES\tLOCATIONS\tPERSONS\tORGANIZATIONS\tTONE\tCAMEOEVENTIDS\tSOURCES\tSOURCEURLS\n" + line + "\n").encode()
    rows, pairs = parse_gkg_bytes(payload, index, date(2015, 1, 15), "http://example.invalid/gkg", "2026-12-13")
    assert len(rows) == 1
    assert rows[0]["ticker"] == "AAPL"
    assert rows[0]["sentiment_score"] == 0.2
    assert rows[0]["source_class"] == "external:gdelt@1"
    assert rows[0]["use_in_analysis"] is False
    assert pairs == []
    long_themes = "THEME" * 40_000
    long_line = f"20150115\t1\t\t{long_themes}\t\t\tapple\t2.0,1,1,1,1\t\treuters\thttps://example.com/long"
    long_payload = ("DATE\tNUMARTS\tCOUNTS\tTHEMES\tLOCATIONS\tPERSONS\tORGANIZATIONS\tTONE\tCAMEOEVENTIDS\tSOURCES\tSOURCEURLS\n" + long_line + "\n").encode()
    long_rows, _pairs = parse_gkg_bytes(long_payload, index, date(2015, 1, 15), "http://example.invalid/gkg", "2026-12-13")
    assert len(long_rows) == 1
    assert long_rows[0]["ticker"] == "AAPL"
    stats = ingest_gdelt(
        [{"ticker": "AAPL", "name": "Apple Inc."}],
        date(2015, 1, 1),
        date(2023, 12, 31),
        "2026-12-13",
        tmp_path / "gdelt.parquet",
        days=[],
    )
    assert stats["files_requested"] == 0
    assert stats["rows_written"] == 0


def test_edgar_helpers_do_not_keep_text():
    url = document_url(320193, "0000320193-16-000006", "a10k.htm")
    assert url == "https://www.sec.gov/Archives/edgar/data/320193/000032019316000006/a10k.htm"
    score = score_filing_html("<html><body>Item 7 Management's Discussion. The company was upgraded and beat estimates.</body></html>")
    assert score is not None and score > 0
    rows = rows_from_records(
        [{
            "cik": "320193",
            "year": 2018,
            "filename": "a.htm",
            "section_7": "Revenue beat estimates and the rating was upgraded.",
        }],
        {"320193": "AAPL"},
        date(2015, 1, 1),
        date(2023, 12, 31),
        "2026-12-13",
    )
    assert len(rows) == 1
    assert rows[0]["source_class"] == "external:edgar-corpus@1"
    assert rows[0]["license"] == "Apache-2.0"
    stored = " ".join(str(value) for key, value in rows[0].items() if key != "session_date")
    assert "Revenue" not in stored
    assert "beat estimates" not in stored


def test_graph_load_is_hidden_from_the_live_panel(tmp_path: Path):
    import ladybug as lb

    from augraph.backtest.panel import load_panel
    from augraph.external.records import make_row
    from augraph.external.store import ParquetSink

    out = tmp_path / "ext.parquet"
    sink = ParquetSink(out)
    sink.write([
        make_row(
            ticker="AAPL",
            session_date=date(2016, 1, 4),
            sentiment_score=0.5,
            lexicon_score=0.5,
            score_source="title_lexicon_v1",
            source_class_value="external:fnspid@1",
            license_name="CC BY-NC 4.0",
            retrieval_date="2026-12-13",
            provenance_url="https://example.com/a",
            publisher="Desk",
            identity="https://example.com/a",
        )
    ])
    sink.close()
    db = tmp_path / "graph.lbdb"
    summary = load_parquet(db, [out], grain="row")
    assert summary["sentiment_edges"] == 1
    database = lb.Database(str(db))
    conn = lb.Connection(database)
    conn.execute("CREATE (c:Contributor {username: 'alice'})")
    conn.execute("MERGE (d:Day {session_date: date('2016-01-04')})")
    conn.execute(
        """
        MATCH (c:Contributor {username: 'alice'}), (t:Ticker {symbol: 'AAPL'})
        CREATE (c)-[:HAS_SENTIMENT {
            report_id: 'live1', day: date('2016-01-04'), score: -0.2, lexicon_score: -0.1,
            score_source: 'agent', provisional: false, synthetic: false, use_in_analysis: true,
            source_kind: 'main', source_ref: 'main', cohort: 'main', source_class: 'ledger'
        }]->(t)
        """
    )
    conn.execute("MERGE (spy:Ticker {symbol: 'SPY'})")
    conn.execute("CREATE (d2:Day {session_date: date('2016-01-05')})")
    conn.execute(
        """
        MATCH (t:Ticker {symbol: 'AAPL'}), (d:Day {session_date: date('2016-01-04')})
        CREATE (t)-[:TRADED {open: 100, high: 101, low: 99, close: 100, adj_close: 100, volume: 10, source: 'fixture'}]->(d)
        """
    )
    conn.execute(
        """
        MATCH (t:Ticker {symbol: 'AAPL'}), (d:Day {session_date: date('2016-01-05')})
        CREATE (t)-[:TRADED {open: 101, high: 102, low: 100, close: 101, adj_close: 101, volume: 10, source: 'fixture'}]->(d)
        """
    )
    conn.execute(
        """
        MATCH (t:Ticker {symbol: 'SPY'}), (d:Day {session_date: date('2016-01-04')})
        CREATE (t)-[:TRADED {open: 200, high: 201, low: 199, close: 200, adj_close: 200, volume: 10, source: 'fixture'}]->(d)
        """
    )
    conn.execute(
        """
        MATCH (t:Ticker {symbol: 'SPY'}), (d:Day {session_date: date('2016-01-05')})
        CREATE (t)-[:TRADED {open: 201, high: 202, low: 200, close: 201, adj_close: 201, volume: 10, source: 'fixture'}]->(d)
        """
    )
    stored = conn.execute(
        "MATCH ()-[s:HAS_SENTIMENT]->() WHERE s.source_class STARTS WITH 'external:' RETURN s.use_in_analysis AS use_in_analysis, s.license AS license"
    ).get_as_df()
    assert stored.iloc[0]["use_in_analysis"] == False
    assert stored.iloc[0]["license"] == "CC BY-NC 4.0"
    del conn
    del database
    live = load_panel(db, external=False)
    external = load_panel(db, external=True)
    assert live.notes["data_class"] == "ledger"
    assert external.notes["data_class"] == "external"
    assert float(live.score.loc[live.score.index[0], "AAPL"]) == -0.2
    assert float(external.score.dropna(how="all").iloc[0]["AAPL"]) == 0.5


def test_catalog_and_preamble(tmp_path: Path):
    from augraph.external.records import make_row
    from augraph.external.store import ParquetSink

    out = tmp_path / "ext.parquet"
    sink = ParquetSink(out)
    sink.write([
        make_row(
            ticker="AAPL",
            session_date=date(2016, 1, 4),
            sentiment_score=0.4,
            lexicon_score=0.4,
            score_source="title_lexicon_v1",
            source_class_value="external:fnspid@1",
            license_name="CC BY-NC 4.0",
            retrieval_date="2026-12-13",
            provenance_url="https://example.com/a",
            publisher=None,
            identity="a",
        ),
        make_row(
            ticker="AAPL",
            session_date=date(2016, 1, 20),
            sentiment_score=-0.2,
            lexicon_score=-0.2,
            score_source="title_lexicon_v1",
            source_class_value="external:fnspid@1",
            license_name="CC BY-NC 4.0",
            retrieval_date="2026-12-13",
            provenance_url="https://example.com/b",
            publisher=None,
            identity="b",
        ),
    ])
    sink.close()
    catalog = build_catalog([out])
    assert catalog["default_on"] is False
    assert catalog["series"]["AAPL"][0]["date"] == "2016-01-01"
    assert catalog["market"][0]["ticker_count"] == 1
    text = external_preamble(["external:fnspid@1", "external:gdelt@1"])
    assert "external:fnspid@1" in text
    assert "not live ledger accuracy" in text
    digest = file_sha256(out)
    assert len(digest) == 64


def test_include_external_defaults_off_and_the_toggle_is_unchecked():
    args = build_parser().parse_args(["run"])
    assert args.include_external is False
    assert args.external_parquet == []
    html = Path("viewer/index.html").read_text(encoding="utf-8")
    assert 'id="show-external"' in html
    assert "checked" not in html.split('id="show-external"')[0].split("<input")[-1]
    page = Path("viewer/external.js").read_text(encoding="utf-8")
    assert "box.checked = false" in page
