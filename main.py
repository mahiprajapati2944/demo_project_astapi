# import uvicorn
# from app.main_app import app
# from fastapi import FastAPI
# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
#
# app = FastAPI()

#---------------------------

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI is working"}