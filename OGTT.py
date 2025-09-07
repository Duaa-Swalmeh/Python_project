#impot Necessary libraries
import matplotlib.pyplot as plt
import numpy as np
#Oral glucose tolerance test:
class Oral_Glucose_Tolerance_Test:
    # define the constructer function
    def __init__(self):
         self.name = "Oral Glucose Tolerance Test (OGTT)"
         self.num_samples = 6
    def perform_test(self):
        #Examination information
        print("Performing", self.name)
        print("The number of readings to be entered:",self.num_samples)
        #Create an array to store the 6 readings
        readings = np.zeros(self.num_samples)
        for i in range(self.num_samples):
            #To show the number of remaining samples
            remaining_samples = self.num_samples - i
            print("Samples remaining:",remaining_samples)
            #Take 6 readings
            readings[i] = float(input("Enter reading {i+1}: "))
            #calculating the average of readings
            average = np.mean(readings)
        print("Average reading:", average)
        #give results   
        if average < 140:
            print("Normal")
            result = "Normal"
        elif 140 <= average <= 199:
            print("Pre-diabetic")
            result = "Normal"
        else:
            print("Diabetic")
            result = "Diabetic"
        # Pie chart for the result
        my_labels = ['Normal', 'Pre-diabetic', 'Diabetic']
        counts = [result.count('Normal'), result.count('Pre-diabetic'), result.count('Diabetic')]
        my_colors=["#66023c","#fe676e","#c73866"]
        plt.pie(counts,startangle=90,labels=my_labels,shadow=True,colors=my_colors)
        plt.legend(title="Result of Oral Glucose Tolerance Test")
        plt.show()
      
