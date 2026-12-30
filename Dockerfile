FROM python:3.14-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    UV_PYTHON_DOWNLOADS=never \
    PATH="/opt/venv/bin:$PATH"

COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /bin/uv

RUN useradd --create-home appuser

WORKDIR /opt/project

# Dependencies come before the source, so code edits don't reinstall them.
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen

COPY start.sh ./

RUN mkdir data && chown appuser:appuser data

COPY src ./src

USER appuser
