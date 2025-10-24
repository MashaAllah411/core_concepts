from multiprocessing import Process, cpu_count
import time

def counter(num):
    count = 0
    while count < num:
        count += 1

def main():
    print("CPU count:", cpu_count())

    # Start timer
    start = time.perf_counter()

    # Create processes
    a = Process(target=counter, args=(500000000,))
    b = Process(target=counter, args=(500000000,))

    # Start processes
    a.start()
    b.start()

    print("Processing...")

    # Wait for processes to finish
    a.join()
    b.join()

    # End timer
    end = time.perf_counter()

    print("Done!")
    print(f"Finished in: {end - start:.2f} seconds")

if __name__ == '__main__':
    main()
