# roy-demo

A product catalogue demo built with Django.

- **Admin** (Django admin): add and edit products, categories and tags, or load sample data with one click.
- **Product pages** (Django templates with a little JavaScript): search by name or description, filter by category and tags, sort, and open a product.
- **API** (Django REST framework): a read-only API that the product pages get their data from.

It uses Python 3.14, Django 5.2 and SQLite, and runs in Docker.

## Prerequisites

You need uv and Docker. On a Mac with [Homebrew](https://brew.sh):

```
brew install uv
brew install --cask docker-desktop
```

Keep the `--cask`: without it you only get the `docker` command, not the app that runs the containers. Then open Docker Desktop and wait until it's running.

On Linux, or without Homebrew, follow the install pages for [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Docker](https://docs.docker.com/get-docker/). You also need `git`, `make` and `curl`, which a Mac already has once you've run `xcode-select --install`.

You don't need to install Python or create a `.venv`. uv does both.

## Setup

1. From the project folder, run:

   ```
   make setup
   ```

   This creates `.env`, installs the packages and the pre-commit hook, and starts the app.

2. Open the [admin](http://localhost:8010/admin/) and log in as `admin@example.com`. The password was created for you: copy `ADMIN_PASSWORD` from `.env`.

3. Click **Reset to golden data** to load 40 products, 7 categories and 15 tags. This deletes everything already in the database, including other users.

4. Open the [products page](http://localhost:8010/products/).

| | URL |
|---|---|
| Products | http://localhost:8010/products/ |
| Admin | http://localhost:8010/admin/ |
| API docs | http://localhost:8010/api/docs/ |

If port 8010 is taken, set `DJANGO_PORT` in `.env` and run `make compose-up`.

## Run the tests

```
make test
```

This runs the tests in a temporary Docker container with an in-memory database, so your data isn't touched. Docker has to be running, but the app doesn't.

For a quicker run while coding, use `uv run pytest`.

## Assumptions

**Scope**

- It's a demo that runs on one machine, so there is no production setup.
- Admin is the only place to add or edit data. The API is read-only and needs no login.
- Prices have no currency, and products have no variations such as size or colour.

**Products**

- Only active products are public. New products start inactive.
- An active product needs at least one category. Tags are optional.
- Two products can have the same name. Each link ends with a public ID that tells them apart.

**Categories and tags**

- A category can't be deleted while a product uses it. A tag can.
- Categories can be renamed. Tag names can't be changed once created.

**Search and filters**

- Search looks at the name and description.
- The products page filters by one category at a time and any number of tags. With several tags, a product needs only one of them.
- Search, category and tags combine, so a product has to match all three.

The reasons behind these are in [docs/decisions.md](docs/decisions.md).

## AI attribution

| Part | What I gave | What Claude (Anthropic) did |
|---|---|---|
| Sample data | The size (40 products, 7 categories, 15 tags), the product rules, and that every use case must be covered | Drafted the dataset for my review, then built it |
| Tests | The rules to protect, and to keep the suite small | Wrote the tests |
| Product pages | What people should be able to do: search, filter and sort in a table | Wrote the Django templates, JavaScript and styling |

## Other commands

| Command | What it does |
|---|---|
| `make compose-up` / `make compose-down` | start or stop the app |
| `make compose-rebuild` | rebuild without the cache, then start |
| `make migrations` / `make migrate` | create or apply migrations (start the app first) |
| `make generate-schema` | write the OpenAPI schema to `data/openapi-schema.yml` (start the app first) |
| `docker compose logs -f django` | follow the logs, including warnings about N+1 queries |

To start over with an empty database, run `make compose-down`, delete `data/db.sqlite3`, then run `make compose-up`.

Changing `ADMIN_PASSWORD` in `.env` doesn't change an existing admin's password. Change it in the admin instead. **Reset to golden data** sets it back to the one in `.env`.
