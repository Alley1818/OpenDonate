# OpenDonate

**An open-source, self-hosted publishing platform for independent creators.**

OpenDonate is a platform designed for creators who want to publish content, build an audience, and eventually receive direct support from their readers without depending on centralized creator platforms.

The project focuses on content ownership, extensibility, and a modern publishing experience.

> **Project status:** Active development (Alpha). Features and APIs may change.

## Why OpenDonate?

Most creator platforms require authors to operate within a centralized ecosystem, often with platform-specific restrictions, fees, and limited customization.

OpenDonate explores a different approach: a self-hosted platform where creators can manage their content and maintain control over their publishing environment.

The long-term goal is to combine a modern writing experience with community interaction, membership features, and cryptocurrency-based support.

## Features

### Implemented / In Development

- User registration and authentication
- JWT authentication using HTTP cookies
- Secure password hashing with Argon2
- Creator profiles and profile customization
- Content publishing and editing
- Public and restricted post visibility models
- Post likes and image attachments
- RESTful API with interactive documentation
- Database migrations using Alembic
- Automated backend tests with pytest

Some features are still being integrated or stabilized.

### Planned

- Rich-text article editor
- Comments and discussions
- Video attachments
- Membership tiers and exclusive content
- TON blockchain integration for creator support
- Content bookmarks and drafts
- Improved discovery and search
- Additional customization options

See [ROADMAP.md](ROADMAP.md) for planned development.

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI, Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy 2.0 |
| Migrations | Alembic |
| Authentication | AuthX, JWT, Argon2 |
| Frontend | React, Vite, JavaScript |
| HTTP | REST API |
| Testing | pytest |
| Infrastructure | Docker Compose |
| Dependency Management | uv |

## Architecture

OpenDonate uses a React frontend communicating with a FastAPI backend through a REST API.

The backend handles authentication, business logic, persistence, and content management. PostgreSQL stores application data, while Alembic manages database schema migrations.

```text
          React + Vite
               |
               | HTTP / REST
               v
          FastAPI Backend
               |
        Application Logic
               |
         SQLAlchemy ORM
               |
           PostgreSQL
```

The project is structured to allow new functionality to be introduced incrementally without requiring a complete architectural redesign.

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js and npm
- PostgreSQL or Docker
- uv
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/Alley1818/OpenDonate.git
cd OpenDonate
```

Install backend dependencies:

```bash
uv sync
```

Configure environment variables:

```bash
cp .env.example .env
```

Update `.env` with your local database credentials and application secrets.

Start the PostgreSQL service using the repository's Docker Compose configuration, then apply database migrations:

```bash
uv run alembic upgrade head
```

Start the backend:

```bash
uv run uvicorn backend.app.main:app --reload
```

API documentation is available at:

`http://localhost:8000/docs`

Start the frontend in a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend development server:

`http://localhost:5173`

> Local startup commands and environment configuration should be verified against the current project structure before release.

## Testing

The backend includes automated tests using pytest.

Run the test suite with:

```bash
uv run pytest
```

Tests are intended to cover authentication, database operations, API behavior, and application reliability.

## Development Roadmap

Development currently focuses on stabilizing the core publishing experience.

**Phase 1 — Core Platform**

Authentication, creator profiles, publishing, media uploads, and interactions.

**Phase 2 — Content Experience**

Rich-text editing, comments, drafts, bookmarks, and improved content management.

**Phase 3 — Creator Support**

Membership tiers, restricted content access, and TON-based payments.

**Phase 4 — Production Readiness**

Expanded automated testing, security improvements, performance optimization, and deployment documentation.

Detailed progress is tracked in [ROADMAP.md](ROADMAP.md).

## Contributing

Contributions, suggestions, and bug reports are welcome.

You can contribute by opening an issue, proposing improvements, or submitting a pull request.

For significant changes, please open an issue first to discuss the proposed implementation.

## License

OpenDonate is licensed under the [GNU Affero General Public License v3.0](LICENSE).

## Project Links

- [GitHub Repository](https://github.com/Alley1818/OpenDonate)
- [Development Roadmap](ROADMAP.md)
- [Changelog](CHANGELOG.md)
- [Issues](https://github.com/Alley1818/OpenDonate/issues)

---

**OpenDonate — Create, publish, and own your platform.**