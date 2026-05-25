from fastapi import FastAPI

app = FastAPI()
pets = [
    {"pet_id": 1, "type": "dog", "age": 2, "adopted": False},
    {"pet_id": 2, "type": "cat", "age": 1, "adopted": True},
    {"pet_id": 3, "type": "dog", "age": 5, "adopted": False},
    {"pet_id": 4, "type": "rabbit", "age": 3, "adopted": True},
]
@app.get("/")
def home():
    return {"message": "Shelter Pets API"}
@app.get("/pets")
def get_pets():
    return pets
@app.get("/pets/unadopted")
def get_unadopted_pets():
    return [pet for pet in pets if pet["adopted"] == False]
@app.get("/pets/{pet_id}")
def get_pet(pet_id: int):
    for pet in pets:
        if pet["pet_id"] == pet_id:
            return pet
    return {"error": "Pet not found"}