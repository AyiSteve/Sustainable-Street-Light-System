import constant
from gpiozero import LED
from time import sleep
# This street class control a specific street
class street:

    # Initial LED brightness
    def __init__(self):
        constant.LEDRED1.value = 1/100
        constant.LEDRED2.value = 1/100
        constant.LEDBLUE3.value = 1/100
        constant.LEDBLUE4.value = 1/100
        # Set up some variable to be 0 which stand for the light isn't bright
        self.led1 = 0
        self.led2 = 0
        self.led3 = 0
        self.led4 = 0
    # Car Traveling away from
    def triggerLED (self, distance):
        #Update Status
        if distance > 0 and distance < 8:
            # Current Status
            if not self.led1:
                self.fadeUp(constant.LEDRED1)
                self.led1 = 1
            # Off other led
            self.OffCorrespondingLED(self.led2,self.led3,self.led4,constant.LEDRED2,constant.LEDBLUE3,constant.LEDBLUE4)
            self.led2 = 0
            self.led3 = 0
            self.led4 = 0

        if distance > 8 and distance < 18:
            # Current Status
            if not self.led2:
                self.fadeUp(constant.LEDRED2)
                self.led2 = 1
            # OFF Other LED
            self.OffCorrespondingLED(self.led1,self.led3,self.led4,constant.LEDRED1,constant.LEDBLUE3,constant.LEDBLUE4)
            self.led1 = 0
            self.led3 = 0
            self.led4 = 0
        if distance > 18 and distance < 28:
            # Current Status
            if not self.led3:
                self.fadeUp(constant.LEDBLUE3)
                self.led3 = 1
            # OFF Other LED
            self.OffCorrespondingLED(self.led1,self.led2,self.led4,constant.LEDRED1,constant.LEDRED2,constant.LEDBLUE4)
            self.led1 = 0
            self.led2 = 0
            self.led4 = 0
        if distance > 28 and distance < 38:
            # Current Status
            if not self.led4:
                self.fadeUp(constant.LEDBLUE4)
                self.led4 = 1
            # OFF Other LED
            self.OffCorrespondingLED(self.led1,self.led2,self.led3,constant.LEDRED1,constant.LEDRED2,constant.LEDBLUE3)
            self.led1 = 0
            self.led2 = 0
            self.led3 = 0

        if distance > 38:
            # Previous Status
            if(self.led4):
                self.fadeDown(constant.LEDBLUE4)
                self.led4 = 0
            # OFF Other LED
            self.OffCorrespondingLED(self.led1,self.led2,self.led3,constant.LEDRED1,constant.LEDRED2,constant.LEDBLUE3)
            self.led1 = 0
            self.led2 = 0
            self.led3 = 0
    # Fade down given LED address
    def OffCorrespondingLED(self,l1,l2,l3, LED1,LED2,LED3):
        if not l1:
            self.fadeDown(LED1)
        if not l2:
            self.fadeDown(LED2)
        if not l3:
            self.fadeDown(LED3)
    # Change the brightness of LED +16% per loop
    def fadeUp (self,LED):
        for i in range(int(LED.value*100),101,16):
            LED.value = i/100
    # Change the brightness of LED -32% per loop
    def fadeDown (self, LED):
        for i in range(int(LED.value*100), 0, -32):
            LED.value = i/100
