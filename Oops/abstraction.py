from abc import ABC,abstractmethod
class sample:
    @abstractmethod
    def chat(self):
        pass
    @abstractmethod
    def story(self):
        pass
    @abstractmethod
    def post(self):
        pass
    @abstractmethod
    def reels(self):
        pass
    @abstractmethod
    def videocall(self):
        pass
    @abstractmethod
    def call(self):
        pass
    def gift(self):
        print("Gifts")
class instagram(sample):
    def chat(self):
        print("Chats")
    def story(self):
        print("Story")
    def reels(self):
        print("Reels")
    def videocall(self):
        print("Videocall")
    def call(self):
        print("Call")
i=instagram()
i.chat()
i.story()
i.post()
i.reels()
i.videocall()
i.call()
i.gift()
 


