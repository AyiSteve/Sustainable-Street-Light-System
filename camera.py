from picamzero import Camera
from time import sleep

cam = Camera()

# Take photo and store it in the given file path
def takePhoto(filename):
    cam.take_photo(filename)

