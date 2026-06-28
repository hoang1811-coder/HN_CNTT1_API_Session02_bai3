from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }

"""
1. Phân tích bài toán:
- Input là danh sách sinh viên.
- Output là danh sách các sinh viên có trạng thái "active".
- Điều kiện xác định sinh viên đang học:
    status == "active".

2. Các bước xử lý:
- Tạo API GET /students/active.
- Duyệt toàn bộ danh sách students.
- Lọc các sinh viên có status = "active".
- Nếu không có sinh viên nào thì trả về:
    {
        "message": "Không có sinh viên đang học",
        "data": []
    }
- Nếu có thì trả về danh sách sinh viên đang học.

3. Cách triển khai:
- Sử dụng FastAPI.
- Chỉ dùng HTTP Method GET.
- Endpoint là /students/active.
- Không sử dụng Path Parameter, Query Parameter hoặc Request Body.

4. Kết quả:
- API trả về:
    {
        "message": "Danh sách sinh viên đang học",
        "data": [...]
    }
- Nếu không có dữ liệu, API vẫn hoạt động bình thường và trả về mảng rỗng.
"""