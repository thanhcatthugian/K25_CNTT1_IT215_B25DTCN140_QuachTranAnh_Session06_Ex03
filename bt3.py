from fastapi import FastAPI,HTTPException,status

from pydantic import BaseModel,Field

app = FastAPI()

class Order(BaseModel):
    id :int= Field(...,examples=["101"])
    quantity:int =Field(...,examples=["5"])



products_db = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]
orders_db = []

@app.get("/orders")
def show_all():
    return orders_db

@app.post("/orders")


def add_order(add_bill:Order):
    for i in products_db:
        if i["id"]==add_bill.id:
            if add_bill.quantity > i["stock"]:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Sản phẩm không đủ số lượng trong kho"
                )
            elif add_bill.quantity<=0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Số lượng mua phải lớn hơn 0"
                )
            elif i["stock"]>=add_bill.quantity:
                i["stock"]-=add_bill.quantity
                order_dict = add_bill.model_dump()
                orders_db.append(order_dict)
                raise HTTPException(
                    status_code=status.HTTP_201_CREATED,
                    detail="Da tao thanh cong don hang moi"
                )
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Khong tim thay san pham co ma tuong ung"
    )




'''
Phân tích bài toán (I/O): Xác định rõ cấu trúc dữ liệu đầu vào (Input Schema) và kết quả mong đợi khi thành công/thất bại.
    dữ liệu dầu vào: id sản phẩm, số lượng hàng muốn mua
    kết quả mong đợi: 
        +khi không tìm thấy sản phẩm trả về mã http 404 
        +Khi số lượng mua nhỏ hơn hoặc bằng 0 hoặc số lượng lớn hơn số lượng tồn kho hiện có trả về mã http 400
        +Khi đáp ứng đủ yêu cầu trả về mã http 201 


Thiết kế các bước xử lý: Gạch đầu dòng tuần tự hoặc vẽ lưu đồ các bước check logic (Bao gồm bước tìm sản phẩm -> check số lượng -> trừ kho -> append list đơn hàng).
    - nhập id :
        Không thấy: trả về mã http 404
        Thấy: kiểm tra số lượng nhập vào có lớn 0 không
            Có: kiểm tra số lượng mua có nhỏ hơn hoặc bằng tồn kho hay không
                có: trừ stock và append vào list chứa đơn hàng
                không: trả về mã 400
            Không: trả về mã 400
            
'''