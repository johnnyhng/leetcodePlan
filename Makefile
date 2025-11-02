# Makefile for LeetCode Study Plan App

# Use .env file for environment variables
include .env
export

# Default command
.PHONY: all
all: up

# Bring up the application
.PHONY: up
up:
	@echo "Starting up services..."
	docker-compose up -d --build

# Bring down the application
.PHONY: down
down:
	@echo "Stopping services..."
	docker-compose down

# View logs
.PHONY: logs
logs:
	@echo "Tailing logs..."
	docker-compose logs -f --tail=200

# View service status
.PHONY: ps
ps:
	@echo "Checking service status..."
	docker-compose ps

# Reset the application state (removes volumes)
.PHONY: reset
reset:
	@echo "Resetting application and removing data volumes..."
	docker-compose down -v
