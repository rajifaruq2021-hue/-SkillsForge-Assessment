from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

# --- IN-MEMORY DATA ---
books = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "isbn": "12345", "available": True},
    {"id": 2, "title": "Python 101", "author": "Guido van Rossum", "isbn": "67890", "available": True}
]
borrowers = []

@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Welcome to the SkillsForge Library API 📚"})

# --- 1. GET ALL BOOKS ---
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# --- 2. ADD A BOOK ---
@app.route('/books', methods=['POST'])
def add_book():
    data = request.json
    new_book = {
        "id": len(books) + 1,
        "title": data.get("title"),
        "author": data.get("author"),
        "isbn": data.get("isbn"),
        "available": True
    }
    books.append(new_book)
    return jsonify(new_book), 201

# --- 3. BORROW BOOK ---
@app.route('/borrow', methods=['POST'])
def borrow_book():
    data = request.json
    book_id = data.get("book_id")
    
    # Simple logic to find and borrow
    for book in books:
        if book['id'] == book_id:
            if book['available']:
                book['available'] = False
                return jsonify({"message": f"You borrowed '{book['title']}'"}), 200
            else:
                return jsonify({"error": "Book unavailable"}), 400
    
    return jsonify({"error": "Book not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)