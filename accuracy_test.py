import csv
import math

with open("ldp_accuracy_tests_formatted.csv","r") as file:
    data = csv.reader(file)
    x = 0
    c_err = float(0.0)
    l_err = float(0.0)
    for row in data:
        if x > 0:
            c_err += ((math.fabs(float(row[1]) - float(row[0])))/float(row[0]))
            l_err += ((math.fabs(float(row[2]) - float(row[0])))/float(row[0]))
        if x % 10 == 0:
            c_err *= 10.0
            l_err *= 10.0
            print(f"RESULT:{c_err},{l_err}")
            c_err = float(0.0)
            l_err = float(0.0)

        x += 1