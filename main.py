import mouse
import keyboard
import time

a = 40
delation = 0.005
while True:
    if keyboard.is_pressed('F10'):
        
        mouse.press()
        time.sleep(delation)
        mouse.drag(0, 0, 0, a, absolute=False, duration=0.035)
        time.sleep(delation)
        
        mouse.release()
        time.sleep(delation)
        mouse.press()
        time.sleep(delation)
        
        mouse.drag(0, 0, 0, -a, absolute=False, duration=0.035)
        time.sleep(delation)
        mouse.release()

        time.sleep(delation)
        # mouse.release()
    time.sleep(0.001)