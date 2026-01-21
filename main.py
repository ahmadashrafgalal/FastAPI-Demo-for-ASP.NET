from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserCreate(BaseModel):
    name: str
    age: int

users = {
    1: {"name": "Ahmad Ashraf", "age": 21},
}

@app.get("/user/{user_id}")
async def get_user(user_id: int):
    return users.get(user_id, {"error": "User not found"})

@app.get("/users")
async def get_all_users():
    return users

@app.post("/add_user")
async def add_user(user: UserCreate):
    user_id = max(users.keys()) + 1 if users else 1
    users[user_id] = {
        "name": user.name,
        "age": user.age
    }
    return {
        "message": "User added successfully",
        "user_id": user_id,
        "user": users[user_id]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=5000)
