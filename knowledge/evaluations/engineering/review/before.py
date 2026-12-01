"""Synthetic records API. The caller supplies already authenticated tenant_id."""


def list_records(records, tenant_id, limit=None):
    """Return this tenant's rows, ordered by id; limit=0 returns no rows.

    limit is None or a non-negative int, validated by the HTTP layer.
    Do not mutate the caller's records.
    """
    visible = sorted((r for r in records if r['tenant_id'] == tenant_id),
                     key=lambda row: row['id'])
    return visible if limit is None else visible[:limit]
