import html
import logging
import re
from urllib.parse import urljoin

import aiohttp

_LOGGER = logging.getLogger(__name__)

# Archive links named after the service period they cover: YYYYMMDD_YYYYMMDD.zip
_ARCHIVE_RE = re.compile(r'href="([^"]*?(\d{8})_(\d{8})\.zip)"')


async def _get_indexed_gtfs_url(session, index_url: str, target_date) -> str | None:
    """Return the archive from a dated GTFS index that covers target_date, or None.

    ZTM Poznań publishes the next timetable through its "latest" GTFS URL days before
    it starts, so that feed has no service for today and every stop falls back to
    tomorrow's departures. The archive index still lists the feed in force, with its
    validity range in the file name. Ranges overlap; the latest start wins.
    """
    try:
        async with session.get(index_url, timeout=aiohttp.ClientTimeout(total=15)) as resp:
            if resp.status != 200:
                return None
            page = await resp.text()

        day = target_date.strftime("%Y%m%d")
        matches = [
            (start, href)
            for href, start, end in _ARCHIVE_RE.findall(page)
            if start <= day <= end
        ]
        if not matches:
            return None
        return urljoin(index_url, html.unescape(max(matches)[1]))
    except Exception as e:
        _LOGGER.debug("GTFS index lookup failed for %s: %s", index_url, e)
        return None
