class EmailSender:
    def send(self):
        return "Email"

class SmsSender:
    def send(self):
        return "SMS"

email_sender = EmailSender()
sms_sender = SmsSender()

print(email_sender.send())
print(sms_sender.send())
