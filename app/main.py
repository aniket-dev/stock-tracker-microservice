from fastapi import FastAPI
import random
app = FastAPI()


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/stocks")
def get_stock():
    stock_price = round(random.uniform(100, 500), 2)
    return {
        "symbol": "AAPL",
        "price": stock_price
    }
