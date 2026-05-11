from pyarrow import csv
import fddiscovery
import time
start = time.process_time()
d = csv.read_csv("../data/input_paper.csv")
print(time.process_time() - start)
print(d)
res = fddiscovery.search(d.to_batches())
print(res)
print(len(res))
