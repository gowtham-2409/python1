class whatsapp:
    def chat(self):
        print("Gifts Loc Contacts")
class whatsappv2(whatsapp):
    def chat(self):
        super().chat()
        print("Payments")
w=whatsappv2()
w.chat()
