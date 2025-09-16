import time
from motor import move
from led import set_rgb
from button import is_a_pressed, is_b_pressed
from sensor import read_light, read_temperature
from display import print_text, clear, smile, sad
from sound import play

while True:
    if is_a_pressed():
        set_rgb(255,0,0)
        move(50,50,1)
        play("beep")
        print_text("A Butonuna Basıldı!")
        smile()
    
    if is_b_pressed():
        set_rgb(0,0,255)
        move(-50,-50,1)
        play("hello")
        print_text("B Butonuna Basıldı!")
        sad()
    
    light = read_light()
    temp = read_temperature()
    print_text(f"Light:{light} Temp:{temp}")
    
    time.sleep(0.1)
