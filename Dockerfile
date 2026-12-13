# ==========================================
# STAGE 1: Build React frontend
# ==========================================

FROM node:22-alpine AS frontend-builder

WORKDIR /frontend

COPY frontend/package.json frontend/package-lock.json ./

RUN npm ci

COPY frontend/ .

ENV VITE_API_BASE_URL=/api/v1

RUN npm run build


# ==========================================
# STAGE 2: Python backend
# ==========================================

FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest \
    /uv /uvx /bin/

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV UV_LINK_MODE=copy

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev --no-install-project

COPY backend/ ./backend/

COPY --from=frontend-builder \
    /frontend/dist ./frontend/dist

ENV PATH="/app/.venv/bin:$PATH"

RUN useradd --create-home appuser

USER appuser

EXPOSE 8000

CMD ["uvicorn", "backend.app.main:app", \
     "--host", "0.0.0.0", "--port", "8000"]