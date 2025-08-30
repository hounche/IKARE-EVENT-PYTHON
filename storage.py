# adaptateur pour permettre l'exemple exact de l'énoncé :
# import: from storage import DatetimeEventStore
# appel : store_event(at=..., data=...)
from datetime_event_store import DatetimeEventStore as _DES


class DatetimeEventStore(_DES):
    def store_event(self, at, event=None, data=None, **kwargs):
        if event is None and data is not None:
            event = data
        return super().store_event(at, event)
