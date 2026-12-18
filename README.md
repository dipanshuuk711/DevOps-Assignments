# DevOps Assignments

A portfolio of hands-on work in Linux, Python, Flask, MongoDB, and Git/GitHub. Each assignment folder contains its code, documentation, screenshots, or other submission materials.

![Overview of the Linux, Python and Bash, Flask and MongoDB, and Git/GitHub assignments](repository-overview.png)

## Assignments

### Linux Basics

[`Linux_Basics_Dipanshu/`](Linux_Basics_Dipanshu/) contains command-line exercises and screenshots covering file and directory operations, text inspection and search, ZIP archives, downloads, permissions, environment variables, storage, memory, uptime, and SSH service status. The assignment archive is included in the folder.

### Python and Bash

[`Python_and_Bash_Dipanshu/`](Python_and_Bash_Dipanshu/) contains four beginner Python exercises, screenshots, assignment documents, and an overview graphic. The exercises cover assigning a letter grade, managing student grades with a dictionary, and writing to and reading from a text file.

Run the scripts with Python 3 from the assignment directory. Run `Writing_To_A_file.py` before `ReadingFromAFile.py` if the sample file needs to be created or refreshed.

### Flask and MongoDB

[`Flask and MongoDB/`](Flask%20and%20MongoDB/) contains a Flask signup application. It accepts form submissions, saves the submitted fields to MongoDB, displays a success page, and serves sample JSON data at `/api`. Page and submission screenshots are included.

### Git and GitHub Assignment

[`Git_and_Github_Assignment/`](Git_and_Github_Assignment/) contains the latest assignment project: a Flask app with a signup form, a to-do item form, a success page, and a sample JSON endpoint at `/api`. Signup and to-do submissions are saved to MongoDB; the app provides `/`, `/todo`, `/success`, `/submittodoitem`, and `/api` routes. The assignment image is `Git.png`.

To run either Flask project, install its dependencies with `pip install -r requirements.txt`, set `MONGO_URI` to your MongoDB connection string, then start the app with `python app.py` from that project's directory.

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
└── Git_and_Github_Assignment/
    ├── README.md
    ├── Git.png
    ├── app.py
    ├── requirements.txt
    ├── backend/
    └── templates/
```
