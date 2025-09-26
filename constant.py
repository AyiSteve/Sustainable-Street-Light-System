import gpiozero
from time import sleep

# Constant Variable
LEDRED1 = gpiozero.PWMLED(21,frequency=1000)
LEDRED2 = gpiozero.PWMLED(20, frequency=1000)
LEDBLUE3 = gpiozero.PWMLED(19, frequency=1000)
LEDBLUE4 = gpiozero.PWMLED(18, frequency=1000)
MODELID = "cardetectionupgrade-bwmdp/2"
CONF_TH = 0.7
MONTLAKE ="MontlakeBlvdNE.jpg"
APIKEY = 'i2coMw7G8QuZBO4tWcmv'