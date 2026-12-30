# DevOps Assignments

A collection of practical assignments exploring Linux administration, Python scripting, web development, version control, containerization, and cloud infrastructure. Each project directory includes source code or assignment materials such as documentation, screenshots, and archives.

![Overview of the six DevOps assignments, from Linux fundamentals through AWS deployment](repository-overview.png)

## Projects

| Project | Focus | What you’ll find |
| --- | --- | --- |
| [Linux Basics](Linux_Basics_Dipanshu/) | Linux command line | Exercises in file management, text search, archives, permissions, environment variables, and system information. Includes screenshots and an assignment archive. |
| [Python and Bash](Python_and_Bash_Dipanshu/) | Python fundamentals | Four small programs for grade checking, student grade management, and file input/output, with instructions, screenshots, and assignment materials. |
| [Flask and MongoDB](Flask%20and%20MongoDB/) | Flask, forms, and MongoDB | A signup form that stores submissions in MongoDB, plus a sample JSON endpoint at `/api`. |
| [Git and GitHub Assignment](Git_and_Github_Assignment/) | Git workflow and Flask | A Flask signup and to-do application with MongoDB-backed submissions and a sample JSON endpoint. |
| [Docker with Node and Flask](Docker_with_Node_and_Flask/) | Docker Compose and services | An Express and EJS frontend connected to a Flask API, with both services configured to run through Docker Compose. |
| [AWS Deployment](AWS_Deployment/) | AWS infrastructure and deployment | Three deployment patterns for the Express frontend and Flask backend: one EC2 host, separate EC2 hosts, and ECS services using ECR and a VPC. Includes the assignment PDF and an architecture overview. |

## Getting started

Choose a project above and follow its project README where available or the instructions below. The command-line assignments do not need a shared setup; the web projects have their own dependencies.

### Python exercises

Use Python 3 and run a script from its project directory. For example:

```sh
cd Python_and_Bash_Dipanshu
python3 Grade_Checker.py
```

Run `Writing_To_A_file.py` before `ReadingFromAFile.py` if `notes.txt` needs to be created or refreshed. The writer replaces the file contents each time it runs.

### Flask applications

The [Flask and MongoDB](Flask%20and%20MongoDB/) and [Git and GitHub](Git_and_Github_Assignment/) projects each include a `requirements.txt`. From the relevant project directory, install the dependencies, set `MONGO_URI` to a MongoDB connection string, and start the app:

```sh
pip install -r requirements.txt
export MONGO_URI="your-mongodb-connection-string"
python app.py
```

Both projects load environment values from a `.env` file when one is present. Open the local address printed by Flask. The `/api` route serves the sample JSON data included with each project.

### Docker application

The [Docker with Node and Flask](Docker_with_Node_and_Flask/) project requires Docker Engine and Docker Compose. From its directory, start the services with:

```sh
docker compose up --build -d
```

Open <http://localhost:3000> for the frontend. The Compose setup also publishes the Flask API on port `8000`. Stop and remove the containers with `docker compose down`.

### AWS deployment

The [AWS Deployment](AWS_Deployment/) assignment documents three ways to deploy the Docker-with-Node-and-Python application:

1. Run Nginx, the Express frontend, and the Flask backend on one Amazon Linux 2023 EC2 instance. Express calls Flask locally, and Flask stores form submissions in MongoDB Atlas.
2. Split the frontend and backend across two EC2 instances. Nginx and Express run on the frontend host; Express reaches Flask on port `8000` through the private network, with access restricted to the frontend security group.
3. Build separate frontend and backend images, push them to Amazon ECR, and run the services on Amazon ECS with ECS Express Mode and VPC networking. MongoDB Atlas remains the database.

The assignment PDF contains the deployment walkthrough and screenshots. Its recorded live endpoints are listed in [AWS_Deployment/README.md](AWS_Deployment/README.md); EC2 public IP addresses can change when an instance is stopped and started.

## Repository contents

Each assignment is self-contained in its own directory. Project READMEs and included files provide further details about source code, routes, dependencies, and submission materials.
