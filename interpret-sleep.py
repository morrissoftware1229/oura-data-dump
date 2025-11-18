import json
from datetime import datetime, timedelta

with open('./other-sleep.txt', 'r') as f:
    content = f.read()

content = json.loads(content)

bedtime_start = content["data"][len(content["data"]) - 1]["bedtime_start"][11:19]
bedtime_start = datetime.strptime(bedtime_start, '%H:%M:%S')

sleep_category_stream = content["data"][len(content["data"]) - 1]["sleep_phase_5_min"]

for x in range(0, len(sleep_category_stream)):
    that_time = bedtime_start + timedelta(minutes=5*x)
    if sleep_category_stream[x] == '4':
        print(that_time.time())

# keys = content.__dict__.keys()

# pprint.pprint(keys)

# 4444424422111422111224221114242112222112334342223332221223333422222222222332