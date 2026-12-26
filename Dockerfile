
# syntax=docker/dockerfile:1

# 1. Use Python Alpine base image


# 2. Python environment settings
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# 3. Set application directory
WORKDIR /app

# 4. Create restricted user and group
RUN addgroup -S appuser \
    && adduser -S -D -H -G appuser -s /sbin/nologin appuser \
    && chmod 755 /app \
    && mkdir -p /tmp \
    && chmod 1777 /tmp

# 5. Install application dependencies
RUN --mount=type=bind,source=requirements.txt,target=/tmp/requirements.txt,ro \
    python -m pip install --no-cache-dir -r /tmp/requirements.txt \
    && python -m pip uninstall --yes pip setuptools wheel

# 6. Copy application file with root ownership
# appuser can read but cannot modify app.py
COPY --chown=root:root --chmod=444 app.py ./app.py

# 7. Switch to restricted user
USER appuser

# 8. Application port
EXPOSE 8000

# 9. Start FastAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
