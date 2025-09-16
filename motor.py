from codey import motor_wheel
import time

def move(left_speed=0, right_speed=0, duration=0):
    motor_wheel(left_speed, right_speed)
    if duration > 0:
        time.sleep(duration)
        motor_wheel(0, 0)
