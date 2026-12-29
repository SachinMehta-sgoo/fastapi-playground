from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return "Sachin Mehta welcomes you to the world of FastAPI"

## Remember we cannot have multiple get paths with the same name.
@app.get("/contact")
def contact():
    return "To contact Sachin Mehta, just close your eyes and think about him."