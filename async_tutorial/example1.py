import time

def fetch_file(param):
    print(f"Do something with {param}")
    time.sleep(param)
    print(f"Done with {param}")
    return f"result of {param}"


def main():
    result1 = fetch_file(1)
    print(f"task 1 fully completed")
    result2 = fetch_file(2)
    print(f"task 2 fully completed")
    return [result1,result2]

t1 = time.perf_counter()
results = main()
print(results)

t2 = time.perf_counter()
print(f"finished in {t2 - t1:.2f} seconds")

