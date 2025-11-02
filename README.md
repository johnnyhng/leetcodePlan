# LeetCode Study Plan Web App

This is a local, containerized web application for a 76-day LeetCode study plan.

## Features

- **76-Day Plan:** Covers 10 key topics with 2 problems per day.
- **Deterministic Generation:** The schedule is generated once and stored, ensuring a consistent plan.
- **Frontend:**
    - Filter by topic, difficulty, and day range.
    - Search by problem ID or title.
    - Track progress with checkboxes (stored in `localStorage`).
    - Export the plan to CSV or JSON.
    - Dark mode and responsive design.
- **Backend:**
    - Flask REST API.
    - MongoDB for data storage.
    - Automatic database seeding on the first run.

## Tech Stack

- **Frontend:** Next.js (TypeScript, Tailwind CSS, App Router)
- **Backend:** Flask (Python 3.11)
- **Database:** MongoDB
- **Reverse Proxy:** Nginx
- **Orchestration:** Docker Compose

## Prerequisites

- Docker Desktop or Docker Engine
- Docker Compose

## Getting Started

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd leetcode-plan
    ```

2.  **Environment Variables:**
    Create a `.env` file by copying the example file. The default values are suitable for the local Docker setup.
    ```bash
    cp .env.example .env
    ```

3.  **Update Problem Pools (Important):**
    The curated list of problems is located in `backend/app/data/pools.py`. Make sure this file is populated with the desired LeetCode problems before the first run.

4.  **Build and Run the Application:**
    Use the provided `Makefile` to bring up the services:
    ```bash
    make up
    ```
    This command will build the Docker images and start all the containers in detached mode.

5.  **Access the Application:**
    Once the containers are running, open your web browser and navigate to:
    [http://localhost](http://localhost)

## Makefile Commands

- `make up`: Build and start all services.
- `make down`: Stop and remove all services and networks.
- `make start`: Start the services in the background (does not rebuild).
- `make stop`: Stop the running services without removing them.
- `make logs`: Tail the logs from all services.
- `make ps`: Check the status of the services.
- `make reset`: Stop the services and remove all data volumes (useful for a clean restart or after updating the problem pools).

## How It Works

- **Nginx:** Acts as a reverse proxy, listening on port 80. Requests to `/api/` are forwarded to the backend service, and all other requests are sent to the frontend service.
- **Frontend (Next.js):** A React-based application that fetches the schedule from the backend and provides the user interface.
- **Backend (Flask):** A Python API that serves the schedule data from the database.
- **MongoDB:** A NoSQL database that stores the generated schedule and user progress.
- **Database Seeding:** On the first start, the backend checks if the `schedules` collection in MongoDB is empty. If it is, it runs the `generate_schedule.py` script to create the 76-day plan and inserts it into the database.
