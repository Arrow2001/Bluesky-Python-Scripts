from atproto import Client, IdResolver, models
from gpiozero import Button

USERNAME = 'enter your own app username'
PASSWORD = "inseret own app password"
button = Button(17) # connects to gpio 17

client = Client()
client.login(USERNAME, PASSWORD)

dm_client = client.with_bsky_chat_proxy()
dm = dm_client.chat.bsky.convo

convo_list = dm.list_convos()
print(f"Chats ({len(convo_list.convos)}:")
for convo in convo_list.convos:
    members = ', '.join(member.display_name if member.display_name is not None else "Unknown" for member in convo.members)
    print(f'- ID: {convo.id} ({members})')

def message_user():
    message = dm.send_message(
        models.ChatBskyConvoSendMessage.Data(
            convo_id='enteridhere', # need to grab the id that is printed from the code above to whoever you want the app to DM
            message=models.ChatBskyConvoDefs.MessageInput(
                text=f"Testing. Hello, World." # was a longer message but simplified to hello world for privacy reasons
                ),
            )
        )
    print("Sent message")
    
button.when_pressed = message_user
