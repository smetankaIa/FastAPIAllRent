import uvicorn
from fastapi import FastAPI
from app.users.router import router as user_router
from app.property.router import router as property_router



app = FastAPI(title='AllRent', version='beta 0.0.1')


@app.get('/')
def root():
    return {'message': 'Hello World'}

app.include_router(user_router)
app.include_router(property_router)

if __name__ == '__main__':
    uvicorn.run(app, reload=True, host='0.0.0.0', port=8000)

