from flask import Flask, jsonify

app = Flask(__name__)

# Dữ liệu mẫu ban đầu của thư viện
books_data = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Data Science with Python",
        "author": "Le Thi C",
        "category": "data science",
        "year": 2023,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "category": "software engineering",
        "year": 2008,
        "is_available": False
    },
    {
        "id": 5,
        "title": "The Pragmatic Programmer",
        "author": "Andrew Hunt & David Thomas",
        "category": "software engineering",
        "year": 1999,
        "is_available": True
    }
]

@app.route("/books/available", methods=["GET"])
def get_available_books():
    """
    API endpoint trả về danh sách các cuốn sách còn có thể mượn.
    Sử dụng list comprehension để lọc sách có 'is_available' là True.
    """
    available_books = [book for book in books_data if book["is_available"] is True]
    return jsonify(available_books)

@app.route("/books/borrowed", methods=["GET"])
def get_borrowed_books():
    """
    API endpoint trả về danh sách các cuốn sách đang được mượn.
    Sử dụng list comprehension để lọc sách có 'is_available' là False.
    """
    borrowed_books = [book for book in books_data if book["is_available"] is False]
    return jsonify(borrowed_books)

if __name__ == "__main__":
    # Chạy ứng dụng Flask ở chế độ debug
    # Host 0.0.0.0 để có thể truy cập từ bên ngoài (nếu cần)
    app.run(debug=True, host='127.0.0.1', port=5000)
