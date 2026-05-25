pets = [
    {"pet_id": 1, "type": "dog", "age": 2, "adopted": False},
    {"pet_id": 2, "type": "cat", "age": 1, "adopted": True},
    {"pet_id": 3, "type": "dog", "age": 5, "adopted": False},
    {"pet_id": 4, "type": "rabbit", "age": 3, "adopted": True},
    {"pet_id": 5, "type": "cat", "age": 7, "adopted": False},
    {"pet_id": 6, "type": "dog", "age": 1, "adopted": True},
    {"pet_id": 7, "type": "parrot", "age": 4, "adopted": False},
    {"pet_id": 8, "type": "cat", "age": 10, "adopted": False},
]
class ShelterDB:
    def __init__(self, pets):
        self.pets = pets
    def add_pet(self, pet_id, pet_type, age, adopted=False):
        new_pet = {
            "pet_id": pet_id,
            "type": pet_type,
            "age": age,
            "adopted": adopted
        }
        self.pets.append(new_pet)
    def get_all_pets(self):
        return self.pets
    def get_unadopted_pets(self):
        result = []
        for pet in self.pets:
            if pet["adopted"] == False:
                result.append(pet)
        return result
    def mark_as_adopted(self, pet_id):
        for pet in self.pets:
            if pet["pet_id"] == pet_id:
                pet["adopted"] = True
                return pet
        return None
db = ShelterDB(pets)
db.add_pet(9, "hamster", 1, False)
print(db.get_all_pets())
print()
print(db.get_unadopted_pets())
print()
print(db.mark_as_adopted(1))
print()
print(db.get_all_pets())
import json
def unadopted_generator(pets):
    for pet in pets:
        if pet["adopted"] == False:
            yield pet
print("Unadopted pets from generator:")
for pet in unadopted_generator(pets):
    print(pet)
with open("pets.json", "w", encoding="utf-8") as file:
    json.dump(pets, file, indent=4, ensure_ascii=False)
import pandas as pd
df = pd.DataFrame(pets)
print()
print("DataFrame:")
print(df)
print()
print("Group by type:")
print(df.groupby("type").size())
def age_group(age):
    if age <= 2:
        return "young"
    elif age <= 6:
        return "adult"
    else:
        return "old"
df["age_group"] = df["age"].apply(age_group)
print()
print("With age groups:")
print(df)
print()
print("Group by age group:")
print(df.groupby("age_group").size())
df.to_csv("pets.csv", index=False)
import matplotlib.pyplot as plt
adopted_count = df.groupby("type")["adopted"].sum()
print()
print("Adopted pets by type:")
print(adopted_count)
adopted_count.plot(kind="bar")
plt.title("Adopted pets by type")
plt.xlabel("Pet type")
plt.ylabel("Adopted count")
plt.savefig("adopted_by_type.png")
plt.show()