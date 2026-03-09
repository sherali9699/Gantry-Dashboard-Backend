from fastapi import FastAPI
from routers import robot
from config.settings import serial_service #import the serial service instance to ensure it's initialized at startup
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
	title="Gantry Robot API",
	description="Backend API for Gantry Pick and Place System", 
	version="1.0"
)

# CORS setup for frontend integration
origins = [
    "http://localhost:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(robot.router)

@app.on_event("startup")
def startup_event():
		serial_service.connect()

@app.get("/")
def root ():
	return {"message": "Gantry Backend Running"}


