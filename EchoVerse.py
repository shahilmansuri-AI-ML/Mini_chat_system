import datetime

# -------------------------------
# Utility: Timestamp
# -------------------------------
def timestamp():
    return datetime.datetime.now().strftime("%H:%M:%S")


# -------------------------------
# Message Class
# -------------------------------
class Message:
    message_counter = 1

    def __init__(self, sender, content):
        self.sender = sender
        self.content = content
        self.id = Message.message_counter
        self.time = timestamp()
        Message.message_counter += 1

    def __str__(self):
        return f"[{self.time}] ({self.id}) {self.sender.username}: {self.content}"


# -------------------------------
# User Class
# -------------------------------
class User:
    def __init__(self, username):
        self.username = username
        self.chatroom = None

    def join_chatroom(self, chatroom):
        if self.chatroom:
            print(f"⚠️  {self.username} is already in a chatroom.")
        else:
            chatroom.add_user(self)
            self.chatroom = chatroom
            print(f"🟢 {self.username} joined **{chatroom.name}**")

    def leave_chatroom(self):
        if not self.chatroom:
            print(f"⚠️  {self.username} is not in any chatroom.")
        else:
            print(f"🔴 {self.username} left **{self.chatroom.name}**")
            self.chatroom.remove_user(self)
            self.chatroom = None

    def send_message(self, content):
        if not self.chatroom:
            print(f"⚠️  {self.username} cannot send a message (not in a chatroom).")
        else:
            self.chatroom.broadcast(self, content)


# -------------------------------
# ChatRoom Class
# -------------------------------
class ChatRoom:
    def __init__(self, name):
        self.name = name
        self.users = []
        self.messages = []

    def add_user(self, user):
        self.users.append(user)
        print(f"👥 Users in {self.name}: {[u.username for u in self.users]}")

    def remove_user(self, user):
        self.users.remove(user)
        print(f"👥 Users in {self.name}: {[u.username for u in self.users]}")

    def broadcast(self, sender, content):
        message = Message(sender, content)
        self.messages.append(message)

        print("─" * 60)
        print(f"{message}")
        print("─" * 60)

    def show_chat_history(self):
        print("\n" + "=" * 60)
        print(f"📜 CHAT HISTORY — {self.name}")
        print("=" * 60)

        if not self.messages:
            print("No messages yet.")
        else:
            for msg in self.messages:
                print(msg)

        print("=" * 60 + "\n")


# ---------------------------------------
# Example Usage (with your name)
# ---------------------------------------
if __name__ == "__main__":
    room = ChatRoom("Developer Hub")

    u1 = User("Shahil")       # ⭐ Your name
    u2 = User("Aarav")        # ⭐ Custom Indian name
    u3 = User("Meera")        # ⭐ Another attractive name

    u1.join_chatroom(room)
    u2.join_chatroom(room)

    u1.send_message("Hello guys! I'm here 😎")
    u2.send_message("Welcome Shahil! 👋")

    u3.join_chatroom(room)
    u3.send_message("Hi everyone! Glad to join 💫")

    room.show_chat_history()

    u1.leave_chatroom()
    u2.leave_chatroom()
    u3.leave_chatroom()
