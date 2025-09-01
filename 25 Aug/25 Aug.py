# File Handling

# import json
# loads - string to json
# load - dictionary to json

import csv
import json

new_data = []

with open('employee.csv', 'r') as employee:
    data = csv.DictReader(employee)
    for i in data:
        if i ['department'] == 'Computer':
            new_data.append(i)
            
with open('summary.json', 'w') as summary:
    json.dump(new_data, summary, indent = 4)

employee.close()