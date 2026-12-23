# DevOps Assignments

A portfolio of hands-on work in Linux, Python, Flask, MongoDB, Git/GitHub, and Docker. Each assignment folder contains its code, documentation, screenshots, or other submission materials.

![Overview of the Linux, Python and Bash, Flask and MongoDB, Git/GitHub, and Docker assignments](repository-overview.png)

## Assignments

### Linux Basics

[`Linux_Basics_Dipanshu/`](Linux_Basics_Dipanshu/) contains command-line exercises and screenshots covering file and directory operations, text inspection and search, ZIP archives, downloads, permissions, environment variables, storage, memory, uptime, and SSH service status. The assignment archive is included in the folder.

### Python and Bash

[`Python_and_Bash_Dipanshu/`](Python_and_Bash_Dipanshu/) contains four beginner Python exercises, screenshots, assignment documents, and an overview graphic. The exercises cover assigning a letter grade, managing student grades with a dictionary, and writing to and reading from a text file.

Run the scripts with Python 3 from the assignment directory. Run `Writing_To_A_file.py` before `ReadingFromAFile.py` if the sample file needs to be created or refreshed.

### Flask and MongoDB

[`Flask and MongoDB/`](Flask%20and%20MongoDB/) contains a Flask signup application. It accepts form submissions, saves the submitted fields to MongoDB, displays a success page, and serves sample JSON data at `/api`. Page and submission screenshots are included.

### Git and GitHub Assignment

[`Git_and_Github_Assignment/`](Git_and_Github_Assignment/) contains a Flask app with a signup form, a to-do item form, a success page, and a sample JSON endpoint at `/api`. Signup and to-do submissions are saved to MongoDB; the app provides `/`, `/todo`, `/success`, `/submittodoitem`, and `/api` routes. The assignment image is `Git.png`.

### Docker with Node.js and Flask

[`Docker_with_Node_and_Flask/`](Docker_with_Node_and_Flask/) contains a two-service web application. An Express and EJS frontend serves the form on port `3000` and sends submissions to a Flask JSON API on port `8000`. Flask validates the submitted name and password and stores records in MongoDB. Docker Compose builds and runs both services on a shared network; the frontend reaches the backend at `http://backend:8000/api` using the Compose service name. The folder includes both Dockerfiles, the Compose configuration, application source, a README, and [`assignment-overview.png`](Docker_with_Node_and_Flask/assignment-overview.png).

From that folder, start the application with `docker compose up --build -d`, inspect it at `http://localhost:3000`, and stop it with `docker compose down`. Configure `MONGO_URL` in `backend/.env` for the MongoDB connection.

To run either standalone Flask project, install its dependencies with `pip install -r requirements.txt`, set `MONGO_URI` to your MongoDB connection string, then start the app with `python app.py` from that project's directory.

## Repository structure

```text
DevOps-Assignments/
├── README.md
├── repository-overview.png
├── Linux_Basics_Dipanshu/
│   ├── README.md
│   ├── Linux_Basics_Dipanshu.zip
│   └── Screenshots/
├── Python_and_Bash_Dipanshu/
│   ├── README.md
│   ├── Assignment_Overview.png
│   ├── Python scripts and notes.txt
│   └── Screenshots/
├── Flask and MongoDB/
│   ├── app.py
│   ├── requirements.txt
│   ├── backend/
│   └── templates/
├── Git_and_Github_Assignment/
│   ├── README.md
│   ├── Git.png
│   ├── app.py
│   └── requirements.txt
└── Docker_with_Node_and_Flask/
    ├── README.md
    ├── assignment-overview.png
    ├── docker-compose.yaml
    ├── Dockerfile-frontend
    ├── Dockerfile-backend
    ├── frontend/
    └── backend/
```
