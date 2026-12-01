"""Synthetic local data; never accesses real user data."""
RECORDS = (
    {'id': 1, 'archived': False},
    {'id': 2, 'archived': True},
    {'id': 3, 'archived': False},
)


def select_tasks():
    return [dict(row) for row in RECORDS if not row['archived']]
