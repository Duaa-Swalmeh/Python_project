#impot Necessary libraries
import matplotlib.pyplot as plt
import numpy as np
#create Examination of glycosylated hemoglobin (C1A) class:
class Hemoglobin_A1C_Test:
    # define the constructer function
    def __init__(self):
        self.name = "Hemoglobin A1C test (C1A)"
        self.num_samples = 10
    
    def perform_test(self):
        #Examination information
        print("Performing", self.name)
        print("The number of readings to be entered:",self.num_samples)
        #Create an array to store the 10 readings
        readings = np.zeros(self.num_samples)  
        for i in range(self.num_samples):
            #To show the number of remaining samples
            remaining_samples = self.num_samples - i
            print("Samples remaining:", remaining_samples)
           #Take 10 readings
            readings[i] = float(input("Enter reading {i+1}: "))
        #calculating the average of readings
        average = np.mean(readings)
        print("Average reading:", average)
        #Give results:
        if average < 5.7:
            print("Normal")
        elif 5.7 <= average <= 6.4:
            print("Pre-diabetic")
        else:
            print("Diabetic")
        
        # Plotting the readings
        plt.plot(range(1, self.num_samples + 1),readings, marker='o', linestyle='-',c="#0a1247",lw="7.5")
        font1={"family":"serif","color":"#e31d7c","size":20}
        font2={"family":"Bell MT","color":"#0a1247","size":15}
        font3={"family":"Arial","color":"#0a1247","size":15}
        plt.title("Hemoglobin A1C Readings",fontdict=font1)
        plt.xlabel("Test Number",fontdict=font2)
        plt.ylabel("Reading",fontdict=font3)
        plt.show()
