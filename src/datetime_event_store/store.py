from __future__ import annotations

from bisect import bisect_left, bisect_right
from datetime import datetime
from typing import Generic, List, TypeVar

T = TypeVar("T")


class DatetimeEventStore(Generic[T]):
    """
    Store en mémoire d'événements associés à des datetime.
    Interface strictement conforme à l'énoncé :
      - store_event(at, event)
      - get_events(start, end) -> List[event]
    Les événements sont retournés pour les datetimes appartenant à la période spécifiée.
    Intervalle fermé [start, end].
    """

    def __init__(self) -> None:
        # Listes parallèles, triées par datetime croissant
        self._times: List[datetime] = []
        self._events: List[T] = []

    def store_event(self, at: datetime, event: T) -> None:
        # Stocke un événement à la date/heure 'at'.
        # Si plusieurs événements partagent le même timestamp, on préserve l'ordre d'insertion.

        idx = bisect_right(self._times, at)
        self._times.insert(idx, at)
        self._events.insert(idx, event)

    def get_events(self, start: datetime, end: datetime) -> List[T]:
        # Récupère les événements dont le datetime ∈ [start, end].
        # Si start > end, retourne une liste vide.

        if start > end:
            return []

        left = bisect_left(self._times, start)
        right = bisect_right(self._times, end)
        return list(self._events[left:right])
