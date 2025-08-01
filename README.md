# 🚀 django-ninja-marketplace-template


> This is a starter template for Django marketplace projects. It uses django-ninja to work with asynchronous API

---

## 📦 Requirements

[![Docker](https://img.shields.io/badge/🐳_Docker-2496ED?logo=docker&logoColor=white)](https://docker.com)[![Docker Compose](https://img.shields.io/badge/🚀_Docker_Compose-2496ED?logo=docker&logoColor=white)](https://docs.docker.com/compose/)[![GNU Make](https://img.shields.io/badge/🛠_GNU_Make-FF4F00?logo=gnu&logoColor=white)](https://www.gnu.org/software/make/)

---

## 🛠 Tech Stack
  
### 🧩 Core Stack
[![Django](https://img.shields.io/badge/Django-555555?logo=django)](https://djangoproject.com)[![Django Ninja](https://img.shields.io/badge/Django_Ninja-555555)](https://django-ninja.rest-framework.com)[![Pydantic](https://img.shields.io/badge/Pydantic-555555)](https://pydantic.dev)[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-555555?logo=postgresql)](https://postgresql.org)  
### 🧠 Dependency Injection
[![Punq](https://img.shields.io/badge/Punq-555555)](https://github.com/bobthemighty/punq)
### 📚 Essential Libraries
[![orjson](https://img.shields.io/badge/orjson-555555)](https://github.com/ijl/orjson)[![Elastic APM](https://img.shields.io/badge/Elastic_APM-555555?logo=elastic)](https://elastic.co/apm)[![django-environ](https://img.shields.io/badge/django_environ-555555)](https://github.com/joke2k/django-environ)
### 🧪 Testing Suite
[![pytest](https://img.shields.io/badge/pytest-555555?logo=pytest)](https://pytest.org)[![pytest-django](https://img.shields.io/badge/pytest_django-555555)](https://pytest-django.readthedocs.io)[![Factory Boy](https://img.shields.io/badge/Factory_Boy-555555)](https://factoryboy.readthedocs.io)[![Faker](https://img.shields.io/badge/Faker-555555)](https://faker.readthedocs.io)

---

## ⚡️ Getting Started

### 1. Clone the repository:

```bash
   git clone https://github.com/your_username/your_repository.git
   cd your_repository
```

### 2. Install all required packages in `Requirements` section.

### 3. Set up environment configuration:

>Create `.env` file in project root with:

```
# Django
DJANGO_SECRET_KEY=djangosecretkey
DJANGO_PORT=8000

# PostgreSQL
POSTGRES_DB=yourdb
POSTGRES_USER=youruser
POSTGRES_PASSWORD=yourpassword
POSTGRES_HOST=postgres
POSTGRES_PORT=5432

# APM Monitoring
APM_SECRET_TOKEN=apmsecrettoken
```

### 4. Configure local settings (for development): 

>Create `/core/project/settings/local.py` with:

```Python
from .main import *

DEBUG = True
ELASTIC_APM['DEBUG'] = DEBUG
```

### Implemented Commands

* `make app` - launch full stack (app + database)
* `make app-logs` - stream application container logs
* `make app-down` - stop all containers and networks
* `make storages` - start only database
* `make storages-logs` - monitor database container logs
* `make storages-down` - shut down storage container
### Django Operations

* `make migrations` - make migrations to models
* `make migrate` - apply pending migrations to database
* `make collectstatic` - gather static files in production location
* `make superuser` - create Django admin account
