# DevOps Assignments

A collection of practical assignments exploring Linux administration, Python scripting, web development, version control, and containerization. Each project directory includes its source files and relevant supporting material such as documentation, screenshots, or an assignment archive.

![Overview of the Linux, Python and Bash, Flask and MongoDB, Git and GitHub, and Docker assignments](repository-overview.png)

## Projects

| Project | Focus | What you’ll find |
| --- | --- | --- |
| [Linux Basics](Linux_Basics_Dipanshu/) | Linux command line | Exercises in file management, text search, archives, permissions, environment variables, and system information. Includes screenshots and an assignment archive. |
| [Python and Bash](Python_and_Bash_Dipanshu/) | Python fundamentals | Four small programs for grade checking, student grade management, and file input/output, with instructions, screenshots, and assignment materials. |
| [Flask and MongoDB](Flask%20and%20MongoDB/) | Flask, forms, and MongoDB | A signup form that stores submissions in MongoDB, plus a sample JSON endpoint at `/api`. |
| [Git and GitHub Assignment](Git_and_Github_Assignment/) | Git workflow and Flask | A Flask signup and to-do application with MongoDB-backed submissions and a sample JSON endpoint. |
| [Docker with Node and Flask](Docker_with_Node_and_Flask/) | Docker Compose and services | An Express and EJS frontend connected to a Flask API, with both services configured to run through Docker Compose. |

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

## Repository contents

Each assignment is self-contained in its own directory. Project READMEs and included files provide further details about source code, routes, dependencies, and submission materials.
