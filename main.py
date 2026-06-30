# Phần 1: Phân tích lỗi
# Endpoint hiện tại có Path Parameter không?

# Có. Khác với bài tập trước, endpoint này đã được khai báo Path Parameter đúng cú pháp với cặp dấu ngoặc nhọn.

# Path Parameter trong bài này là gì?

# Đó là {status} nằm trong đường dẫn @app.get("/orders/status/{status}").

# Khi gọi /orders/status/pending, biến status nhận giá trị gì?

# Biến status sẽ nhận giá trị chuỗi (string) là "pending".

# Vì sao API hiện tại trả về sai dữ liệu?

# Mặc dù API đã nhận được giá trị từ Path Parameter, nhưng hàm xử lý lại không sử dụng giá trị này để lọc dữ liệu. Nó chỉ đơn thuần trả về toàn bộ mảng orders ban đầu.

# Dòng code nào đang khiến API bỏ qua giá trị status?

# Dòng lệnh return orders bên trong hàm get_orders_by_status().

from fastapi import FastAPI

app = FastAPI()

orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    # 1. Định nghĩa danh sách các trạng thái hợp lệ
    valid_statuses = ["pending", "paid", "cancelled"]
    
    # 2. Kiểm tra nếu status truyền vào không nằm trong danh sách hợp lệ
    if status not in valid_statuses:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
        
    # 3. Lọc và trả về danh sách đơn hàng khớp với status (nếu hợp lệ)
    filtered_orders = [order for order in orders if order["status"] == status]
    
    return filtered_orders