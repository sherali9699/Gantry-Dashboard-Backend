import serial
import time


class SerialService:

    def __init__(self, port="/dev/ttyACM0", baudrate=115200):

        self.port = port
        self.baudrate = baudrate
        self.connection = None


    def connect(self):

        try:
            self.connection = serial.Serial(
                port=self.port,
                baudrate=self.baudrate,
                timeout=1
            )

            time.sleep(2)  # allow Arduino reset
            print("[Serial] Connected to Arduino")

        except Exception as e:
            print("[Serial] Connection failed:", e)


    def send_command(self, command):

        if not self.connection:
            raise Exception("Serial connection not established")

        full_command = command + "\n"

        print("[Serial] ->", full_command.strip())

        self.connection.write(full_command.encode())


    def read_response(self):

        if not self.connection:
            return None

        response = self.connection.readline().decode().strip()

        if response:
            print("[Serial] <-", response)

        return response


    def get_status(self):

        self.send_command("STATUS")

        response = self.read_response()

        return response