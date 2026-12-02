import fileinput
from itertools import islice

def topThree(reverse=True):
    ids = {}

    for id in fileinput.input(files='day-01-input.txt'):
        norm_id = int(id)
        ids[norm_id] = ids[norm_id]+1 if bool(norm_id in ids) else 0 

    desc = {k: v for k, v in sorted(ids.items(), key=lambda item: item[1], reverse=reverse)}

    top_three = islice(desc.items(), 3)

    product = 1
    for k, v in top_three:
        product *= k

    return product

print ('Product of most common IDs: ' + str(topThree()))
print ('Product of least common IDs: ' + str(topThree(False)))