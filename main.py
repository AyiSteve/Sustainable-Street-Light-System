# from gpiozero import LED
from gpiozero import DistanceSensor, Button
from time import sleep
import light
import constant
import camera
import identifyCar


# 400cm max dist, echo pin = GPIO24, trigger pin = GPIO23
sensor = DistanceSensor(echo=24, trigger=23, max_distance=4, queue_len=3)

# Button on GPIO17 -> GND
button = Button(17, pull_up=True, bounce_time=0.1)

measuring = False

# Convert distance to cm
def get_distance_cm():
    return sensor.distance * 100

# Comment when we begin to take measurement or not
def toggle_measurement():
    global measuring
    measuring = not measuring
    if measuring:
        print("Measurement STARTED")
    else:
        print("Measurement STOPPED")

# toggle on button release
button.when_released = toggle_measurement

def main():
    # Create a street variable
    street1 = light.street()
    carDetected = 0

    try:
        # While we start the system
        while True:
            # If the ultrasonic is running
            if measuring:
                # get current distance from ultrasonic to object
                dist = get_distance_cm()
                # If car/human were detected
                if (carDetected):
                    # We then run trigger LED with the corresponding states
                    street1.triggerLED(dist)
                    print("Hi")
                else:
                    # Otherwise, we want to dim all LED
                    street1.triggerLED(100)
                print(f"Distance: {dist:.1f} cm")
                # Take photo and store it in local folder
                camera.takePhoto(constant.MONTLAKE)
                # Contact server and learn if the image have any car or human
                carDetected = identifyCar.check_car_server(constant.MONTLAKE)
            else:
                sleep(0.1)        
    except KeyboardInterrupt:
        pass
    finally:
        sensor.close()     

if __name__ == "__main__":
    main()
