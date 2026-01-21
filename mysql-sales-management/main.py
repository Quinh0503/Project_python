from tqdm import tqdm
# from dao.product import ProductDAO
from dao.order import OrderDao
import time




dao= OrderDao()
print("Get order by id:")
order=dao.findById(2)
print("Order: ",order)

order = {
    "total": 650000000,
    "created_at": "2025-01-07 00:00:00",
    "updated_at": "2025-01-07 00:00:00",
}
new_order = dao.create(order)
print("Created order:", new_order)

dao = OrderDao()
dao.create(order)

updated_order = {
    "total": 7500000,
    "updated_at": "2025-01-07 12:00:00",
    
}
result = dao.update(1, updated_order)
print("Updated order:", result)

#delete
is_deleted = dao.delete(1)
print("Deleted:", is_deleted)





###### Initialize the DAO with the connection manager
# dao = ProductDAO()
# print("Get product by id:")
# product = dao.findById(2)
# print("Product: ", product)
# #create
# product = {
#     "name": "thiết bị nối nguồn",
#     "description": "Description of new product",
#     "created_at": "2025-01-07 00:00:00",
#     "updated_at": "2025-01-07 00:00:00",
#     "cover": "new_product.jpg",
#     "quantity": 50,
#     "price": 25.99
# }
# new_product = dao.create(product)
# print("Created product:", new_product)

# dao = ProductDAO()
# dao.create(product)

# #update
# updated_product = {
#     "name": "Updated ProDuct",
#     "description": "Updated description",
#     "updated_at": "2025-01-07 12:00:00",
#     "cover": "updated_product.jpg",
#     "quantity": 75,
#     "price": 30.99
# }
# result = dao.update(1, updated_product)
# print("Updated product:", result)

# #delete
# is_deleted = dao.delete(1)
# print("Deleted:", is_deleted)

# options = {
#     "page": 1,
#     "limit": 10
# }
# products = dao.listProducts(filter=None, options=options)
# dao = ProductDAO()
# options = {"page": 1, "limit": 5, "sort_by": "created_at", "order": "desc"}
# products = dao.listProducts(search="iPhone", options=options)
# print(products)

# dao = ProductDAO()
# options = {"page": 1, "limit": 10, "sort_by": "created_at", "order": "desc"}
# # start_time=time.time()
# products = dao.listProducts(search="iPhone", options=options)
# # end_time=time.time()
# print(products)
# # print(f"Thời gian chạy: {end_time - start_time:.6f} giây")


# # for i in range(10**6):
# #     pass  # Chạy vòng lặp 1 triệu lần

# if __name__ == "__main__":
#     dao = ProductDAO()
#     products = dao.measure_query_time()
#     print(products)



# def generate_products(num_products=20):
#     """Tạo dữ liệu mẫu cho bảng product"""
#     dao = ProductDAO()

#     # Dùng tqdm để hiển thị tiến trình
#     for i in tqdm(range(num_products), desc="Creating products", unit="product"):
#         product = {
#             "name": f"Product {i}",
#             "description": f"Description for product {i}",
#             "created_at": "2024-02-12 00:00:00",
#             "updated_at": "2024-02-12 00:00:00",
#             "cover": f"https://example.com/product_{i}.jpg",
#             "quantity": 100,
#             "price": 9.99
#         }
#         dao.create(product)

#     print(f" Đã tạo {num_products} sản phẩm thành công!")

# # Chạy script trong hàm main
# if __name__ == "__main__":
#     generate_products(20)  


