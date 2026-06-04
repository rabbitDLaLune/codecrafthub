# CodeCraftHub

CodeCraftHub is a simple personalized learning platform API built with **Python Flask**. It allows users to manage courses they want to learn by creating, viewing, updating, and deleting course records.

This project is designed for beginners who are learning the basics of **REST APIs**, **CRUD operations**, and **JSON file storage**.

Instead of using a database, CodeCraftHub stores course data in a simple JSON file called `courses.json`.

---

## 1. Project Overview

CodeCraftHub helps developers track courses they want to learn.

Each course includes:

- Course ID
- Course name
- Description
- Target completion date
- Current status
- Created timestamp

The API supports the four main CRUD operations:

| Operation | Meaning |
|---|---|
| Create | Add a new course |
| Read | View all courses or one course |
| Update | Edit an existing course |
| Delete | Remove a course |

---

## 2. Features

- Create a new course
- View all courses
- View a single course by ID
- Update an existing course
- Delete a course
- Store data in `courses.json`
- Automatically create `courses.json` if it does not exist
- Validate required fields
- Validate course status values
- Validate target date format
- Return JSON responses
- Beginner-friendly Flask REST API structure

---

## 3. Project Structure

The project folder should look like this:

```text
codecrafthub/
├── app.py
├── courses.json
├── requirements.txt
└── README.md
```

### File Explanation

| File | Description |
|---|---|
| `app.py` | Main Flask application containing all API routes |
| `courses.json` | JSON file used to store course data |
| `requirements.txt` | List of Python packages needed for the project |
| `README.md` | Project documentation |

---

## 4. Requirements

Before running this project, make sure you have:

- Python 3 installed
- pip installed
- Basic knowledge of terminal commands
- A code editor such as VS Code
- curl, Postman, or browser for testing API endpoints

---

## 5. Installation Instructions

### Step 1: Create the project folder

```bash
mkdir codecrafthub
cd codecrafthub
```

### Step 2: Create the required files

Create these files inside the `codecrafthub` folder:

```text
app.py
courses.json
requirements.txt
README.md
```

### Step 3: Add dependencies to `requirements.txt`

Open `requirements.txt` and add:

```text
Flask==3.0.0
Werkzeug==3.0.1
```

### Step 4: Install dependencies

Run this command:

```bash
python3 -m pip install -r requirements.txt
```

If your system uses `python` instead of `python3`, use:

```bash
python -m pip install -r requirements.txt
```

### Step 5: Prepare `courses.json`

Open `courses.json` and add:

```json
[]
```

If this file does not exist, the Flask app will create it automatically.

---

## 6. How to Run the Application

Start the Flask server with:

```bash
python3 app.py
```

If your system uses `python`, run:

```bash
python app.py
```

You should see output similar to this:

```text
CodeCraftHub API is starting...
Data file: /home/project/codecrafthub/courses.json
API URL: http://localhost:5000
Running on http://127.0.0.1:5000
```

The API will run at:

```text
http://localhost:5000
```

To check if the API is working, open this in your browser:

```text
http://localhost:5000/api/courses
```

Expected response when there are no courses:

```json
{
  "success": true,
  "count": 0,
  "courses": []
}
```

---

## 7. API Endpoints Documentation

### Base URL

```text
http://localhost:5000
```

---

## Get All Courses

### Endpoint

```http
GET /api/courses
```

### Description

Returns all courses stored in `courses.json`.

### Example curl command

```bash
curl -X GET http://localhost:5000/api/courses
```

### Example successful response

```json
{
  "success": true,
  "count": 1,
  "courses": [
    {
      "id": 1,
      "name": "Python Basics",
      "description": "Learn Python fundamentals",
      "target_date": "2026-12-31",
      "status": "Not Started",
      "created_at": "2026-06-04 10:30:00"
    }
  ]
}
```

---

## Get One Course

### Endpoint

```http
GET /api/courses/<id>
```

### Description

Returns one course by its ID.

### Example curl command

```bash
curl -X GET http://localhost:5000/api/courses/1
```

### Example successful response

```json
{
  "success": true,
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2026-12-31",
    "status": "Not Started",
    "created_at": "2026-06-04 10:30:00"
  }
}
```

### Example error response

```json
{
  "success": false,
  "error": "Course not found"
}
```

---

## Add a New Course

### Endpoint

```http
POST /api/courses
```

### Description

Adds a new course to `courses.json`.

### Required JSON fields

| Field | Required | Example |
|---|---|---|
| `name` | Yes | `"Python Basics"` |
| `description` | Yes | `"Learn Python fundamentals"` |
| `target_date` | Yes | `"2026-12-31"` |
| `status` | Yes | `"Not Started"` |

Valid status values:

```text
Not Started
In Progress
Completed
```

### Example JSON payload

```json
{
  "name": "Python Basics",
  "description": "Learn Python fundamentals",
  "target_date": "2026-12-31",
  "status": "Not Started"
}
```

### Example curl command

```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2026-12-31",
    "status": "Not Started"
  }'
```

### Example successful response

```json
{
  "success": true,
  "message": "Course added successfully",
  "course": {
    "id": 1,
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2026-12-31",
    "status": "Not Started",
    "created_at": "2026-06-04 10:30:00"
  }
}
```

---

## Update a Course

### Endpoint

```http
PUT /api/courses/<id>
```

### Description

Updates an existing course by ID.

### Example JSON payload

```json
{
  "name": "Advanced Python",
  "description": "Learn Flask and REST APIs",
  "target_date": "2027-01-15",
  "status": "In Progress"
}
```

### Example curl command

```bash
curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Advanced Python",
    "description": "Learn Flask and REST APIs",
    "target_date": "2027-01-15",
    "status": "In Progress"
  }'
```

### Example successful response

```json
{
  "success": true,
  "message": "Course updated successfully",
  "course": {
    "id": 1,
    "name": "Advanced Python",
    "description": "Learn Flask and REST APIs",
    "target_date": "2027-01-15",
    "status": "In Progress",
    "created_at": "2026-06-04 10:30:00"
  }
}
```

### Partial update example

You can update only one field:

```bash
curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "Completed"
  }'
```

---

## Delete a Course

### Endpoint

```http
DELETE /api/courses/<id>
```

### Description

Deletes a course by ID.

### Example curl command

```bash
curl -X DELETE http://localhost:5000/api/courses/1
```

### Example successful response

```json
{
  "success": true,
  "message": "Course deleted successfully",
  "deleted_course": {
    "id": 1,
    "name": "Advanced Python",
    "description": "Learn Flask and REST APIs",
    "target_date": "2027-01-15",
    "status": "Completed",
    "created_at": "2026-06-04 10:30:00"
  }
}
```

---

## 8. Testing Instructions

Make sure the Flask server is running:

```bash
python3 app.py
```

Then open a second terminal and run the test commands below.

### Test 1: Get all courses

```bash
curl -X GET http://localhost:5000/api/courses
```

### Test 2: Add a course

```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Python Basics",
    "description": "Learn Python fundamentals",
    "target_date": "2026-12-31",
    "status": "Not Started"
  }'
```

### Test 3: Get one course

```bash
curl -X GET http://localhost:5000/api/courses/1
```

### Test 4: Update a course

```bash
curl -X PUT http://localhost:5000/api/courses/1 \
  -H "Content-Type: application/json" \
  -d '{
    "status": "Completed"
  }'
```

### Test 5: Delete a course

```bash
curl -X DELETE http://localhost:5000/api/courses/1
```

---

## 9. Error Testing

### Missing required field

This request is missing `description`.

```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "JavaScript Basics",
    "target_date": "2026-11-30",
    "status": "Not Started"
  }'
```

Expected response:

```json
{
  "success": false,
  "error": "Missing required field: description"
}
```

---

### Invalid status

```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "HTML Basics",
    "description": "Learn HTML structure",
    "target_date": "2026-11-30",
    "status": "Learning"
  }'
```

Expected response:

```json
{
  "success": false,
  "error": "Invalid status. Status must be: Not Started, In Progress, or Completed"
}
```

---

### Invalid date format

The correct date format is:

```text
YYYY-MM-DD
```

Example of invalid date:

```bash
curl -X POST http://localhost:5000/api/courses \
  -H "Content-Type: application/json" \
  -d '{
    "name": "CSS Basics",
    "description": "Learn CSS styling",
    "target_date": "31-12-2026",
    "status": "Not Started"
  }'
```

Expected response:

```json
{
  "success": false,
  "error": "Invalid target_date format. Use YYYY-MM-DD"
}
```

---

### Course not found

```bash
curl -X GET http://localhost:5000/api/courses/999
```

Expected response:

```json
{
  "success": false,
  "error": "Course not found"
}
```

---

## 10. Troubleshooting Common Issues

### Problem: `python: command not found`

Some environments use `python3` instead of `python`.

Use:

```bash
python3 app.py
```

Instead of:

```bash
python app.py
```

---

### Problem: `ModuleNotFoundError: No module named 'flask'`

Flask is not installed yet.

Run:

```bash
python3 -m pip install -r requirements.txt
```

Or install Flask manually:

```bash
python3 -m pip install Flask flask-cors
```

---

### Problem: Port 5000 is already in use

Another program may already be using port 5000.

You can either stop the other program or change the port in `app.py`.

Find this line:

```python
app.run(debug=True, host="0.0.0.0", port=5000)
```

Change it to:

```python
app.run(debug=True, host="0.0.0.0", port=5001)
```

Then run the app again and use:

```text
http://localhost:5001
```

---

### Problem: `courses.json` is empty or broken

If `courses.json` has invalid JSON, replace its content with:

```json
[]
```

Then restart the Flask server.

---

### Problem: curl command does not work

Make sure:

1. Your Flask server is running.
2. You are using the correct URL.
3. The port number is correct.
4. The JSON data uses double quotes.
5. You included this header for POST and PUT:

```bash
-H "Content-Type: application/json"
```

---

### Problem: Course ID not found

If you deleted a course, its ID no longer exists.

Check all available courses first:

```bash
curl -X GET http://localhost:5000/api/courses
```

Then use an existing course ID.

---

## 11. Beginner Explanation: What is a REST API?

A REST API allows different applications to communicate using HTTP requests.

In this project:

| HTTP Method | Purpose | Example |
|---|---|---|
| GET | Read data | Get all courses |
| POST | Create data | Add a new course |
| PUT | Update data | Edit a course |
| DELETE | Delete data | Remove a course |

The API sends and receives data using JSON format.

Example JSON:

```json
{
  "name": "Python Basics",
  "description": "Learn Python fundamentals",
  "target_date": "2026-12-31",
  "status": "Not Started"
}
```

---

## 12. Summary

CodeCraftHub is a beginner-friendly Flask REST API project. It teaches:

- How to build API routes using Flask
- How to use GET, POST, PUT, and DELETE
- How to send and receive JSON data
- How to store data in a JSON file
- How to test API endpoints using curl
- How to handle common API errors

This project is suitable for beginners learning backend development and REST API basics.
