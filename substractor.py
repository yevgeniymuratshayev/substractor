#A script that checks the To.py file for email from the From.py file. 
# The result is written to the Result.py file.
import csv
arFrom = []
arTo = []
countFrom = 0
countTo = 0

def substractor(arFrom, arTo):
    result = []
    for rowTo in arTo:
        found = False
        for rowFrom in arFrom:
            if rowTo[2] == rowFrom[2]:
                found = True
                break
        if not found:
            result.append(rowTo)
    return result

with open('From.csv', mode='r') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        if countFrom > 0:
            arFrom.append(row)
        countFrom += 1
        
with open('To.csv', mode='r') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        if countTo > 0:
            arTo.append(row)
        countTo += 1

result = substractor(arFrom, arTo)
with open('Result.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(result)

print("Subtraction completed. Result saved to 'Result.csv'.")
