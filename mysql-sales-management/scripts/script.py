import pathlib
import sys
import os
sys.path.append(str(pathlib.Path(os.path.abspath(__file__)).parent.parent))
from tqdm import tqdm
from dao.product import ProductDAO

# Khởi tạo DAO
dao = ProductDAO()

# Số lượng sản phẩm muốn tạo (Test trước với 10)
num_products = 520_000 

# Dùng tqdm để hiển thị tiến trình
for i in tqdm(range(num_products), desc="Creating products",unit="product"):
    product = {
        "name": f"Product {i}",
        "description": f"Description for product {i}",
        "cover": f"https://example.com/product_{i}.jpg",
        "quantity": 100,
        "price": 9.99
    }
    dao.create(product)

print(f" Đã tạo {num_products} sản phẩm thành công!")

