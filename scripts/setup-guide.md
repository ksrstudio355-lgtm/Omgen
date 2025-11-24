# Installation & Setup Guide for AeonVideo Backend and Frontend

---

## Backend: Python (FastAPI, Celery, PyTorch, etc.)

1. **System Dependencies:**
    - Review and execute items from `system-dependencies.md` (in root project)
2. **Setup Python Virtual Environment:**
    ```bash
    cd aeonvideo/backend
    python3 -m venv venv
    source venv/bin/activate
    pip install --upgrade pip
    pip install -r requirements.txt
    ```
3. **Configure Environment Variables:**
    - Copy `.env.example` to `.env` and fill DB/passwords/model paths etc.
4. **Database Initialization:**
    ```bash
    # (from backend/app/db directory, scripts will be provided)
    python init_db.py
    ```
5. **Start FastAPI Server:**
    ```bash
    uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
    ```
6. **Start Celery Worker:**
    ```bash
    celery -A app.tasks.celery_app worker --loglevel=info
    ```

---

## Frontend: React

1. **Install Node & NPM:**
    - See Node setup in `system-dependencies.md`

2. **Install Frontend Dependencies:**
    ```bash
    cd aeonvideo/frontend
    npm install
    # or
    yarn install
    ```
3. **Start Development Server:**
    ```bash
    npm start
    # or
    yarn start
    ```

---

## Launching All Services
- Use the provided bash scripts (`start_all.sh`, `setup_models.sh`, etc.) from the `scripts` folder for common tasks:
    - Download AI Models
    - Start/Stop Backend+Frontend
---

## File/Folder Notes
- `backend/requirements.txt`: Backend Python dependencies
- `system-dependencies.md`: System package setup for Ubuntu
- Scripts (`scripts/`): Automation for setup, start, stop
- Model weights: Keep in `models/` per `setup_models.sh`
- Data storage: Use `data/` for uploads, generations, indexes
- Postgres: Use the DB name/user setup per guide
- Redis: Defaults to localhost:6379

## Next Steps
- Begin implementation with backend skeleton, then frontend (see below)
