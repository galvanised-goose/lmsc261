# importing ramps.json and converting it to a readable dictionary
import json
data_json = open("ramps.json")
data_dict = json.load(data_json)

kv_pairs = data_dict.items()
for k, v in kv_pairs:
    print(f"{k}s favorite ramp is {v}")