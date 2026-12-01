FROM python:3.12-alpine

# Отключаем запись .pyc, чтобы работать при read_only: true
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Non-root пользователь (в дополнение к cap_drop: ALL и no-new-privileges)
RUN addgroup -S app && adduser -S app -G app

WORKDIR /app
COPY --chown=app:app app.py .

USER app

EXPOSE 8090
CMD ["python", "app.py"]