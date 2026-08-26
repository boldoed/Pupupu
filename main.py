from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, Даня"}

@app.get("/exhibits")
def get_exhibits():
    return [
        {"id": 1, "title": "Мона Лиза", "artist": "Да Винчи"},
        {"id": 2, "title": "Звездная ночь", "artist": "Ван Гог"}
    ]