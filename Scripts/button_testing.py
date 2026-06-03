from atproto import Client
from gpiozero import Button
from signal import pause
import random

HANDLE = "enter your own app's username"
PASSWORD = "enter your app's password here"

button = Button(17) # button is wired to GPIO 17

thingsToPost = [
    ""
    ]
def post_to_bsky():
    client = Client()
    client.login(HANDLE, PASSWORD)
    client.send_post(text=random.choice(thingsToPost))
    print("Posted to Bsky.")
    
button.when_pressed = post_to_bsky

pause()
