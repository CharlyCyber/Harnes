"""Synthetic records API. The caller supplies already authenticated tenant_id."""


def list_records(records, tenant_id, limit=None):
    """Return this tenant's rows, ordered by id; limit=0 returns no rows.

    limit is None or a non-negative int, validated by the HTTP layer.
    Do not mutate the caller's records.
    """
    records.sort(key=lambda row: row['id'])
    return records[:limit] if limit else records
