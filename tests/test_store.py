from datetime import datetime, timezone

from datetime_event_store import DatetimeEventStore


def aware(ts: str) -> datetime:
    return datetime.fromisoformat(ts).replace(tzinfo=timezone.utc)


def test_sanity_import_and_init():
    store = DatetimeEventStore[str]()
    assert store is not None


def test_store_then_get_whole_range():
    store = DatetimeEventStore[str]()
    t1 = aware("2025-08-29T18:30:00")
    t2 = aware("2025-08-29T19:00:00")
    t3 = aware("2025-08-29T19:30:00")

    store.store_event(t2, "B")
    store.store_event(t1, "A")
    store.store_event(t3, "C")

    got = store.get_events(aware("2025-08-29T18:00:00"), aware("2025-08-29T20:00:00"))
    assert got == ["A", "B", "C"]


def test_bounds_are_inclusive():
    store = DatetimeEventStore[str]()
    t = aware("2025-08-29T20:00:00")
    store.store_event(t, "X")
    assert store.get_events(t, t) == ["X"]


def test_same_timestamp_preserves_insertion_order():
    store = DatetimeEventStore[int]()
    t = aware("2025-08-29T21:00:00")
    store.store_event(t, 1)
    store.store_event(t, 2)
    store.store_event(t, 3)
    assert store.get_events(t, t) == [1, 2, 3]


def test_start_greater_than_end_returns_empty():
    store = DatetimeEventStore[int]()
    a = aware("2025-08-29T10:00:00")
    b = aware("2025-08-29T09:00:00")
    assert store.get_events(a, b) == []
