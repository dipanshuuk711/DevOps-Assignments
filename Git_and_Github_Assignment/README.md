# Git and GitHub Assignment

This folder contains a Flask application with signup and to-do forms, a MongoDB backend, and a sample JSON API.

![Repo overview png] (/Git.png)

## Features

- `GET /` displays the signup form; `POST /` saves its submitted fields to MongoDB.
- `GET /todo` displays the to-do form; `POST /submittodoitem` saves the submitted item to MongoDB.
- Successful submissions redirect to `/success`.
- `GET /api` returns the sample data in `backend/data.json` as JSON.

## Run locally

1. Install Python dependencies: `pip install -r requirements.txt`.
2. Set the `MONGO_URI` environment variable to your MongoDB connection string. The app also loads values from a `.env` file if present.
3. Run `python app.py` from this directory and open the local address printed by Flask.

The assignment graphic is available as [`Git.png`](Git.png).
