from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Person(BaseModel):
    height_cm: float
    weight_kg: float


@app.post("/bmi")
def calculate_bmi(person: Person):
    height_m = person.height_cm / 100
    bmi = person.weight_kg / (height_m ** 2)

    if bmi < 18.5:
        status = "underweight"
    elif bmi < 25:
        status = "normal"
    elif bmi < 30:
        status = "overweight"
    else:
        status = "obese"

    return {"bmi": round(bmi, 1), "status": status}