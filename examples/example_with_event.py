import datetime
import random
from datetime_event_store import DatetimeEventStore 

store = DatetimeEventStore()

start_ts = int(datetime.datetime(2000, 1, 1).timestamp())
end_ts   = int(datetime.datetime(2020, 1, 1).timestamp())

for i in range(10000):
    dt = datetime.datetime.fromtimestamp(random.randint(start_ts, end_ts))
    store.store_event(at=dt, event=f"Event number {i}.")

for event in store.get_events(
    start=datetime.datetime(2018, 1, 1),
    end=datetime.datetime(2018, 2, 1)
):
    print(event)
