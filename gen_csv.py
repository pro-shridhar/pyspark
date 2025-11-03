import csv

ds = {
   'user': "root",
   'password': 'Appu1234'
}

fieldnames = [x for x in ds]
print(fieldnames)

with open('credentials.csv','w') as file:
    write_csv = csv.DictWriter(file, fieldnames=fieldnames)
    write_csv.writeheader()
    write_csv.writerow(ds)