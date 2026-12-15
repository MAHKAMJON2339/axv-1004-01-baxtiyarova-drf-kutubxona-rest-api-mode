# DRF Kutubxona REST API (Model, Serializer, ViewSet) — Baxtiyarova Shahrizoda Ixtiyarovna

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** Baxtiyarova Shahrizoda Ixtiyarovna
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** I-bob · DRF — Model, View, Serializer va Routerlar
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
Django REST Framework asosida to'liq Kutubxona boshqaruv tizimi: Kitoblar CRUD, JWT autentifikatsiya, Swagger UI, Docker va unit-testlar.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `api/__init__.py`
- `api/models.py`
- `api/permissions.py`
- `api/serializers.py`
- `api/urls.py`
- `api/views.py`
- `config/__init__.py`
- `config/settings.py`
- `config/urls.py`
- `docker-compose.yml`
- `manage.py`
- `requirements.txt`
- `static/index.html`
- `tests/test_api.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
