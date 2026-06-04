"""
CodeCraftHub Flask REST API

This app allows users to manage learning courses using CRUD operations.
Course data is stored in a JSON file called courses.json.

Endpoints:
GET    /dashboard            - Open the frontend dashboard
POST   /api/courses          - Add a new course
GET    /api/courses          - Get all courses
GET    /api/courses/stats    - Get course statistics
GET    /api/courses/<id>     - Get one course
PUT    /api/courses/<id>     - Update a course
DELETE /api/courses/<id>     - Delete a course
"""

import json
import os
from datetime import datetime

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS


# Create the Flask app
app = Flask(__name__)

# Allow frontend JavaScript to call this API
CORS(app)


# JSON file used to store course data
DATA_FILE = "courses.json"

# Allowed course status values
VALID_STATUSES = ["Not Started", "In Progress", "Completed"]


def create_file_if_not_exists():
    """
    Create courses.json automatically if it does not exist.
    The file starts with an empty list.
    """
    if not os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "w", encoding="utf-8") as file:
                json.dump([], file, indent=4)
        except OSError:
            pass


def load_courses():
    """
    Load all courses from courses.json.

    Returns:
        A list of courses if successful.
        None if there is a file read error.
    """
    create_file_if_not_exists()

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        # If the JSON file is empty or broken, return an empty list
        return []

    except OSError:
        # File read error
        return None


def save_courses(courses):
    """
    Save the courses list into courses.json.

    Returns:
        True if saving is successful.
        False if there is a file write error.
    """
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(courses, file, indent=4)
        return True

    except OSError:
        return False


def get_next_id(courses):
    """
    Generate the next course ID.

    If there are no courses, the first ID will be 1.
    Otherwise, it will be the highest existing ID + 1.
    """
    if not courses:
        return 1

    return max(course["id"] for course in courses) + 1


def find_course(courses, course_id):
    """
    Find a course by its ID.
    """
    for course in courses:
        if course["id"] == course_id:
            return course

    return None


def validate_required_fields(data):
    """
    Check whether all required fields are provided.
    """
    required_fields = ["name", "description", "target_date", "status"]

    for field in required_fields:
        if field not in data or str(data[field]).strip() == "":
            return f"Missing required field: {field}"

    return None


def validate_status(status):
    """
    Check whether the status is valid.
    """
    if status not in VALID_STATUSES:
        return (
            "Invalid status. Status must be: "
            "Not Started, In Progress, or Completed"
        )

    return None


def validate_date_format(target_date):
    """
    Check whether target_date follows YYYY-MM-DD format.
    Example: 2026-12-31
    """
    try:
        datetime.strptime(target_date, "%Y-%m-%d")
        return None

    except ValueError:
        return "Invalid target_date format. Use YYYY-MM-DD"


@app.route("/")
def home():
    """
    Simple home route to confirm the API is running.
    """
    return jsonify({
        "message": "Welcome to CodeCraftHub API",
        "dashboard": "http://localhost:5000/dashboard",
        "endpoints": {
            "create": "POST /api/courses",
            "read_all": "GET /api/courses",
            "stats": "GET /api/courses/stats",
            "read_one": "GET /api/courses/<id>",
            "update": "PUT /api/courses/<id>",
            "delete": "DELETE /api/courses/<id>"
        }
    }), 200


@app.route("/dashboard")
def dashboard():
    """
    Serve the frontend dashboard.

    Put your index.html file in the same folder as app.py.
    Then open: http://localhost:5000/dashboard
    """
    return send_from_directory(".", "index.html")


@app.route("/api/courses", methods=["POST"])
def add_course():
    """
    Add a new course.

    Expected JSON body:
    {
        "name": "Python Basics",
        "description": "Learn Python fundamentals",
        "target_date": "2026-12-31",
        "status": "Not Started"
    }
    """
    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "error": "Request body is required"
        }), 400

    required_error = validate_required_fields(data)
    if required_error:
        return jsonify({
            "success": False,
            "error": required_error
        }), 400

    status_error = validate_status(data["status"])
    if status_error:
        return jsonify({
            "success": False,
            "error": status_error
        }), 400

    date_error = validate_date_format(data["target_date"])
    if date_error:
        return jsonify({
            "success": False,
            "error": date_error
        }), 400

    courses = load_courses()

    if courses is None:
        return jsonify({
            "success": False,
            "error": "Unable to read courses.json"
        }), 500

    new_course = {
        "id": get_next_id(courses),
        "name": data["name"].strip(),
        "description": data["description"].strip(),
        "target_date": data["target_date"],
        "status": data["status"],
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    courses.append(new_course)

    if not save_courses(courses):
        return jsonify({
            "success": False,
            "error": "Unable to write to courses.json"
        }), 500

    return jsonify({
        "success": True,
        "message": "Course added successfully",
        "course": new_course
    }), 201


@app.route("/api/courses", methods=["GET"])
def get_all_courses():
    """
    Get all courses.
    """
    courses = load_courses()

    if courses is None:
        return jsonify({
            "success": False,
            "error": "Unable to read courses.json"
        }), 500

    return jsonify({
        "success": True,
        "count": len(courses),
        "courses": courses
    }), 200


@app.route("/api/courses/stats", methods=["GET"])
def get_course_stats():
    """
    Get statistics about all courses.
    """
    courses = load_courses()

    if courses is None:
        return jsonify({
            "success": False,
            "error": "Unable to read courses.json"
        }), 500

    status_counts = {
        "Not Started": 0,
        "In Progress": 0,
        "Completed": 0
    }

    for course in courses:
        status = course.get("status")

        if status in status_counts:
            status_counts[status] += 1

    return jsonify({
        "success": True,
        "total_courses": len(courses),
        "status_counts": status_counts
    }), 200


@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """
    Get a specific course by ID.
    """
    courses = load_courses()

    if courses is None:
        return jsonify({
            "success": False,
            "error": "Unable to read courses.json"
        }), 500

    course = find_course(courses, course_id)

    if course is None:
        return jsonify({
            "success": False,
            "error": "Course not found"
        }), 404

    return jsonify({
        "success": True,
        "course": course
    }), 200


@app.route("/api/courses/<int:course_id>", methods=["PUT"])
def update_course(course_id):
    """
    Update an existing course by ID.
    """
    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "error": "Request body is required"
        }), 400

    courses = load_courses()

    if courses is None:
        return jsonify({
            "success": False,
            "error": "Unable to read courses.json"
        }), 500

    course = find_course(courses, course_id)

    if course is None:
        return jsonify({
            "success": False,
            "error": "Course not found"
        }), 404

    if "status" in data:
        status_error = validate_status(data["status"])
        if status_error:
            return jsonify({
                "success": False,
                "error": status_error
            }), 400

    if "target_date" in data:
        date_error = validate_date_format(data["target_date"])
        if date_error:
            return jsonify({
                "success": False,
                "error": date_error
            }), 400

    if "name" in data:
        if str(data["name"]).strip() == "":
            return jsonify({
                "success": False,
                "error": "Course name cannot be empty"
            }), 400
        course["name"] = data["name"].strip()

    if "description" in data:
        if str(data["description"]).strip() == "":
            return jsonify({
                "success": False,
                "error": "Description cannot be empty"
            }), 400
        course["description"] = data["description"].strip()

    if "target_date" in data:
        course["target_date"] = data["target_date"]

    if "status" in data:
        course["status"] = data["status"]

    if not save_courses(courses):
        return jsonify({
            "success": False,
            "error": "Unable to write to courses.json"
        }), 500

    return jsonify({
        "success": True,
        "message": "Course updated successfully",
        "course": course
    }), 200


@app.route("/api/courses/<int:course_id>", methods=["DELETE"])
def delete_course(course_id):
    """
    Delete a course by ID.
    """
    courses = load_courses()

    if courses is None:
        return jsonify({
            "success": False,
            "error": "Unable to read courses.json"
        }), 500

    course = find_course(courses, course_id)

    if course is None:
        return jsonify({
            "success": False,
            "error": "Course not found"
        }), 404

    courses.remove(course)

    if not save_courses(courses):
        return jsonify({
            "success": False,
            "error": "Unable to write to courses.json"
        }), 500

    return jsonify({
        "success": True,
        "message": "Course deleted successfully",
        "deleted_course": course
    }), 200


if __name__ == "__main__":
    create_file_if_not_exists()

    print("CodeCraftHub API is starting...")
    print(f"Data file: {os.path.abspath(DATA_FILE)}")
    print("API URL: http://localhost:5000")
    print("Dashboard: http://localhost:5000/dashboard")
    print("Stats endpoint: http://localhost:5000/api/courses/stats")

    app.run(debug=True, host="0.0.0.0", port=5000)