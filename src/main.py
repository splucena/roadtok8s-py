from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_index():
    return {"Hello": "World"}


@app.get("/user")
def get_user():
    return {"user1": {"username": "Em", "ID": 1}}


@app.get("/api/v1/hello-world")
def read_hello_world():
    return {"what": "road", "where": "kubernetes", "version": "v1"}

