import pandas as pd
import numpy as np

data = {
    "order_id": [
        "O1001","O1002","O1003","O1004","O1005",
        "O1006","O1007","O1008","O1009","O1010",
        "O1011","O1012","O1013","O1014","O1015",
        "O1016","O1007","O1018","O1019","O1020",
    ],
    "customer_id": [
        "C001","C002","C003","C004","C005",
        "C006","C007","C008","C009","C010",
        "C001","C012","C013","C014","C015",
        "C999","C007","C002","C016","C005",
    ],
    "product": [
        "Laptop","Smartphone","Tablet","Earbuds","Keyboard",
        "Mouse","Monitor","Webcam","Charger","Cable",
        "Laptop","Tablet","Smartphone","Keyboard","Mouse",
        "Monitor","Monitor",None,"Earbuds","Charger",
    ],
    "amount": [
        1200, 850, 650, 150, 80,
        35, 450, 90, 25, 12,
        1200, 680, 920, 75, 42,
        380, 450, 60, None, 28,
    ],
    "order_date": [
        "2023-09-01","2023-09-03","2023-09-05","2023-09-07","2023-09-10",
        "2023-09-12","2023-09-15","2023-09-18","2023-09-20","2023-09-22",
        "2023-10-01","2023-10-05","2023-10-08","2023-10-12","2023-10-15",
        "2023-10-18","2023-09-15","2023-10-22","2023-10-25","2023-10-28",
    ],
    "status": [
        "delivered","delivered","shipped","delivered","cancelled",
        "delivered","delivered","shipped",None,"delivered",
        "delivered","delivered","shipped","delivered","cancelled",
        "delivered","delivered","delivered","shipped","delivered",
    ],
}

df = pd.DataFrame(data)
df.to_parquet("orders.parquet", index=False, engine="pyarrow")
print("orders.parquet generated")
print(df)
