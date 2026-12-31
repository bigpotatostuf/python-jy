import csv

name = input("What's your name? ")
home = input("Where's your home? ")

with open("write_csv_students.csv", "a", newline='\n') as file:
    writer = csv.writer(file)
    writer.writerow([name, home])