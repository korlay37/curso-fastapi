# CORS Cross origin resource sharing

# Headers CORS Comunes:
# ------------------
# Access-Control-Allow-Origin: Specifies allowed origins
# Access-Control-Allow-Methods: Specifies allowed HTTP methods
# Access-Control-Allow-Headers: Specifies allowed headers
# Access-Control-Allow-Credentials: Indicates if credentials are allowed
# Access-Control-Expose-Headers: Specifies headers exposed to browser
# Access-Control-Max-Age: Specifies how long preflight results can be cached 
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:8081",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Hello world"}