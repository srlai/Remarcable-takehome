COMPOSE = docker compose

# --- App ---

.PHONY: compose-up
compose-up:
	$(COMPOSE) up --build -d

.PHONY: compose-rebuild
compose-rebuild:
	$(COMPOSE) build --no-cache
	$(COMPOSE) up -d

.PHONY: compose-down
compose-down:
	$(COMPOSE) down

# --- Django (needs compose-up first) ---

.PHONY: migrations
migrations:
	$(COMPOSE) exec django python src/manage.py makemigrations

.PHONY: migrate
migrate:
	$(COMPOSE) exec django python src/manage.py migrate

.PHONY: generate-schema
generate-schema:
	$(COMPOSE) exec django python src/manage.py spectacular --validate --file data/openapi-schema.yml

# --- Tests ---

# Runs in a temporary container with an in-memory database, so your local data is
# not touched. --build picks up new packages.
.PHONY: test
test:
	$(COMPOSE) run --rm --build -e SECRET_KEY=test-only django pytest -p no:cacheprovider

# --- Setup ---

# From a fresh clone to a running app. Safe to run again.
.PHONY: setup
setup:
	@$(MAKE) --no-print-directory check-tools
	@UV_PYTHON_INSTALL_BIN=0 uv python install
	@$(MAKE) --no-print-directory env
	uv sync
	uv run pre-commit install
	@$(MAKE) compose-up
	@url=http://$$($(COMPOSE) port django 8000); \
	echo "Waiting for $$url ..."; \
	curl -fsS -o /dev/null --retry 60 --retry-delay 1 --retry-all-errors $$url/health/ 2>/dev/null \
		|| { echo "The app did not start. Check: $(COMPOSE) logs django"; exit 1; }; \
	echo ""; \
	echo "Ready."; \
	echo "  Products  $$url/products/"; \
	echo "  API docs  $$url/api/docs/"; \
	echo "  Admin     $$url/admin/"; \
	echo "Log in to the admin with ADMIN_EMAIL and ADMIN_PASSWORD from .env."

.PHONY: check-tools
check-tools:
	@ok=yes; \
	if ! command -v uv >/dev/null; then \
		ok=no; echo "uv is missing. Run: brew install uv"; \
	fi; \
	if ! command -v docker >/dev/null; then \
		ok=no; echo "Docker is missing. Run: brew install --cask docker-desktop, then open it"; \
	elif ! docker info >/dev/null 2>&1; then \
		ok=no; echo "Docker isn't running. Open Docker Desktop, wait until it's ready, then try again"; \
	fi; \
	if [ $$ok = no ]; then echo "More help: Prerequisites in README.md"; exit 1; fi

# Creates .env with a random secret key and admin password; never touches an
# existing one.
.PHONY: env
env:
	@if [ -f .env ]; then \
		echo ".env already exists, leaving it alone"; \
	else \
		random() { uv run --no-project python -c "import secrets; print(secrets.token_hex($$1))"; }; \
		{ secret_key=$$(random 32) && admin_password=$$(random 12); } || { echo "Could not create .env"; exit 1; }; \
		umask 077; \
		sed -e "s/^SECRET_KEY=$$/SECRET_KEY=$$secret_key/" \
			-e "s/^ADMIN_PASSWORD=$$/ADMIN_PASSWORD=$$admin_password/" \
			.env.example > .env; \
		echo "Created .env"; \
	fi
