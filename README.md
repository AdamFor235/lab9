
# Tablica ogłoszeń – Docker Compose

## 1. Opis projektu

Aplikacja do dodawanie, wyświetlanie, wyszukiwanie
i usuwanie ogłoszeń.

## 2. Technologie

- Nginx
- Python Flask
- PostgreSQL
- Redis
- Adminer
- Prometheus
- Grafana
- GitHub Actions

## 3. Diagram architektury

```mermaid
flowchart TD
    U[Przeglądarka] --> N[Nginx]
    N --> B[Flask API]
    B --> DB[(PostgreSQL)]
    B --> R[(Redis)]
    A[Adminer] --> DB
    P[Prometheus] --> B
    G[Grafana] --> P
```

## 4. Uruchomienie

```bash
docker compose up -d --build
```

Strona:
http://localhost:8081

## 5. Adminer

```bash
docker compose --profile debug up -d
```

Panel:
http://localhost:8080

Dane logowania:
- System: PostgreSQL
- Serwer: db
- Użytkownik: postgres
- Hasło: DB_PASSWORD z pliku .env
- Baza: blog

## 6. Monitoring

```bash
docker compose --profile monitoring up -d --build
```

Prometheus:
http://localhost:9090

Grafana:
http://localhost:3000

Domyślne logowanie Grafany:
admin / admin

Źródło danych Prometheus:
http://prometheus:9090

## 7. Endpointy API

- GET /api/posts – lista ogłoszeń
- POST /api/posts – dodawanie ogłoszenia
- DELETE /api/posts/<id> – usuwanie ogłoszenia
- GET /api/search?q=slowa – wyszukiwanie
- GET /health – healthcheck
- GET /metrics – metryki Prometheus

## 8. Testy

```bash
pip install -r backend/requirements.txt
python -m unittest discover -s tests
```

## 9. Sieci i wolumeny

frontend:
- Nginx
- Backend

backend:
- Backend
- PostgreSQL
- Redis
- Adminer
- Prometheus
- Grafana

Wolumen:
- db-data – trwałe dane PostgreSQL

## 10. CI/CD

GitHub Actions automatycznie robi testy działania

