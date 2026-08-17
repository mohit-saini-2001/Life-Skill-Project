# Life Skills App for School Aged Children

## Table of Contents

- [Life Skills App for School Aged Children](#life-skills-app-for-school-aged-children)
  - [Table of Contents](#table-of-contents)
  - [Overview](#overview)
  - [Team Members, Contributions and Contacts](#team-members-contributions-and-contacts)
  - [Project Installation and Running](#project-installation-and-running)
    - [1. Download the Project](#1-download-the-project)
  - [2. Project Running](#2-project-running)
  - [A. Using Docker Compose (recommended for Linux/WSL users)](#a-using-docker-compose-recommended-for-linuxwsl-users)
  - [B. Manually setup of Backend, Frontend, redis and celery](#b-manually-setup-of-backend-frontend-redis-and-celery)
    - [**Backend Setup**](#backend-setup)
    - [Frontend Setup](#frontend-setup)
    - [**Redis Setup**](#redis-setup)
    - [**Celery Beat and Worker Setup**](#celery-beat-and-worker-setup)
    - [**Tips**](#tips)
    - [Troubleshooting](#troubleshooting)
  - [Acknowledgements](#acknowledgements)
    - [Frontend](#frontend)
    - [Backend](#backend)
    - [Async \& Messaging](#async--messaging)
    - [Data \& Utils](#data--utils)
    - [Generative AI](#generative-ai)
    - [DevOps](#devops)
    - [Documentation](#documentation)
    - [Collaboration](#collaboration)
    - [Testing](#testing)

## Overview

**IIT Madras** | **T22025 - Software Engineering Project** | **Team 36**

## Team Members, Contributions and Contacts

| Name | Contribution | GitHub Username | Student Email |
|------|--------------|---------|-------------|
| Aditi Nath | **Project Lead**, Scrum Master and Testing | [Github-Aditi](https://github.com/21f1004947) | <21f1004947@ds.study.iitm.ac.in> |
| Aditya Pharwa | Frontend Developer and Software Architect | [Github-Aditya](https://github.com/23f2004659) | <23f2004659@ds.study.iitm.ac.in> |
| Diwakar Madhavan | Backend Developer | [Github-Diwakar](https://github.com/22f2000629) | <22f2000629@ds.study.iitm.ac.in> |
| Gokul Amirthan J | Frontend Developer | [Github-Gokul](https://github.com/code-with-gokul) | <22f2000109@ds.study.iitm.ac.in> |
| Mohit Saini | Backend Developer | [Github-Mohit](https://github.com/21f1004013) | <21f1004013@ds.study.iitm.ac.in> |
| Sachin Kumar Mishra | Testing | [Github-Sachin](https://github.com/21f1006665) | <21f1006665@ds.study.iitm.ac.in> |
| Susheel Kumar Shukla | Documentation, **Quality Assurance** | [Github-Susheel](https://github.com/skshuklak) | <22f1000835@ds.study.iitm.ac.in> |

[Return to Table of Contents](#table-of-contents)

## Project Installation and Running

This guide explains how to set up and run the project on **Ubuntu/Mac OS** or **Windows**.

### 1. Download the Project

- If you have downloaded the `.zip` file from Google Drive or GitHub:

```bash
unzip life-skill-project-may-2025-se-May-36-main.zip
```

- Rename the extracted folder to: `life-skill-project-may-2025-se-May-36`

- This directory contains frontend and backend folders.

## 2. Project Running

- You can run the project in two ways:

  - **A. Using Docker Compose** (recommended for Linux/WSL users)

  - **B. Manually setup of Backend, Frontend, redis and celery** (manual setup for Ubuntu/Mac OS or Windows)

## A. Using Docker Compose (recommended for Linux/WSL users)

Docker Compose will set up a virtual environment, network, and dependencies automatically.

- First Check Docker installation in your system:

```bash
docker compose --version
```

- If not installed:

```bash
sudo apt-get install docker-compose
```

- Run the project:

```bash
cd life-skill-project-may-2025-se-May-36
docker compose up --build
```

**Example Output:**

```terminal
> docker compose up --build
[+] Running 8/8
[+] Running 8/8
 ✔ life-skill-project-may-2025-se-may-36-frontend         Built          0.0s 
 ✔ life-skill-project-may-2025-se-may-36-backend          Built          0.0s 
 ✔ life-skill-project-may-2025-se-may-36-celery           Built          0.0s 
 ✔ life-skill-project-may-2025-se-may-36-celery-beat      Built          0.0s
 ✔ life-skill-project-may-2025-se-may-36-redis            Built          0.0s
 ✔ Container app-backend                                  Created        9.3s 
 ✔ Container app-frontend                                 Created        9.3s 
 ✔ Container celery-worker                                Created        9.4s 
 ✔ Container celery-beat                                  Created        9.4s
 ✔ Container redis                                        Created        9.4s
app-backend   | Starting Life Skills App Backend...
app-backend   | Running database migrations...
app-backend   | Starting Life Skills App Backend...
app-backend   | Running database migrations...
app-frontend  |   ➜  Local:   http://localhost:5173/
app-frontend  |   ➜  Network: http://172.18.0.4:5173/
app-frontend  |   ➜  Vue DevTools: Open http://localhost:5173/__devtools__/ as a separate window
app-frontend  |   ➜  Vue DevTools: Press Alt(⌥)+Shift(⇧)+D in App to toggle the Vue DevTools
app-frontend  |   VITE v6.3.5  ready in 30035 ms
app-frontend  |   ➜  Local:   http://localhost:5173/
redis         | 1:C 16 Aug 2025 12:06:24.240 * oO0OoO0OoO0Oo Redis is starting oO0OoO0OoO0Oo
redis         | 1:C 16 Aug 2025 12:06:24.240 * Redis version=7.4.5, bits=64, commit=00000000, modified=0, pid=1, just started
redis         | 1:M 16 Aug 2025 12:06:24.242 * monotonic clock: POSIX clock_gettime
redis         | 1:M 16 Aug 2025 12:06:24.315 * Running mode=standalone, port=6379.
redis         | 1:M 16 Aug 2025 12:06:24.384 * Server initialized
redis         | 1:M 16 Aug 2025 12:06:24.575 * Loading RDB produced by version 7.4.5
redis         | 1:M 16 Aug 2025 12:06:24.594 * RDB age 175 seconds
redis         | 1:M 16 Aug 2025 12:06:24.594 * RDB memory usage when created 1.32 Mb
redis         | 1:M 16 Aug 2025 12:06:24.605 * Done loading RDB, keys loaded: 1, keys expired: 0.
redis         | 1:M 16 Aug 2025 12:06:24.606 * DB loaded from disk: 0.222 seconds
redis         | 1:M 16 Aug 2025 12:06:24.606 * Ready to accept connections tcp
celery-beat   | INFO:googleapiclient.discovery_cache:file_cache is only supported with oauth2client<4.0.0
celery-beat   | INFO:googleapiclient.discovery_cache:file_cache is only supported with oauth2client<4.0.0
celery-worker | INFO:googleapiclient.discovery_cache:file_cache is only supported with oauth2client<4.0.0
```

- To stop the project, use the following command:
  
  ```bash
  Ctrl + C
  ```

**Useful Docker Compose Commands:**

- To stop the project, use the `docker compose down -v` command to stop the project.
- To delete the project, use the `docker compose rm` command to delete the project.
- To remove cached images, use the `docker image prune` command to remove the cached images.
- To remove unused volumes, use the `docker volume prune` command to remove the unused volumes.
- Use `docker compose logs` to view the logs of the project.
- Use 'docker compose --help' to view all available commands.
- Dowload Docker Desktop for Windows/MacOS from [Docker Desktop](https://www.docker.com/products/docker-desktop). See the attached Screenshots below for references:
  ![alt text](uploads/docker-desktop-sc.png "Docker Desktop")

## B. Manually setup of Backend, Frontend, redis and celery

(manual setup for Ubuntu/Mac OS or Windows)

### **Backend Setup**

On **Ubuntu/Mac OS**

```bash
# 1. Clone the repository
git clone https://github.com/21f1004013/life-skill-project-may-2025-se-May-36
# 2. Navigate to backend directory
cd ./life-skill-project-may-2025-se-May-36/backend
# 3. Create a Python virtual environment
python3 -m venv .venv # Choose your desired virtual environment name
# 4. Activate the virtual environment
source .venv/bin/activate
# 5. Install dependencies
pip3 install -r requirements.txt
# 6. Migrate and initialize the database
flask db init
flask db migrate -m "Initial Migration"
flask db upgrade
# 7. Run the backend
python3 app.py
```

On Windows

```powershell
# 1. Clone the repository
git clone 

# 2. Navigate to backend directory
cd .\life-skill-project-may-2025-se-May-36\backend

# 3. Create a Python virtual environment
python3 -m venv .venv # Choose your desired virtual environment name

# 4. Activate the virtual environment
.\.venv\Scripts\activate

# 5. Install dependencies
pip install -r requirements.txt

# 6. Migrate and initialize the database
flask db init
flask db migrate -m "Initial Migration"
flask db upgrade

# 7. Run the backend
python3 app.py
```

[Return to Table of Contents](#table-of-contents)

### Frontend Setup

On **Ubuntu/Mac OS**

```bash
# 1. Navigate to the frontend directory
cd ./life-skill-project-may-2025-se-May-36/frontend

# 2. Install dependencies
npm install

# 3. Run the development server
npm run
```

On **Windows**

```powershell
# 1. Navigate to the frontend directory
cd .\life-skill-project-may-2025-se-May-36\frontend

# 2. Install dependencies
npm install

# 3. Run the development server
npm run
```

Example Output:

```arduino
  App running at:
  - Local:   http://localhost:5173/
  - Network: http://0.0.0.0:5173/
```

### **Redis Setup**

- For runing the Redis server

  On **Ubuntu/Mac OS**
  
  ```bash
  cd ./life-skill-project-may-2025-se-May-36/backend
  redis-server
  ```

  On **Windows**

  ```powershell
  cd .\life-skill-project-may-2025-se-May-36\backend
  redis-server
  ```

### **Celery Beat and Worker Setup**

- Running the Celery beat to schedule tasks
  
  On **Ubuntu/Mac OS**

  ```bash
  cd ./life-skill-project-may-2025-se-May-36/backend
  celery -A main beat -l info
  ```
  
  On **Windows**
  
  ```powershell
  cd .\life-skill-project-may-2025-se-May-36\backend
  celery -A main beat -l info
  ```

- Running the Celery worker to consume messages from the queue

  On **Ubuntu/Mac OS**

  ```bash
  cd ./life-skill-project-may-2025-se-May-36/backend
  celery -A main worker -l info
  ```

  On **Windows**

  ```powershell
  cd .\life-skill-project-may-2025-se-May-36\backend
  celery -A main worker -l info
  ```

### **Tips**

- The above commands are executed from the root directory of the project.
- Run backend and frontend in separate terminals for better development workflow.
- The frontend communicates with the backend via API.
- Also use separate terminals for running the redis-server, celerybeat and celery worker.
- If you face installation issues, contact the development team.

### Troubleshooting

**Ubuntu/Mac OS:**

- If you get Permission denied on npm install, try:

```bash
sudo npm install
```

- If python3 is not found, install it:

```bash
sudo apt install python3
```

**Windows:**

- If npm is not recognized, make sure Node.js is installed and added to PATH.

[Return to Table of Contents](#table-of-contents)

## Acknowledgements

We have used listed Tools and Technologies for this project:

<div align="center">

### Frontend

![Vue.js](https://img.shields.io/badge/Vue.js-35495E?logo=vue.js&logoColor=4FC08D&style=for-the-badge)
![JavaScript](https://img.shields.io/badge/JavaScript-323330?logo=javascript&logoColor=F7DF1E&style=for-the-badge)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=fff&style=for-the-badge)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=fff&style=for-the-badge)
![Vite](https://img.shields.io/badge/Vite-646CFF?logo=vite&logoColor=fff&style=for-the-badge)
![Axios](https://img.shields.io/badge/Axios-5A29E4?logo=axios&logoColor=fff&style=for-the-badge)
![CryptoJS](https://img.shields.io/badge/CryptoJS-black?style=for-the-badge)
![Tailwind](https://img.shields.io/badge/Tailwind-06B6D4?logo=tailwindcss&logoColor=fff&style=for-the-badge)
![ESLint](https://img.shields.io/badge/ESLint-4C4C4C?logo=eslint&logoColor=fff&style=for-the-badge)
![Gravatar](https://img.shields.io/badge/Gravatar-000000?logo=gravatar&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### Backend

![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=fff&style=for-the-badge)
![Flask RESTful](https://img.shields.io/badge/Flask%20RESTful-000000?logo=flask&logoColor=fff&style=for-the-badge)
![Flask JWT Extended](https://img.shields.io/badge/Flask%20JWT%20Extended-000000?logo=flask&logoColor=fff&style=for-the-badge)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?logo=python&logoColor=fff&style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-4285F4?logo=sqlite&logoColor=fff&style=for-the-badge)
![Flask Migrate](https://img.shields.io/badge/Flask%20Migrate-000000?logo=flask&logoColor=fff&style=for-the-badge)
![Marshmallow](https://img.shields.io/badge/Marshmallow-00A3E0?style=for-the-badge)
![Alembic](https://img.shields.io/badge/Alembic-5C2D91?style=for-the-badge)

</div>

<div align="center">

### Async & Messaging

![Celery](https://img.shields.io/badge/Celery-37814A?logo=celery&logoColor=fff&style=for-the-badge)
![Redis](https://img.shields.io/badge/Redis-DC382D?logo=redis&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### Data & Utils

![PyJWT](https://img.shields.io/badge/PyJWT-black?style=for-the-badge)
![Requests](https://img.shields.io/badge/Requests-005571?style=for-the-badge)
![Python Dotenv](https://img.shields.io/badge/Python%20Dotenv-3670A0?style=for-the-badge)
![Draw.io](https://img.shields.io/badge/Draw.io-000000?logo=draw.io&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### Generative AI

![AIStudioGoogle](https://img.shields.io/badge/AI%20Studio%20Google-000000?logo=google&logoColor=fff&style=for-the-badge)
![Gemini](https://img.shields.io/badge/Gemini-000000?logo=gemini&logoColor=fff&style=for-the-badge)
![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?logo=google-cloud&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### DevOps

![VS Code](https://img.shields.io/badge/V%20S%20Code-0078D7?logo=visual-studio-code&logoColor=fff&style=for-the-badge)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=fff&style=for-the-badge)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-2496ED?logo=docker&logoColor=fff&style=for-the-badge)
![Docker Desktop](https://img.shields.io/badge/Docker%20Desktop-2496ED?logo=docker&logoColor=fff&style=for-the-badge)
![Shell Script](https://img.shields.io/badge/Shell_Script-121011?logo=gnu-bash&logoColor=fff&style=for-the-badge)
![Postman](https://img.shields.io/badge/Postman-FF6C37?logo=postman&logoColor=fff&style=for-the-badge)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### Documentation

![Swagger](https://img.shields.io/badge/Swagger-85EA2D?logo=swagger&logoColor=000&style=for-the-badge)
![Markdown](https://img.shields.io/badge/Markdown-000000?logo=markdown&logoColor=fff&style=for-the-badge)
![Google Docs](https://img.shields.io/badge/Google%20Docs-4285F4?logo=google-docs&logoColor=fff&style=for-the-badge)
![Jira](https://img.shields.io/badge/Jira-0052CC?logo=jira&logoColor=fff&style=for-the-badge)
![Figma](https://img.shields.io/badge/Figma-F24E1E?logo=figma&logoColor=fff&style=for-the-badge)
![Google Slides](https://img.shields.io/badge/Google%20Slides-4285F4?logo=google-slides&logoColor=fff&style=for-the-badge)
![OBS Studio](https://img.shields.io/badge/OBS%20Studio-FF0000?logo=obs-studio&logoColor=fff&style=for-the-badge)
![shields.io](https://img.shields.io/badge/shields.io-000000?logo=shields.io&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### Collaboration

![Git](https://img.shields.io/badge/Git-F05032?logo=git&logoColor=fff&style=for-the-badge)
![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=fff&style=for-the-badge)
![GitHub Issues](https://img.shields.io/badge/GitHub%20Issues-000000?logo=github&logoColor=fff&style=for-the-badge)
![Google Meet](https://img.shields.io/badge/Google%20Meet-008000?logo=google-meet&logoColor=fff&style=for-the-badge)
![Google Space](https://img.shields.io/badge/Google%20Space-4285F4?logo=google&logoColor=fff&style=for-the-badge)

</div>

<div align="center">

### Testing

![Pytest](https://img.shields.io/badge/Pytest-000000?logo=pytest&logoColor=fff&style=for-the-badge)
![pytest-cov](https://img.shields.io/badge/pytest-cov-000000?logo=pytest&logoColor=fff&style=for-the-badge)
![pytest-mock](https://img.shields.io/badge/pytest-mock-000000?logo=pytest&logoColor=fff&style=for-the-badge)
![pytest-flask](https://img.shields.io/badge/pytest-flask-000000?logo=pytest&logoColor=fff&style=for-the-badge)
![pytest-sqlalchemy](https://img.shields.io/badge/pytest-sqlalchemy-000000?logo=pytest&logoColor=fff&style=for-the-badge)

</div>

[Return to Table of Contents](#table-of-contents)
