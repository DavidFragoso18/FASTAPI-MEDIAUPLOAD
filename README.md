
# 🚀 S3 + Media Upload FastAPI

A portfolio-ready backend API built with FastAPI that demonstrates secure authentication, presigned AWS S3 uploads, and metadata storage with SQLModel.  
The goal is to showcase a production-like, cloud-deployable service for user file uploads at scale (assignments, images, documents, etc.).

---

## ✨ Features

- 🔐 **JWT Authentication** — secure signup/login with password hashing  
- ☁️ **Direct-to-S3 Uploads** — clients upload directly to AWS S3 using presigned POST URLs  
- 📂 **File Management** — confirm uploads, store metadata (type, size, etag), list user files  
- 📥 **Secure Downloads** — generate short-lived presigned GET URLs  
- 🛠 **Swagger UI** — interactive docs at `/docs`  
- 🐳 **Dockerized** — ready for AWS App Runner with Gunicorn (port 8080)  
- 🗄 **SQLite (local) → Postgres (prod)** — SQLModel + SQLAlchemy ORM  

---

## 📂 Project Structure

```
fastapi-media-upload-api-app/
├─ app/
│  ├─ main.py            # FastAPI entrypoint
│  ├─ core/              # Config + security (JWT, bcrypt)
│  ├─ db.py              # DB init + session
│  ├─ models.py          # SQLModel tables (User, MediaObject)
│  ├─ schemas.py         # Pydantic schemas
│  ├─ deps.py            # Current user dependency
│  ├─ services/s3.py     # Presigned POST/GET helpers
│  └─ routers/           # Auth, Users, Uploads
├─ requirements.txt      # Python deps
├─ Dockerfile            # Prod image (Gunicorn + Uvicorn workers)
└─ .env.example          # Example env vars
```

---

## 🔄 How it Works

1. **Sign up** → `POST /auth/signup` with `{ email, password }`  
2. **Login** → `POST /auth/login` → get a JWT token  
3. **Authorize** → Paste `Bearer <token>` in Swagger  
4. **Presign Upload** → `POST /uploads/presign` → get `url + fields` for S3 form upload  
5. **Upload File** → Browser or curl POSTs file directly to S3  
6. **Confirm Upload** → `POST /uploads/confirm` with the S3 key  
7. **List Files** → `GET /uploads` → see your uploads  
8. **Download File** → `GET /uploads/download-url?key=...` → time-limited URL  

---

## 🛠 Running Locally

1. Clone repo & install deps
   ```bash
   python -m venv .venv
   . .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   cp .env.example .env
   ```

2. Run with Uvicorn
   ```bash
   python -m uvicorn app.main:app --host 127.0.0.1 --port 8080 --reload
   ```

3. Open:
   - Swagger UI → [http://127.0.0.1:8080/docs](http://127.0.0.1:8080/docs)  
   - Health check → [http://127.0.0.1:8080/healthz](http://127.0.0.1:8080/healthz)  

> ⚠️ Note: `/uploads/presign` requires valid AWS credentials (`AWS_REGION`, `S3_BUCKET`) in your environment.

---

## 🐳 Deploying with Docker

Build and run locally:

```bash
docker build -t media-upload-api .
docker run -p 8080:8080 --env-file .env media-upload-api
```
