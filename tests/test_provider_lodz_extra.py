"""Additional unit coverage for MPK Łódź helpers."""

import io
import zipfile
from datetime import datetime, timedelta
from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest
from google.transit import gtfs_realtime_pb2

from mzkzg_transport import provider_lodz
from mzkzg_transport.const import DOMAIN, PROVIDER_LODZ
from mzkzg_transport.provider_lodz import (
    _deduplicate_prefer_rt,
    _enrich_lodz_vehicle_positions,
    _fetch_delays,
    _fetch_stop_board,
    _get_gtfs_stop_departures,
    _load_gtfs,
    _resolve_stop_id,
)

NOW = datetime(2026, 11, 9, 12, 0, 0)


def _coord(stop_id):
    async def run_job(func, *args):
        return func(*args)

    hass = SimpleNamespace(data={DOMAIN: {}}, async_add_executor_job=run_job)
    return SimpleNamespace(
        hass=hass,
        stop_id=stop_id,
        stop_name="",
        provider=PROVIDER_LODZ,
        data=None,
        _options={},
        _get_session=AsyncMock(),
    )


def _stops_zip(rows: str) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("stops.txt", "stop_id,stop_code,stop_name\n" + rows)
    return buffer.getvalue()


class FakeResponse:
    def __init__(self, raw=b"", status=200):
        self._raw = raw
        self.status = status

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc, tb):
        return False

    async def read(self):
        return self._raw


class FakeSession:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def get(self, url, **kwargs):
        self.calls.append((url, kwargs))
        return self.response


def test_deduplicate_prefers_realtime_and_empty_headsign():
    departures = [
        {"route": "6", "headsign": "Jelitkowo", "theoretical_time": "2026-11-09T12:30:00", "realtime": False},
        {"route": "6", "headsign": "Jelitkowo", "theoretical_time": "2026-11-09T12:30:00", "realtime": True},
        {"route": "7", "headsign": "Nowy Port", "theoretical_time": "2026-11-09T12:40:00", "realtime": False},
        {"route": "7", "headsign": "", "theoretical_time": "2026-11-09T12:40:00", "realtime": False},
    ]

    result = _deduplicate_prefer_rt(departures)

    assert len(result) == 2
    assert result[0]["realtime"] is True
    assert result[1]["headsign"] == "Nowy Port"


@pytest.mark.asyncio
async def test_fetch_stop_board_parses_name(monkeypatch):
    async def fake_fetch(session, url, **kwargs):
        return '<Timetable><Stop name="Płocka"><Day><R nr="6"/></Day></Stop></Timetable>'

    monkeypatch.setattr(provider_lodz, "fetch_with_retry", fake_fetch)

    text, name = await _fetch_stop_board(object(), "205", "4")

    assert "Płocka" in text
    assert name == "Płocka"


@pytest.mark.asyncio
async def test_fetch_stop_board_rejects_empty_and_broken_xml(monkeypatch):
    async def empty_fetch(session, url, **kwargs):
        return "   "

    monkeypatch.setattr(provider_lodz, "fetch_with_retry", empty_fetch)
    assert await _fetch_stop_board(object(), "1", "1") is None

    async def broken_fetch(session, url, **kwargs):
        return "<Stop"

    monkeypatch.setattr(provider_lodz, "fetch_with_retry", broken_fetch)
    assert await _fetch_stop_board(object(), "1", "1") is None


def test_get_gtfs_stop_departures_filters_past_and_far_future():
    gtfs = {
        "stop_times": {
            "100": [
                {"trip_id": "t1", "route_id": "r1", "departure_time": (12, 30, 0)},
                {"trip_id": "t2", "route_id": "r1", "departure_time": (11, 0, 0)},
                {"trip_id": "t3", "route_id": "r1", "departure_time": (20, 0, 0)},
            ]
        },
        "routes": {"r1": {"short_name": "6", "type": "tram"}},
        "trips": {"t1": {"headsign": "Jelitkowo"}},
    }

    result = _get_gtfs_stop_departures(
        gtfs, "100", NOW, SimpleNamespace(provider="mpk_lodz")
    )

    assert len(result) == 1
    assert result[0]["route"] == "6"
    assert result[0]["headsign"] == "Jelitkowo"
    assert result[0]["vehicle_type"] == "tram"
    assert result[0]["estimated_time"] == (NOW + timedelta(minutes=30)).isoformat()


@pytest.mark.asyncio
async def test_fetch_delays_reads_trip_updates():
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.header.gtfs_realtime_version = "2.0"
    entity = feed.entity.add()
    entity.id = "e1"
    entity.trip_update.trip.route_id = "6"
    stop = entity.trip_update.stop_time_update.add()
    stop.stop_id = "100"
    stop.departure.delay = 120

    session = FakeSession(FakeResponse(feed.SerializeToString()))

    delays = await _fetch_delays(session)

    assert delays == {("6", "100"): 120}


@pytest.mark.asyncio
async def test_fetch_delays_returns_empty_for_error_or_non_200():
    session = FakeSession(FakeResponse(b"", status=500))
    assert await _fetch_delays(session) == {}

    session = FakeSession(FakeResponse(b"not-a-protobuf"))
    assert await _fetch_delays(session) == {}


@pytest.mark.asyncio
async def test_enrich_lodz_vehicle_positions_matches_code():
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.header.gtfs_realtime_version = "2.0"
    entity = feed.entity.add()
    entity.id = "e1"
    entity.vehicle.vehicle.id = "depot/1234"
    entity.vehicle.position.latitude = 51.75
    entity.vehicle.position.longitude = 19.45
    entity.vehicle.position.bearing = 180
    entity.vehicle.position.speed = 10

    departures = [{"vehicle_code": "1234"}, {"vehicle_code": "9999"}]
    await _enrich_lodz_vehicle_positions(
        FakeSession(FakeResponse(feed.SerializeToString())), departures
    )

    assert departures[0]["vehicle_lat"] == pytest.approx(51.75)
    assert departures[0]["vehicle_lng"] == pytest.approx(19.45)
    assert departures[0]["vehicle_direction"] == 180
    assert departures[0]["vehicle_speed"] == 36
    assert "vehicle_lat" not in departures[1]


@pytest.mark.asyncio
async def test_enrich_lodz_vehicle_positions_skips_without_codes():
    departures = [{"vehicle_code": ""}]
    session = FakeSession(FakeResponse(b""))
    await _enrich_lodz_vehicle_positions(session, departures)

    assert session.calls == []


def test_resolve_stop_id_maps_stop_codes_and_keeps_internal_ids():
    gtfs_data = {
        "stop_ids": {"1", "2", "205", "295", "524", "678"},
        "stop_codes": {
            "0001": "1",
            "0081": "2",
            "0205": "295",
            "0524": "678",
        },
        "stop_names": {"2": "Brzeźna-Piotrowska"},
    }

    # The old picker stored GTFS stop_code ("0081"), but the board API expects
    # the internal stop_id (2). busStopId=0081 would silently query stop 81.
    assert _resolve_stop_id(gtfs_data, "0081") == ("2", "Brzeźna-Piotrowska")
    # Internal ids stay untouched, even when another stop's code ends in them.
    assert _resolve_stop_id(gtfs_data, "2") == ("2", "Brzeźna-Piotrowska")
    assert _resolve_stop_id(gtfs_data, "524") == ("524", None)
    assert _resolve_stop_id(gtfs_data, "0524") == ("678", None)
    assert _resolve_stop_id(gtfs_data, "9999") == ("9999", None)
    assert _resolve_stop_id(None, "0081") == ("0081", None)
    assert _resolve_stop_id({}, "0081") == ("0081", None)


@pytest.mark.asyncio
async def test_load_gtfs_maps_stop_codes_to_internal_ids(monkeypatch):
    data = _stops_zip(
        "2,0081,Brzeźna-Piotrowska\n"
        "1,0001,Abramowskiego-Sienkiewicza\n"
        "678,0524,Olechowska\n"
        "3,0081,Ambiguous\n"
    )
    monkeypatch.setattr(provider_lodz, "_get_gtfs_zip", AsyncMock(return_value=data))
    coord = _coord("2")

    result = await _load_gtfs(coord)

    assert result["stop_ids"] == {"1", "2", "3", "678"}
    assert result["stop_names"]["2"] == "Brzeźna-Piotrowska"
    assert result["stop_codes"] == {"0001": "1", "0524": "678"}
    assert result["stop_mapping"]["0081"] == ["2", "3"]
    assert result["stop_mapping"]["2"] == ["2"]


@pytest.mark.asyncio
async def test_fetch_resolves_legacy_stop_code_to_internal_id(monkeypatch):
    coord = _coord("0081:3")
    gtfs_data = {
        "stop_mapping": {"0081": ["2"], "2": ["2"]},
        "stop_codes": {"0081": "2"},
        "stop_ids": {"2"},
        "stop_names": {"2": "Brzeźna-Piotrowska"},
        "gtfs": {"stops": {}, "routes": {}, "trips": {}, "stop_times": {"2": []}},
    }
    monkeypatch.setattr(provider_lodz, "_load_gtfs", AsyncMock(return_value=gtfs_data))
    board = AsyncMock(
        return_value=(
            '<Timetable><Stop name="Brzeźna-Piotrowska" id="2"/>'
            '<Day><R nr="52" dir="KOMORNIKI" vt="A">'
            '<S tm="5 min" veh="T" nb="2176"/></R></Day></Timetable>',
            "Brzeźna-Piotrowska",
        )
    )
    monkeypatch.setattr(provider_lodz, "_fetch_stop_board", board)
    monkeypatch.setattr(
        provider_lodz, "_fetch_delays", AsyncMock(return_value={("52", "2"): 0})
    )
    monkeypatch.setattr(provider_lodz, "_enrich_lodz_vehicle_positions", AsyncMock())
    monkeypatch.setattr(provider_lodz, "async_get_alerts", AsyncMock(return_value=[]))

    result = await provider_lodz.fetch(coord)

    assert board.await_args.args[1:] == ("2", "3")
    assert result["stop_id"] == "0081:3"
    assert result["stop_name"] == "Brzeźna-Piotrowska"
    assert result["departures"][0]["route"] == "52"
    assert result["departures"][0]["realtime"] is True
