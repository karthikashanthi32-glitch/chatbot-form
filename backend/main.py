from fastapi import FastAPI
from pydantic import BaseModel
import json

# ✅ CORS import
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ CORS middleware (THIS FIXES "Failed to fetch")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

FILE = "form_data.json"

class Message(BaseModel):
    text: str

def read_json():
    with open(FILE, "r") as f:
        return json.load(f)

def write_json(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.post("/chat")
def chat(msg: Message):
    data = read_json()
    user_input = msg.text.lower()

    if "name" in user_input:
        data["name"] = msg.text.split()[-1]

    elif "email" in user_input:
        data["email"] = msg.text.split()[-1]

    elif "phone" in user_input:
        data["phone"] = msg.text.split()[-1]

    elif "address" in user_input:
        data["address"] = msg.text

    write_json(data)

    return data