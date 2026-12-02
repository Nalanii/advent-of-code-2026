import fileinput
from itertools import islice

ids = {}

for id in fileinput.input(files='input.txt'):
    norm_id = int(id)
    ids[norm_id] = ids[norm_id]+1 if bool(norm_id in ids) else 0 

desc = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=True)}

top_three = islice(desc.items(), 3)

product = 1
for k, v in top_three:
    product *= k

print (product)