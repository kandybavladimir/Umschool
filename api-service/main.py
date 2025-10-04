import uvicorn
from fastapi import FastAPI
from api.api import router


app = FastAPI(
    title="asdasdasd",
    description=f"asdas1",
    version="1",
)
app.include_router(router)

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8020, log_config=None)
