from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
import json
import os

app = FastAPI()
DATA_FILE="users.json"

if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump([],f)

class User(BaseModel):
    id: int
    name: str
    father_name: str
    age: int
    email: EmailStr

def read_users():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)
    
def write_users(users):
    with open(DATA_FILE, 'w') as f:
        json.dump(users, f, indent=4)

@app.post("/users/")
def create_user(user: User):
    users = read_users()
    new_id = len(users) + 1
    user_data = {"id":new_id, **user.dict()}
    users.append(user_data)
    write_users(users)
    return {"message": "The user has been created successfully", "user": user_data}

@app.get("/users/")
def get_all_users():
    return read_users()

@app.get("/users/{user_id}")
def get_user_by_id(user_id: int):
    users = read_users()
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found with this id")


@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    users = read_users()
    for i, user in enumerate(users):
        if user['id'] == user_id:
            users[i].update(updated_user.dict())
            write_users(users)
            return {"message": "The user has been updated successfully", "user": users[i]}
    raise HTTPException(status_code=404, detail = "user not found with this id")

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    users = read_users()
    for i,user in enumerate(users):
        if user['id'] == user_id:
            deleted = users.pop(i)
            write_users(users)
            return {"message": "The user has been deleted successfully", "user": deleted}
    raise HTTPException(status_code=404, detail = "user not found with this id")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host = "127.0.0.1", port = 8000)
    
