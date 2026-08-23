# Django AWS Production

Production-style Django REST API designed for hands-on AWS learning.

## Features
- Django + Django REST Framework
- PostgreSQL
- Docker + Docker Compose
- Gunicorn
- Health check
- Document CRUD + file upload
- Local media storage
- S3-ready production storage
- Structured stdout logging for CloudWatch
- Environment-based settings
- AWS deployment configuration templates

## Quick start
```bash
cp .env.example .env
docker compose up --build
```

Open:
- API health: http://localhost:8000/health/
- Documents: http://localhost:8000/api/documents/
- Admin: http://localhost:8000/admin/

Create migrations:
```bash
docker compose exec web python manage.py makemigrations
docker compose exec web python manage.py migrate
```

Create admin:
```bash
docker compose exec web python manage.py createsuperuser
```

## AWS learning path
1. Deploy Docker container to EC2
2. Move PostgreSQL to RDS
3. Move file storage to S3 using IAM Role
4. Configure CloudWatch logs
5. Push image to ECR
6. Deploy to ECS Fargate
7. Put ALB in front of ECS
8. Configure ECS Service Auto Scaling
9. Add CloudFront

## Important production settings
Set `DJANGO_SETTINGS_MODULE=config.settings.production` and configure:
- DATABASE_HOST
- DATABASE_NAME
- DATABASE_USER
- DATABASE_PASSWORD
- AWS_STORAGE_BUCKET_NAME
- AWS_REGION
- DJANGO_SECRET_KEY
- ALLOWED_HOSTS
