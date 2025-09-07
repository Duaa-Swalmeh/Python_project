#create DiabetesSystem class
class _DiabetesSystem_:
    # define the constructer function
    def __init__(self):
        self.username = "nurse"
        self.password = "123456"
        self.attempts = 3
    #define login function
    def loginfun(self):
        while self.attempts > 0:
            _entered_username = input("Enter username: ")
            _entered_password = input("Enter password: ")
            if _entered_username == self.username and _entered_password == self.password:
                return True
            else:
                self.attempts -= 1
                print("Invalid username or password.\n Attempts left:", self.attempts)
        print("You've exceeded maximum attempts. Exiting...")
        return False



