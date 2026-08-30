"""Malcolm service — HTTP client for Malcolm's /mapi/* and /arkime/api/* endpoints.

All requests go through Malcolm's proxy. We never talk to Arkime or OpenSearch
directly.

- Malcolm's reverse proxy uses HTTP Basic Auth for all endpoints (/mapi/* and /arkime/api/*).
"""

import requests
from requests.auth import HTTPBasicAuth

from app.config import Config

_TIMEOUT = 30  # seconds


def _basic_auth():
    return HTTPBasicAuth(Config.MALCOLM_USER, Config.MALCOLM_PASS)


def _digest_auth():
    # Malcolm's Nginx proxy expects HTTP Basic Auth across all endpoints
    return _basic_auth()


def _base_url():
    return Config.MALCOLM_URL


def _verify():
    return Config.MALCOLM_VERIFY_SSL


# ═════════════════════════════════════════════════════════════════════════════
#  Malcolm's own /mapi/* API
# ═════════════════════════════════════════════════════════════════════════════

def ping():
    """GET /mapi/ping — simple health check."""
    r = requests.get(
        f"{_base_url()}/mapi/ping",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def ready():
    """GET /mapi/ready — readiness of all Malcolm services."""
    r = requests.get(
        f"{_base_url()}/mapi/ready",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def version():
    """GET /mapi/version — Malcolm version + OpenSearch health."""
    r = requests.get(
        f"{_base_url()}/mapi/version",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def indices():
    """GET /mapi/indices — list all OpenSearch indices."""
    r = requests.get(
        f"{_base_url()}/mapi/indices",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def ingest_stats():
    """GET /mapi/ingest-stats — most recent ingest time per sensor."""
    r = requests.get(
        f"{_base_url()}/mapi/ingest-stats",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def fields_mapi():
    """GET /mapi/fields — all known fields with types."""
    r = requests.get(
        f"{_base_url()}/mapi/fields",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def document_lookup(body: dict):
    """POST /mapi/document — document search with limit, from, to, filter.

    Args:
        body: dict with keys like ``limit``, ``from``, ``to``, ``filter``.
    """
    r = requests.post(
        f"{_base_url()}/mapi/document",
        auth=_basic_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        json=body,
    )
    r.raise_for_status()
    return r.json()


def aggregation(field_names: str, params: dict | None = None, body: dict | None = None):
    """GET/POST /mapi/agg/<fields> — bucket aggregation.

    Args:
        field_names: Comma-separated field names (URL path segment).
        params: Query parameters (limit, from, to).
        body: POST body with filter dict.
    """
    url = f"{_base_url()}/mapi/agg/{field_names}"
    if body:
        r = requests.post(
            url,
            auth=_basic_auth(),
            verify=_verify(),
            timeout=_TIMEOUT,
            params=params,
            json=body,
        )
    else:
        r = requests.get(
            url,
            auth=_basic_auth(),
            verify=_verify(),
            timeout=_TIMEOUT,
            params=params,
        )
    r.raise_for_status()
    return r.json()


# ═════════════════════════════════════════════════════════════════════════════
#  Arkime Viewer API via Malcolm's /arkime/api/* proxy
# ═════════════════════════════════════════════════════════════════════════════

def arkime_sessions(params: dict | None = None):
    """GET /arkime/api/sessions — session data using SessionsQuery params.

    Common params: expression, startTime, stopTime, date, length, order, fields.
    """
    r = requests.get(
        f"{_base_url()}/arkime/api/sessions",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    r.raise_for_status()
    return r.json()


def arkime_connections(params: dict | None = None):
    """GET /arkime/api/connections — network connection graph (nodes + links).

    Common params: expression, startTime, stopTime, srcField, dstField, date.
    """
    r = requests.get(
        f"{_base_url()}/arkime/api/connections",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    r.raise_for_status()
    return r.json()


def arkime_spiview(params: dict | None = None):
    """GET /arkime/api/spiview — field value counts (SPI data).

    Common params: spi (field names), expression, date, startTime, stopTime.
    """
    r = requests.get(
        f"{_base_url()}/arkime/api/spiview",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    r.raise_for_status()
    return r.json()


def arkime_spigraph(params: dict | None = None):
    """GET /arkime/api/spigraph — field values with graph data.

    Common params: field, expression, date, startTime, stopTime.
    """
    r = requests.get(
        f"{_base_url()}/arkime/api/spigraph",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    r.raise_for_status()
    return r.json()


def arkime_unique(params: dict | None = None):
    """GET /arkime/api/unique — unique values for a field.

    Common params: exp (field name), counts, expression, date.
    """
    r = requests.get(
        f"{_base_url()}/arkime/api/unique",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    # unique returns text, not JSON
    r.raise_for_status()
    try:
        return r.json()
    except requests.exceptions.JSONDecodeError:
        return {"result": r.text}


def arkime_session_detail(session_id: str):
    """GET /arkime/api/session/<id> — single session detail."""
    r = requests.get(
        f"{_base_url()}/arkime/api/session/{session_id}",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def arkime_fields():
    """GET /arkime/api/fields — Arkime field definitions."""
    r = requests.get(
        f"{_base_url()}/arkime/api/fields",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def arkime_eshealth():
    """GET /arkime/api/eshealth — OpenSearch cluster health."""
    r = requests.get(
        f"{_base_url()}/arkime/api/eshealth",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
    )
    r.raise_for_status()
    return r.json()


def arkime_stats(params: dict | None = None):
    """GET /arkime/api/stats — node capture stats."""
    r = requests.get(
        f"{_base_url()}/arkime/api/stats",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    r.raise_for_status()
    return r.json()


def arkime_esindices(params: dict | None = None):
    """GET /arkime/api/esindices — OpenSearch index list."""
    r = requests.get(
        f"{_base_url()}/arkime/api/esindices",
        auth=_digest_auth(),
        verify=_verify(),
        timeout=_TIMEOUT,
        params=params,
    )
    r.raise_for_status()
    return r.json()
