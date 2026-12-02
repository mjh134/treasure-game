FROM node:22-alpine AS frontend
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY index.html vite.config.js ./
COPY src ./src
RUN npm run build:h5

FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY server ./server
COPY --from=frontend /app/dist/build/h5 ./dist/build/h5
ENV CHAT_QUOTA_FILE=/data/chat-quota.sqlite3 DATA_FILE=/data/data.json
EXPOSE 3000
CMD ["python", "-m", "uvicorn", "server.main:app", "--host", "0.0.0.0", "--port", "3000", "--no-proxy-headers", "--workers", "1"]
