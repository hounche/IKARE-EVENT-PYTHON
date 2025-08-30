# datetime-event-store

un petit package Python permettant _d’enregistrer_ et _de consulter_ des événements associés à des dates (`datetime.datetime`).

ce package est conçu pour être utilisé et maintenu par d’autres développeurs de l’équipe.  
Il implémente une seule classe principale :

-- `DatetimeEventStore.store_event(at, event)` : enregistre un événement à une date donnée.  
-- `DatetimeEventStore.get_events(start, end)` : récupère les événements dont la date est comprise dans l’intervalle [start, end].

---

# installation (mode développement)

```bash
python -m venv .venv
# windows
.\.venv\Scripts\Activate.ps1

python -m pip install -U pip
pip install -e ".[dev]"

# les tests sont écrits avec pytest et se trouvent dans le dossier tests/.
Depuis la racine du projet, exécuter :
------
pytest
------

ou pour plus de détails :
------
pytest -v
------

# l'example à la sortie attendue :

.....                        [100%]
5 passed in 0.15s
