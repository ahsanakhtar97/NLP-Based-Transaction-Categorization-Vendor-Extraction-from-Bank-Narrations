from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from app.predict_pipeline import predict_transaction

app = FastAPI(title="NLP Transaction Categorization API")

# CORS FIX
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class NarrationInput(BaseModel):
    text: str

@app.post("/predict")
def predict(data: NarrationInput):
    return predict_transaction(data.text)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.serve_api:app", host="127.0.0.1", port=8000, reload=True)
