# Online Food Ordering - Microservices
Eight Flask microservices and one API Gateway, matching the classroom architecture.

| Component | Port | Gateway route |
|---|---:|---|
| API Gateway | 5000 | Entry point |
| User | 5001 | /api/users |
| Restaurant | 5002 | /api/restaurants |
| Menu | 5003 | /api/menu |
| Cart | 5004 | /api/cart |
| Order | 5005 | /api/orders |
| Payment | 5006 | /api/payments |
| Tracking | 5007 | /api/tracking |
| Delivery | 5008 | /api/deliveries |

Each service has its own SQLite file. Install with `py -m venv .venv`, activate `.venv`, then `python -m pip install -r requirements.txt`. Start each service in its own terminal from the repository root; activate the same venv in every terminal:
`python user_service/app.py`, `python restaurant_service/app.py`, `python menu_service/app.py`, `python cart_service/app.py`, `python order_service/app.py`, `python payment_service/app.py`, `python tracking_service/app.py`, `python delivery_service/app.py`, `python api_gateway/app.py`.

Test `http://127.0.0.1:5000/api/users` and `http://127.0.0.1:5000/api/restaurants`. Create a user with:
`curl.exe -X POST http://127.0.0.1:5000/api/users -H "Content-Type: application/json" -d "{\"name\":\"Asha\",\"email\":\"asha@example.com\"}"`

Render: deploy nine Web Services from this repository. Leave Root Directory blank; build command `pip install -r requirements.txt`. Start commands:
- `gunicorn user_service.app:app`
- `gunicorn restaurant_service.app:app`
- `gunicorn menu_service.app:app`
- `gunicorn cart_service.app:app`
- `gunicorn order_service.app:app`
- `gunicorn payment_service.app:app`
- `gunicorn tracking_service.app:app`
- `gunicorn delivery_service.app:app`
- `gunicorn api_gateway.app:app`

For the gateway service, set USER_SERVICE_URL, RESTAURANT_SERVICE_URL, MENU_SERVICE_URL, CART_SERVICE_URL, ORDER_SERVICE_URL, PAYMENT_SERVICE_URL, TRACKING_SERVICE_URL, DELIVERY_SERVICE_URL to the corresponding backend public Render URLs (no trailing slash). Do not use localhost in production.

Auto-deploy demo: change the restaurant seed in `restaurant_service/app.py` from Campus Cafe to Karunya Food Court, commit and push. Render auto-deploys the changed service when Auto-Deploy is On Commit. The service DB only seeds when empty; for an already-existing local DB, delete the local restaurants.db while the service is stopped to recreate sample data, or perform a one-time database update.

This is a classroom prototype. Payment is simulated. SQLite on an ephemeral Render filesystem is not durable; use managed databases for production.
