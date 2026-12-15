# DevOps Assignments

A collection of hands-on assignments covering Linux fundamentals, Python programming, and a Flask application backed by MongoDB. Each project folder contains its source files and the supporting materials available for that assignment.

![Repository overview showing the Linux, Python, and Flask assignments](repository-overview.png)

## Assignments

### Linux Basics

[`Linux_Basics_Dipanshu/`](Linux_Basics_Dipanshu/) contains command-line practice and task screenshots. Topics include creating and renaming files and directories, viewing and searching text, working with ZIP archives, downloading files, changing permissions, setting environment variables, and checking storage, memory, uptime, and SSH service status.

### Python and Bash

[`Python_and_Bash_Dipanshu/`](Python_and_Bash_Dipanshu/) contains four Python exercises, screenshots, assignment documents, and a task overview graphic. The exercises cover:

- Assigning a letter grade from a numeric score.
- Storing, updating, and displaying student grades with a dictionary.
- Writing text to `notes.txt` and reading it back.

Run the scripts with Python 3 from the assignment directory. Run `Writing_To_A_file.py` before `ReadingFromAFile.py` if the sample file needs to be created or refreshed.

### Flask and MongoDB

[`Flask and MongoDB/`](Flask%20and%20MongoDB/) contains a small Flask signup application. It renders a form, inserts submitted form fields into MongoDB, displays a success page, and serves sample JSON data at `/api`. Screenshots of the pages and submission outcomes are included in the folder.

Install the listed Python dependencies from that directory with `pip install -r requirements.txt`. The app expects a MongoDB connection string in the `MONGO_URI` environment variable. Start it with `python app.py` after configuring the database connection.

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
└── Flask and MongoDB/
    ├── app.py
    ├── requirements.txt
    ├── backend/
    ├── templates/
    └── screenshots
```
