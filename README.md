# SkillsForge Backend Selection Task 

This repository contains my submission for the SkillsForge Second Stage (Backend Development Track).

## Project Structure
- **`section_one.py`**: Contains the solutions for the algorithmic problems (Pair Finder & Bracket Validator).
- **`app.py`**: A Library Management API built with Python (Flask).

---

## How to Run
**Prerequisites:** Python 3.x installed.

1. **Install Flask** (Required for the API):
   ```Bash/Terminal
   pip install flask

Run the Algorithms (Section One):
python section_one.py

Run the API (Section Two):
python app.py

The server will start locally at http://127.0.0.1:5000.




PROGRAM LOGIC

Section 1: Algorithms

1. Pair Finder Function:

Approach: I utilized the Two-Pointer Technique.

Logic: First, the array is sorted. A pointer starts at the beginning (left) and end (right). We sum the values:

If sum == target: We record the pair and move both pointers inward.

If sum < target: The sum is too small, so we move the left pointer up.

If sum > target: The sum is too big, so we move the right pointer down.

Efficiency: Sorting takes O(N log N), which is much faster than a nested loop O(N^2).

2. Bracket Validator:

Approach: I used a Stack Data Structure (LIFO).

Logic:

When an opening bracket is found, it is pushed onto the stack.

When a closing bracket is found, we check if it matches the item at the top of the stack.

If the stack is empty at the very end, the string is valid.

Section 2: Library API

Architecture: A RESTful API built using Flask.

Database: Per the instructions, I used In-memory data structures (Python Lists and Dictionaries) to store Books and Borrowers temporarily during runtime.

Key Features:

GET /books: Retrieves the list of books.

POST /books: Creates a new book entry.

POST /borrow: Handles the logic to check if a book is available, marks it as unavailable, and records the borrower.





API DOCUMENTATION

You can view the full Postman Documentation for the API endpoints here:


https://documenter.getpostman.com/view/50600029/2sB3dPSVXs
