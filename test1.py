from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
@app.get("/genai/nrt")
def add(a:int, b:int):
    return a+b

class subtractmodel(BaseModel):
    a:int
    b:int


def subtract(a:int, b:int):
    return a-b

@app.post("/genai/subtraction")
def sub_number(model: subtractmodel):
    return subtract(model.a, model.b)

print(add(1,2))

user_db = {
    1: {'Name':'Raghu', 'Age': 40, 'Location': 'NRT'},
    2: {'Name':'Raj', 'Age': 20, 'Location': 'VIJ'},
    3: {'Name':'Ram', 'Age': 30, 'Location': 'GNT'}
}

class User(BaseModel):
    Name:str
    Age:int
    Location:str

@app.put("/putmethod/userupdate/{user_id}")
def user_update(user_id:int, user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_db)
        return {"message": U"serdata update successfully", "user":user_db[user_id]}
    else:
        return {"message": "user not foundd"}    
        
@app.delete("/userdelete/nrt/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        print(user_db)
        return {"message": "user deleted successfully"}
    else:
        return {"message": "user not found"}
    