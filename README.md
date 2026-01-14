# Plaintes Hub

Application Django pour créer et suivre des plaintes en résidence étudiante.

Setup rapide (local):

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py collectstatic --noinput
python3 manage.py runserver
```

Front-end : les fichiers statiques personnalisés sont dans `static/`.
