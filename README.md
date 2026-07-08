# Xử lý danh sách sách theo trạng thái

## Giới thiệu
Bài tập này yêu cầu xây dựng một API đơn giản bằng Flask để quản lý danh sách sách trong thư viện. Mục tiêu là cung cấp các endpoint cho phép hiển thị riêng biệt danh sách sách còn có thể mượn và danh sách sách đang được mượn dựa trên trạng thái `is_available` của mỗi cuốn sách.

## Chức năng đã làm
Ứng dụng Flask cung cấp hai API endpoint:
1.  **GET /books/available**: Trả về danh sách tất cả các cuốn sách có trạng thái `is_available` là `True` (sách còn trong thư viện, có thể mượn).
2.  **GET /books/borrowed**: Trả về danh sách tất cả các cuốn sách có trạng thái `is_available` là `False` (sách đang được mượn).

Các chức năng lọc danh sách được triển khai bằng cách sử dụng **list comprehension**, một phương pháp ngắn gọn và hiệu quả trong Python.

## Hướng dẫn chạy chương trình

### 1. Cài đặt Flask
Nếu bạn chưa cài đặt Flask, hãy cài đặt nó bằng pip:
```bash
pip install Flask
```

### 2. Chạy ứng dụng
Mở terminal hoặc command prompt, điều hướng đến thư mục chứa file `main.py` và chạy lệnh sau:
```bash
python main.py
```
Ứng dụng sẽ chạy trên cổng mặc định 5000 (hoặc một cổng khác nếu được cấu hình). Bạn sẽ thấy thông báo tương tự như sau:
```
 * Serving Flask app 'main'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### 3. Kiểm tra API
Bạn có thể sử dụng trình duyệt hoặc công cụ như Postman/cURL để kiểm tra các endpoint:
*   **Danh sách sách còn:** Mở trình duyệt và truy cập: `http://127.0.0.1:5000/books/available`
*   **Danh sách sách đã mượn:** Mở trình duyệt và truy cập: `http://127.0.0.1:5000/books/borrowed`
