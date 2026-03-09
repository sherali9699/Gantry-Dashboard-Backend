from fastapi import APIRouter, HTTPException, Request
from config.settings import serial_service, X_MIN, X_MAX, Y_MIN, Y_MAX, Z_MIN, Z_MAX
from models.robot_models import MoveCommand, JogCommand


router = APIRouter(
    prefix="/robot",
    tags=["Robot"]
)

@router.get("/status")
def get_status(request: Request):

    response = serial_service.get_status()
    # print("Request headers:", request.headers)

    if not response:
        return {"status": "no response"}

    return {"raw": response}


@router.post("/move")
def move_robot(cmd: MoveCommand):

    # Validate limits
    if not (X_MIN <= cmd.x <= X_MAX):
        raise HTTPException(status_code=400, detail="X out of range")

    if not (Y_MIN <= cmd.y <= Y_MAX):
        raise HTTPException(status_code=400, detail="Y out of range")

    if not (Z_MIN <= cmd.z <= Z_MAX):
        raise HTTPException(status_code=400, detail="Z out of range")

    command = f"MOVE {cmd.x} {cmd.y} {cmd.z}"

    serial_service.send_command(command)

    return {
        "status": "command_sent",
        "command": command
    }


@router.post("/jog")
def jog_robot(cmd: JogCommand):

    axis = cmd.axis.upper()
    direction = cmd.direction

    if axis not in ["X", "Y", "Z"]:
        raise HTTPException(status_code=400, detail="Invalid axis")

    if direction not in ["+", "-"]:
        raise HTTPException(status_code=400, detail="Invalid direction")

    command = f"JOG {axis} {direction}"

    serial_service.send_command(command)

    return {
        "status": "command_sent",
        "command": command
    }


@router.post("/home")
def home_robot():

    serial_service.send_command("HOME")

    return {"status": "homing_started"}


@router.post("/stop")
def stop_robot():

    serial_service.send_command("STOP")

    return {"status": "stop_command_sent"}


# @router.get("/status")
# def get_status():

#     return {
#         "x": 120,
#         "y": 300,
#         "z": 40,
#         "arduino": "connected",
#         "motors": "ready"
#     }


