# Dự án: Cửa hàng sách (Django)

Mô tả ngắn: đây là một ứng dụng Django đơn giản quản lý sách, giỏ hàng và người dùng.

Thư mục chính:

- `accounts/` - quản lý đăng nhập/đăng ký
- `books/` - model và view cho sách
- `cart/` - model và view cho giỏ hàng
- `templates/` - template HTML
- `version_1/` - cấu hình Django project

Yêu cầu môi trường:

- Python 3.8+ và Django (phiên bản tương thích với dự án)

Cài đặt và chạy (cơ bản):

1. Tạo virtualenv và cài dependencies (ví dụ dùng pip):

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt  # nếu có
```

2. Chạy migrations và tạo superuser:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

3. Mở trình duyệt tới `http://127.0.0.1:8000/`.

Tệp/điểm quan trọng (vị trí trong repo):

- `books/views.py` - danh sách sách, chi tiết, thêm sách, chức năng thêm vào giỏ hàng
- `cart/models.py` - định nghĩa `Cart` và `CartItem`
- `books/models.py` - định nghĩa `Book`

Ba ví dụ cụ thể về sự phụ thuộc (coupling) và logic nghiệp vụ nằm chặt vào model:

1. Kiểm tra tồn kho trong view:

- Vị trí: `books/views.py`, hàm `add_to_cart`.
- Mô tả: view trực tiếp truy cập `book.stock` để kiểm tra xem còn hàng hay không và so sánh với `CartItem.quantity` khi tăng số lượng.
- Hệ quả: Nếu đổi tên hoặc xoá trường `stock` trong `Book` (trong `books/models.py`), phải cập nhật `add_to_cart`, template và mọi logic liên quan; logic kiểm tra tồn kho đang nằm trong view chứ không phải trong model hoặc service tách biệt.

2. API của `Cart`/`CartItem` bị ràng buộc với view:

- Vị trí: `books/views.py`, `add_to_cart` dùng `Cart.objects.get_or_create(customer=request.user)` và `CartItem.objects.get_or_create(cart=cart, book=book, defaults={'quantity': 1})`.
- Mô tả: Nếu thay đổi tên FK `customer` trong `Cart`, hoặc đổi tên trường `quantity`/`book` trong `CartItem` (trong `cart/models.py`), view sẽ hỏng. Ngoài ra, giới hạn số lượng (so sánh với `book.stock`) thực hiện trong view khiến logic doanh nghiệp bị phân tán.

3. `BookForm` và trường `title` được view sử dụng trực tiếp:

- Vị trí: `books/views.py`, hàm `add_book` dùng `BookForm` và đọc `form.cleaned_data['title']` để hiển thị thông báo.
- Mô tả: Nếu đổi tên trường `title` trong `Book` hoặc `BookForm`, view cần cập nhật. Tương tự, `book_list` in ra `books.values('id','title','author','price','stock')` — nếu đổi cấu trúc model, các view và template phải thay đổi.

Gợi ý cải thiện:

- Tách logic nghiệp vụ (kiểm tra tồn kho, tăng giảm số lượng) ra service hoặc method trên model (ví dụ `Book.reserve(quantity)` hoặc `Cart.add_book(book)`), để giảm ảnh hưởng khi model thay đổi.
- Dùng tên trường rõ ràng và document API model để giảm lỗi khi refactor.

---
