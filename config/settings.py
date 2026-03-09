from services.serial_services import SerialService

serial_service = SerialService(
    port="/dev/ttyACM0",
    baudrate=115200
)

# Gantry motion limits (mm)
X_MIN = 0
X_MAX = 800

Y_MIN = 0
Y_MAX = 600

Z_MIN = 0
Z_MAX = 200