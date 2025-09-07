#impot Necessary libraries
import matplotlib.pyplot as plt
#Fasting blood sugar level test.
class Fasting_Blood_Sugar_Level_Test:
    # define the constructer function
    def __init__(self):
        self.name = "Fasting Blood Sugar Level Test (FBSLT)"
        self.num_samples = 1
    def perform_test(self):
        #Examination information
        print("Performing" ,self.name)
        print("The number of readings to be entered:",self.num_samples)
        #Take one reading
        reading = float(input("Enter fasting blood sugar level reading (mg/dl): "))
        #Results
        if reading < 100:
            print("Normal")
        elif 100 <= reading <= 125:
            print("Pre-diabetic")
        else:
            print("Diabetic")
        # Plotting the reading
    
        plt.scatter(range(1, self.num_samples + 1), reading, c="#ff2701", label='Fasting Blood Sugar Level')
        plt.title("Fasting Blood Sugar Level Test")
        plt.xlabel("Test Number")
        plt.ylabel("Reading (mg/dl)")
        plt.show()