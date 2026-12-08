# Python File Organizer

A simple Python automation project that organizes files into different folders based on their file extensions.

## Features

- Automatically organizes files into categories.
- Supports Images, Documents, Videos, Audio, and Others.
- Creates category folders automatically.
- Asks for confirmation before organizing files.
- Displays the total number of files moved.

## Folder Structure

```text
python-file-organizer/
│
├── organizer.py
│
├── TestFiles/
│   └── .gitkeep
│
└── README.md
```

## File Categories

| Category | Supported Extensions |
|---|---|
| Images | .jpg, .jpeg, .png, .gif, .webp |
| Documents | .pdf, .docx, .txt, .pptx, .xlsx, .csv |
| Videos | .mp4, .mkv, .avi |
| Audio | .mp3, .wav, .aac |
| Others | All other file types |

## Requirements

- Python 3
- No external libraries required.

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Place the files you want to organize directly inside the `TestFiles` folder.
4. Run the following command:

```bash
python organizer.py
```

5. Enter `yes` when prompted to organize the files.
6. The files will automatically move into their respective category folders.

## Technologies Used

- Python
- OS Module
- Shutil Module

## Learning Outcome

This project helped me explore Python automation, file handling, directory management, and working with built-in Python modules.
