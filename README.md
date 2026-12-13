# DevOps Assignments

A learning portfolio of completed assignments for practising Linux command-line fundamentals and introductory Python programming. Each folder includes assignment materials and supporting evidence such as screenshots, source code, or sample files.

![Overview of the DevOps Assignments repository](repository-overview.png)

## Project areas

### Linux Basics

[`Linux_Basics_Dipanshu/`](Linux_Basics_Dipanshu/) documents hands-on Linux command-line practice. The folder contains the assignment PDF archive, two supporting PNG images, a dedicated `Screenshots/` directory, and a README with topic details.

The work covers:

- Creating, renaming, and organizing files and directories with `mkdir` and `mv`.
- Viewing text with `cat`, `head`, and `tail`, and searching for patterns with `grep`.
- Creating and extracting archives with `zip` and `unzip`.
- Downloading files with `wget`, changing permissions with `chmod`, and defining environment variables with `export`.
- Inspecting block storage, memory and uptime, and the status of the SSH service.

Screenshots for these tasks are in [`Linux_Basics_Dipanshu/Screenshots/`](Linux_Basics_Dipanshu/Screenshots/).

### Python and Bash assignment

[`Python_and_Bash_Dipanshu/`](Python_and_Bash_Dipanshu/) contains the assignment PDF and ZIP archive, four Python scripts, a sample text file, task screenshots, and an [assignment overview graphic](Python_and_Bash_Dipanshu/Assignment_Overview.png).

The programming exercises practise:

1. **Conditionals — Grade Checker:** asks for a score and assigns A, B, C, D, or F using `if` / `elif` / `else`.
2. **Dictionaries — Student Grades:** adds or updates names and grades, prints stored grades, and provides a simple menu loop. Values are kept in memory while the program runs.
3. **Writing files:** opens `notes.txt` in write mode and stores a line of text. Write mode replaces existing file contents.
4. **Reading files:** opens `notes.txt` in read mode, uses `file.read()`, and displays the contents.

| Program | Purpose |
| --- | --- |
| [`Grade_Checker.py`](Python_and_Bash_Dipanshu/Grade_Checker.py) | Map a numeric score to a letter grade. |
| [`Students_Grades.py`](Python_and_Bash_Dipanshu/Students_Grades.py) | Add, update, and display student grades using a dictionary. |
| [`Writing_To_A_file.py`](Python_and_Bash_Dipanshu/Writing_To_A_file.py) | Create or overwrite `notes.txt` with sample content. |
| [`ReadingFromAFile.py`](Python_and_Bash_Dipanshu/ReadingFromAFile.py) | Read and print the contents of `notes.txt`. |

Run a program from its assignment directory with Python 3. For example:

```bash
cd Python_and_Bash_Dipanshu
python3 Grade_Checker.py
python3 Students_Grades.py
python3 Writing_To_A_file.py
python3 ReadingFromAFile.py
```

Run `Writing_To_A_file.py` before `ReadingFromAFile.py` if you need to create or refresh `notes.txt`.

## Repository layout

```text
DevOps-Assignments/
├── README.md
├── repository-overview.png
├── Linux_Basics_Dipanshu/
│   ├── README.md
│   ├── Linux_Basics_Dipanshu.zip
│   ├── supporting PNG images
│   └── Screenshots/
└── Python_and_Bash_Dipanshu/
    ├── README.md
    ├── Assignment_Overview.png
    ├── Assignment_2_Python_and_Bash_Dipanshu.pdf
    ├── Python_and_Bash_Dipanshu.zip
    ├── four Python programs and notes.txt
    └── Screenshots/
```
