import uvicorn
from fastapi import FastAPI
from app.database import engine, Base
from app.routers import product

# Tự động tạo bảng trong MySQL nếu chưa tồn tại
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Management API", version="1.0.0")

app.include_router(product.router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)