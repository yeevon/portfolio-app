# Signal Forge

A web app for storing engineering test data files and finding them again.

Test files often end up scattered across shared drives, laptops and email. Signal Forge keeps each file in one place with the details of the run that produced it, such as the test stand, test type and operator.

This is a portfolio project, built with AI assistance. See [How AI was used](#how-ai-was-used) for who did what.

## What it does

- **Upload** a CSV file (up to 10 MB) with its run details: date, test stand, test type, operator, component tested and notes
- **Search** stored runs by file name or run detail, or list them all
- **Download** the original file, unchanged, by its test ID

Planned next: charting a run's data over time and comparing two runs. See the [spec](design/spec.md) and [backlog](design/backlog/).

## Stack

| Layer | Technology |
| --- | --- |
| Front end | React, Vite |
| Back end | Python, FastAPI, psycopg |
| Database | PostgreSQL, with dbmate migrations |
| Tests | Jest, React Testing Library, pytest, Playwright |

## Getting started

### Requirements

- [Node.js](https://nodejs.org/en/download) 22.13 or newer (not version 23)
- [uv](https://docs.astral.sh/uv/getting-started/installation), which also installs Python if needed
- [PostgreSQL](https://www.postgresql.org/download/), running locally
- [dbmate](https://github.com/amacneil/dbmate#installation)

The scripts are written for Linux and were developed on Ubuntu.

### Set up and run

```bash
git clone https://github.com/yeevon/signal-forge.git
cd signal-forge
./scripts/project-setup.sh
./scripts/dev-start-up.sh
```

The setup script tells you if a required tool is missing. It then creates `.env`, installs the packages, creates the database and applies the migrations. It may ask for your password to create the database.

- App: <http://localhost:5173>
- API docs: <http://localhost:8000/docs>

To try it out, upload a file from [sample_data](sample_data/). It has 10 simulated test files, including one over 10 MB that the app should reject.

### Run the tests

With PostgreSQL and the app running:

```bash
./scripts/run-tests.sh
```

The Playwright upload test adds one small run to your local database each time.

## API

| Method | Endpoint | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Check that the API is up |
| POST | `/api/upload_file` | Save a CSV file and its run details |
| GET | `/api/get_data` | List runs, with optional filters |
| GET | `/api/download_test` | Download a file by its ID |

## Project layout

```text
design/        Spec, feature stories and backlog
sample_data/   Simulated test files
scripts/       Setup, start-up and test scripts
src/backend/   FastAPI app, migrations and API tests
src/front-end/ React app, unit tests and Playwright tests
```

## Topics covered

- **Full-stack flow:** a React form, a REST API and a relational database working together
- **File handling:** uploading, checking, storing and returning files byte for byte
- **Database design:** related tables, foreign keys and versioned migrations
- **API design:** required and optional inputs, useful status codes and clear error messages
- **Safe SQL:** user input is always passed as parameters, never built into the query
- **Test automation:** unit, API, integration and end-to-end tests

## Development practices

- **Spec first:** features start from a written [spec](design/spec.md).
- **Small stories:** work is split into [stories](design/feature_1/) with tasks, a "Done when" list and what is out of scope.
- **Tests with each story:** tests are updated before a story is closed.
- **Database changes through migrations:** every table change is a versioned SQL file.
- **Simplest thing that works:** no extra layers for features that don't exist yet.
- **Recorded authorship:** the [changelog](CHANGELOG.md) separates my work from the AI's.

## How AI was used

I used Claude, an AI assistant, in a set role: a guide, not the builder. Those rules are in [CLAUDE.md](CLAUDE.md). It wrote code only when I asked for it.

| Who | What |
| --- | --- |
| **Me** | Spec, technical decisions, database tables, API endpoints, React components, and most of the stories |
| **AI-assisted** | Code I wrote with the AI explaining concepts, finding bugs and suggesting fixes, sometimes with example code |
| **AI-written, at my request** | Most of the automated tests, the page styling, the setup and test-run scripts, the sample data, the Story 5 write-up and this README |

The [changelog](CHANGELOG.md) has the full breakdown by date. AI guidance is listed there separately from the code that followed it.
