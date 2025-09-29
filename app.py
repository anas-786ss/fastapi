from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from typing import List

app = FastAPI()

# Load student data from CSV once on startup
df = pd.read_csv("q-fastapi.csv")

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)

@app.get("/api")
async def get_students(class_filter: List[str] = Query(default=None)):
    # Filter by classes if query parameter is provided
    if class_filter:
        filtered_df = df[df['class'].isin(class_filter)]
    else:
        filtered_df = df
    # Convert filtered DataFrame to list of dicts
    students_list = filtered_df.to_dict(orient="records")
    return {"students": students_list}


# Run using: uvicorn app:app --host 0.0.0.0 --port 8000
