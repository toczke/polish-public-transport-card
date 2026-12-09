"""Tests for picking the GTFS archive in force from a dated index (ZTM Poznań)."""

import asyncio
from datetime import date, datetime
from types import SimpleNamespace

import aiohttp
import pytest

from mzkzg_transport import provider_gtfsrt
from mzkzg_transport.const import DOMAIN
from mzkzg_transport.gtfsrt_index import _get_indexed_gtfs_url

INDEX_URL = "https://www.ztm.poznan.pl/otwarte-dane/gtfsfiles/"
FILE_URL = "https://www.ztm.poznan.pl/pl/dla-deweloperow/getGTFSFile/?file="


class _Response:
    def __init__(self, status, body):
        self.status = status
        self._body = body

    async def text(self):
        return self._body

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        return False


class _Session:
    def __init__(self, body="", status=200, exc=None):
        self.body, self.status, self.exc = body, status, exc
        self.urls = []

    def get(self, url, **kwargs):
        self.urls.append(url)
        if self.exc:
            raise self.exc
        return _Response(self.status, self.body)


def _index(*names):
    return "".join(f'<a href="{FILE_URL}{name}">{name}</a>\n' for name in names)


@pytest.mark.gtfsrt
class TestIndexedGtfsUrl:
    async def test_picks_archive_covering_date(self):
        session = _Session(_index("20261123_20261206.zip", "20261207_20261220.zip"))

        url = await _get_indexed_gtfs_url(session, INDEX_URL, date(2026, 12, 9))

        assert url == f"{FILE_URL}20261207_20261220.zip"
        assert session.urls == [INDEX_URL]

    async def test_overlapping_ranges_prefer_latest_start(self):
        session = _Session(_index("20261210_20261220.zip", "20261207_20261220.zip"))

        assert await _get_indexed_gtfs_url(session, INDEX_URL, date(2026, 12, 9)) == (
            f"{FILE_URL}20261207_20261220.zip"
        )
        assert await _get_indexed_gtfs_url(session, INDEX_URL, date(2026, 12, 10)) == (
            f"{FILE_URL}20261210_20261220.zip"
        )

    async def test_no_matching_archive_returns_none(self):
        session = _Session(_index("20261210_20261220.zip") + '<a href="/rules.pdf">pdf</a>')

        assert await _get_indexed_gtfs_url(session, INDEX_URL, date(2026, 12, 9)) is None

    async def test_relative_href_and_entities(self):
        session = _Session('<a href="/pl/getGTFSFile/?a=1&amp;file=20261207_20261220.zip">x</a>')

        url = await _get_indexed_gtfs_url(session, INDEX_URL, date(2026, 12, 9))

        assert url == "https://www.ztm.poznan.pl/pl/getGTFSFile/?a=1&file=20261207_20261220.zip"

    @pytest.mark.parametrize(
        "session",
        [
            _Session(_index("20261207_20261220.zip"), status=500),
            _Session(exc=asyncio.TimeoutError()),
            _Session(exc=aiohttp.ClientError("boom")),
        ],
        ids=["http-500", "timeout", "client-error"],
    )
    async def test_errors_return_none(self, session):
        assert await _get_indexed_gtfs_url(session, INDEX_URL, date(2026, 12, 9)) is None


def _coord(provider):
    async def run_job(func, *args):
        return func(*args)

    hass = SimpleNamespace(data={DOMAIN: {}}, async_add_executor_job=run_job)
    return SimpleNamespace(hass=hass, provider=provider, stop_id="1")


@pytest.fixture
def loader(monkeypatch):
    """Stub the download/parse steps and record which GTFS URL gets downloaded."""
    calls = {"downloads": [], "index": []}

    async def fake_download(coord, session, url, path_suffix):
        calls["downloads"].append((url, path_suffix))
        return b"zip"

    async def fake_index(session, index_url, target_date):
        calls["index"].append((index_url, target_date))
        return calls.get("picked")

    monkeypatch.setattr(provider_gtfsrt, "_download_zip", fake_download)
    monkeypatch.setattr(provider_gtfsrt, "_get_indexed_gtfs_url", fake_index)
    monkeypatch.setattr(
        provider_gtfsrt,
        "_parse_gtfs_zip",
        lambda data: {"stops": {}, "routes": {}, "trips": {}, "stop_times": {"1": []}},
    )
    return calls


@pytest.mark.gtfsrt
class TestGtfsLoaderUrl:
    NOW = datetime(2026, 12, 9, 23, 30)
    CFG = {"gtfs_url": "https://example.com/latest", "gtfs_index_url": INDEX_URL}

    async def test_uses_archive_from_index(self, loader):
        loader["picked"] = f"{FILE_URL}20261207_20261220.zip"

        await provider_gtfsrt._get_gtfs_data_locked(_coord("gtfsrt_poznan"), None, self.CFG, self.NOW)

        assert loader["index"] == [(INDEX_URL, date(2026, 12, 9))]
        assert loader["downloads"] == [(f"{FILE_URL}20261207_20261220.zip", "")]

    async def test_falls_back_to_gtfs_url_and_fetches_index_once_per_day(self, loader):
        coord = _coord("gtfsrt_poznan")

        gtfs = await provider_gtfsrt._get_gtfs_data_locked(coord, None, self.CFG, self.NOW)
        await provider_gtfsrt._get_gtfs_data_locked(coord, None, self.CFG, self.NOW)

        assert gtfs is not None
        assert loader["downloads"] == [("https://example.com/latest", "")]
        assert len(loader["index"]) == 1

    async def test_city_without_index_is_unchanged(self, loader):
        cfg = {"gtfs_url": "https://example.com/latest"}

        await provider_gtfsrt._get_gtfs_data_locked(_coord("gtfsrt_lublin"), None, cfg, self.NOW)

        assert loader["index"] == []
        assert loader["downloads"] == [("https://example.com/latest", "")]
