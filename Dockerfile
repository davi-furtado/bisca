FROM python:3.15-slim
COPY --from=ghcr.io/astral-sh/uv:0.14 /uv /usr/local/bin/
ENV UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never PYTHONUNBUFFERED=1
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project
ENV PATH="/app/.venv/bin:$PATH"
COPY . .
# usuário sem privilégios, dono da pasta em que o programa grava
RUN useradd --create-home app && chown app /app
USER app
CMD ["python", "main.py"]
