from fastapi import FastAPI


app=FastAPI()
# create activator function
@app.get("hello")
async def hello():
    return "hello deepseed"
