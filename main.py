import asyncio
from typing import Optional, List

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Module 6: Async + Pydantic")



# Task 1


class Address(BaseModel):
    city: str
    street: str


class UserCreate(BaseModel):
    name: str
    address: Address


@app.post("/users")
async def create_user(user: UserCreate):
    return user


# Task 2


class Item(BaseModel):
    name: str
    price: float


@app.get("/items/{item_id}")
async def get_item(item_id: int):
    await asyncio.sleep(2)
    return Item(
        name=f"Item {item_id}",
        price=99.99
    )


# Task 3


class Product(BaseModel):
    title: str
    price: float


class Order(BaseModel):
    order_id: int
    products: List[Product]
    total: float


async def fetch_product(product_id: int) -> Product:
    await asyncio.sleep(1)
    return Product(
        title=f"Product {product_id}",
        price=product_id * 10
    )


@app.get("/order/{order_id}")
async def get_order(order_id: int):
    product_ids = [1, 2, 3]

    products = await asyncio.gather(
        *[fetch_product(pid) for pid in product_ids]
    )

    total = sum(p.price for p in products)

    return Order(
        order_id=order_id,
        products=products,
        total=total
    )


# Task 4

class Profile(BaseModel):
    bio: str
    age: int


class User(BaseModel):
    username: str
    profile: Optional[Profile] = None


@app.post("/profile-check")
async def profile_check(user: User):
    if user.profile:
        await asyncio.sleep(1)
        return {
            "message": "Profile provided",
            "profile": user.profile
        }

    return {
        "message": "Profile not provided"
    }
