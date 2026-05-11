# CLAUDE.md — BookSL Master Reference

## What is this file?
This file is the single source of truth for the BookSL project.
It documents every decision made — what we built, why we built it that way,
and how everything fits together. Any engineer (or AI assistant) picking up
this project reads this file first.

---

## Project Overview

**Product name:** BookSL
**Type:** Multi-tenant SaaS — Appointment Booking Platform
**Target market:** Small businesses in Sri Lanka — salons, doctor clinics
**Core value:** Replace WhatsApp + paper bookings with a professional,
automated booking system

---

## The Problem We Are Solving

Small businesses in Sri Lanka (salons, clinics) manage appointments via
WhatsApp messages and physical diaries. This causes:
- Double bookings
- No-shows with no accountability
- No payment collection upfront
- Zero automated reminders
- No visibility into business performance

BookSL fixes all of this.

---

## Who Uses BookSL?

Two types of users:

1. **Business owners (tenants)**
   - Salons, clinics, any appointment-based business
   - They sign up, configure their business, manage bookings
   - They pay BookSL a monthly subscription

2. **End customers**
   - Customers of those businesses
   - They visit the booking page, pick a slot, pay, get a reminder

---

## Core Features

| Feature | Description |
|---|---|
| Tenant onboarding | Business signs up, creates account, sets up profile |
| Working hours | Define open/close times per day of week |
| Services | Define services offered (e.g. haircut, consultation) |
| Agents | Define staff members who provide services |
| Slot generation | Auto-generate available time slots based on hours + duration |
| Customer booking | Customer picks service, agent, slot and books |
| Payments | Card payment collected at booking (via payment gateway) |
| Reminders | WhatsApp message sent on day of appointment |
| Dashboard | Business owner sees all bookings, revenue, upcoming appointments |

---

## Architecture Decision: Multi-Tenancy

**What it means:** One platform, many businesses. Each business (tenant)
has completely isolated data. Salon A cannot see Salon B's customers or bookings.

**How we implement it:** Every database table that holds business-specific
data has a `tenant_id` column. Every API query filters by `tenant_id`.
This is called the **shared database, shared schema** pattern — the simplest
and most cost-effective approach for early-stage SaaS.

**Why not separate databases per tenant?** Too expensive and complex to manage
at this stage. We can migrate later if a tenant demands it.

---

## Tech Stack

| Layer | Technology | Why |
|---|---|---|
| Language | Python 3.12 | AI/ML ecosystem, clean syntax, production-proven |
| Web framework | FastAPI | Modern, fast, auto-generates API docs, async-ready |
| Database | PostgreSQL | Relational, reliable, industry standard |
| ORM | SQLAlchemy | Maps Python classes to database tables |
| Migrations | Alembic | Tracks and applies database schema changes |
| Authentication | JWT tokens | Stateless, scalable auth standard |
| Payments | PayHere (Sri Lanka) | Local payment gateway, supports cards |
| Reminders | WhatsApp Business API | Highest open rate in Sri Lanka |
| Frontend | React + TailwindCSS | Component-based UI, rapid development |
| Deployment | Railway or Render | Simple, Git-based deployment |
| Version control | Git + GitHub | Industry standard |

---

## Project Folder Structure

```
booksl/
├── app/
│   ├── core/           # Config, settings, security, database connection
│   ├── api/            # All HTTP endpoints (routes)
│   │   └── v1/         # API version 1
│   ├── models/         # Database table definitions (SQLAlchemy models)
│   ├── schemas/        # Request/response data shapes (Pydantic)
│   ├── services/       # Business logic — the brain of the application
│   └── main.py         # Application entry point
├── alembic/            # Database migration files
├── tests/              # Automated tests
├── .env                # Secret keys — NEVER commit this to Git
├── .env.example        # Template showing what .env needs (safe to commit)
├── .gitignore          # Files Git should never track
├── requirements.txt    # All Python dependencies
├── README.md           # Project overview for GitHub
└── CLAUDE.md           # This file — master reference
```

**Why this structure?**
Each folder has one responsibility. When something breaks, you know
exactly where to look. When you add a feature, you know exactly where
it lives. This is called Separation of Concerns — one of the most
important principles in software engineering.

---

## Why each folder exists

**`core/`** — The foundation everything else depends on.
Database connection lives here. App settings live here. Security
functions (password hashing, JWT generation) live here. Nothing in
`core/` depends on anything else in the app.

**`api/`** — The front door of your application.
HTTP requests come in here. Nothing else. No business logic here.
API layer calls the service layer and returns a response.

**`models/`** — The shape of your data in the database.
A `Tenant` model. A `Booking` model. An `Agent` model. These are
Python classes that map directly to database tables.

**`schemas/`** — The shape of your data at the API boundary.
What does a valid booking request look like? What does the response
look like? Pydantic schemas enforce and validate this.

**`services/`** — The brain of the application.
All business logic lives here. "Can this slot be booked?" "Has this
customer already booked today?" "Generate all available slots for
this tenant." Services are called by the API layer. Services call
the models layer.

---

## Git Workflow

Every change follows this flow:

```
1. Create a feature branch:    git checkout -b feature/slot-generation
2. Write code
3. Stage changes:              git add .
4. Commit with message:        git commit -m "feat: generate time slots for tenant"
5. Push branch:                git push origin feature/slot-generation
6. Merge to main when done:    git checkout main && git merge feature/slot-generation
```

**Commit message format:**
```
type: short description

Types:
  feat     → new feature
  fix      → bug fix
  refactor → code restructure, no behaviour change
  docs     → documentation only
  test     → adding tests
  chore    → setup, config, tooling
```

**The golden rule:** `main` branch is always deployable.
Never push broken code to `main`.

---

## Learning Roadmap

### Phase 1 — Days 1 to 30: Python Foundations
Every concept learned is applied directly to BookSL logic.

| Days | Concept | BookSL Application |
|---|---|---|
| 1–5 | Functions, loops, lists | Slot generation engine |
| 6–10 | Dictionaries, data structures | Tenant config, service catalogue |
| 11–17 | OOP — classes, methods | Tenant, Booking, Agent classes |
| 18–23 | Error handling, modules | Validation, reusable utilities |
| 24–30 | File I/O, environment vars | Config loading, .env pattern |

**Milestone:** A command-line version of BookSL that generates slots,
takes a booking, and saves it to a JSON file.

### Phase 2 — Days 31 to 60: Backend Engineering
| Days | Concept | BookSL Application |
|---|---|---|
| 31–36 | PostgreSQL + SQL | Design and create all tables |
| 37–42 | SQLAlchemy ORM | Python models for every table |
| 43–48 | FastAPI fundamentals | First working API endpoints |
| 49–54 | Authentication + JWT | Tenant login, protected routes |
| 55–60 | Multi-tenancy pattern | Tenant isolation across all endpoints |

**Milestone:** A fully working REST API. Postman can hit every endpoint.
Tenants can register, log in, and manage bookings via API.

### Phase 3 — Days 61 to 90: Full Product
| Days | Concept | BookSL Application |
|---|---|---|
| 61–67 | React fundamentals | Booking UI for customers |
| 68–72 | API integration | Frontend talks to backend |
| 73–76 | Payments | PayHere card payment flow |
| 77–80 | WhatsApp reminders | Twilio / WhatsApp Business API |
| 81–85 | Testing | Unit tests for critical logic |
| 86–90 | Deployment | Live on Railway, custom domain |

**Milestone:** BookSL is live on the internet. A real salon can sign up
and a real customer can book an appointment.

---

## Key Engineering Principles We Follow

**1. Separation of concerns**
Every piece of code has one job. API handles requests. Services handle
logic. Models handle data. Never mix them.

**2. Never hardcode secrets**
API keys, passwords, database URLs go in `.env` only. Never in code.
Never in Git.

**3. Fail loudly in development, gracefully in production**
During development, errors should crash and tell you everything.
In production, errors should be caught, logged, and return a clean
message to the user.

**4. Every feature starts as a function**
Before touching the database or the API, write the pure logic as a
Python function. Test it. Then wire it up.

**5. Commit early, commit often**
Small commits are better than large ones. Each commit should do one
thing and have a clear message.

---

## Environment Setup (Fresh Machine)

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/booksl.git
cd booksl

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate        # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your actual values

# 5. Run database migrations
alembic upgrade head

# 6. Start the development server
uvicorn app.main:app --reload
```

---

## Status Log

| Date | Milestone | Status |
|---|---|---|
| Day 0 | Project setup, GitHub repo, CLAUDE.md | ✅ Complete |
| Day 1 | Slot generation engine in pure Python | ⏳ Next |

---

*This file is updated as the project grows.
Every major decision gets documented here with the reason why.*
