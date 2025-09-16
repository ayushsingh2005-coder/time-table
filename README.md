# Smart Timetable Generator

A web-based application to generate optimized class timetables from uploaded CSV data for courses, faculty, rooms, and students.

---

## Tech Stack

This project uses a modern, lightweight stack for both backend and frontend:

### Python 3
- **Purpose:** Main programming language for backend logic and data processing.

### Flask
- **Purpose:** Micro web framework to handle HTTP requests, file uploads, routing, and rendering HTML templates.
- **Usage:** Powers the web server (`app.py`), manages file uploads, and serves the dashboard.

### Pandas
- **Purpose:** Powerful data analysis and manipulation library.
- **Usage:** Reads CSV files, processes data, and generates the timetable in `timetable_generator.py`.

### HTML5 & CSS3
- **Purpose:** Structure and style the web dashboard.
- **Usage:** The dashboard UI is defined in `templates/dashboard.html` with custom CSS for a modern look.

### JavaScript
- **Purpose:** Adds interactivity to the dashboard (file upload progress, dynamic updates, etc.).
- **Usage:** Embedded in `dashboard.html` for handling file uploads, progress indicators, and timetable actions.

### Bootstrap & Font Awesome (via CDN)
- **Purpose:** UI components and icons for a clean, responsive interface.
- **Usage:** Used in `dashboard.html` for layout and iconography.

### Jinja2 (via Flask)
- **Purpose:** Templating engine to render dynamic HTML pages.
- **Usage:** Used by Flask to inject data into HTML templates.

---

## File Roles

- **`app.py`**: Main Flask application. Handles routing, file uploads, timetable generation, and file downloads.
- **`timetable_generator.py`**: Contains the logic to read uploaded CSV files and generate a timetable using Pandas.
- **`templates/dashboard.html`**: Frontend dashboard for uploading files, generating, and viewing the timetable.
- **`requirements.txt`**: Lists all Python dependencies needed to run the project.
- **`data/`**: Folder for input CSV files (courses, faculty, rooms, students) and the generated timetable Excel file.

This stack ensures the project is easy to set up, extend, and use, while providing a smooth user experience.

---

## Features

- Upload CSV files for courses, faculty, rooms, and students.
- Automatically generate a timetable and export it as Excel.
- Modern dashboard UI with upload progress and sample timetable preview.
- Download, print, or export the generated timetable.

## Project Structure

```
app.py
timetable_generator.py
requirements.txt
data/
    courses.csv
    faculty.csv
    rooms.csv
    students.csv
    timetable.xlsx
templates/
    dashboard.html
.vscode/
    settings.json
```

## How to Use

### 1. Install Requirements

```sh
pip install -r requirements.txt
```

### 2. Run the Application

```sh
python app.py
```

The app will be available at [http://localhost:5000](http://localhost:5000).

### 3. Upload Data

- Go to `/dashboard`.
- Upload all required CSV files:
  - Courses (`courses.csv`)
  - Faculty (`faculty.csv`)
  - Rooms (`rooms.csv`)
  - Students (`students.csv`)
- Click "Upload All Files".

### 4. Generate Timetable

- After uploading, click "Generate Timetable".
- The generated timetable will be available for download as `timetable.xlsx`.

## CSV File Formats

### Courses (`data/courses.csv`)

| course_id | course_name         | credits | group_id | possible_faculty | expected_students |
|-----------|--------------------|---------|----------|------------------|------------------|
| CSE101    | Data Structures    | 3       | G1       | F1;F2            | 60               |

### Faculty (`data/faculty.csv`)

| faculty_id | name    | expertise         | available_slots              |
|------------|---------|-------------------|------------------------------|
| F1         | Dr. A   | Data Structures   | Mon 9-11;Tue 9-11;Wed 9-11   |

### Rooms (`data/rooms.csv`)

| room_id | name        | capacity | features   |
|---------|-------------|----------|------------|
| R1      | Auditorium  | 200      | projector  |

### Students (`data/students.csv`)

| group_id | program      | semester | enrolled_students | electives                |
|----------|-------------|----------|-------------------|--------------------------|
| G1       | B.Tech CSE  | 2        | 120               | DS;Algo;OS;DM;Lab        |

## Code Overview

- [`app.py`](app.py): Flask web server, file upload, timetable generation, and download endpoints.
- [`timetable_generator.py`](timetable_generator.py): Reads CSVs and generates a timetable DataFrame.
- [`templates/dashboard.html`](templates/dashboard.html): Dashboard UI for uploads and timetable preview.

## License

MIT License