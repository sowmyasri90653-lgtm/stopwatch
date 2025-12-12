import time

def main():
    print("=== Stopwatch CLI ===")
    print("Commands: start | stop | reset | exit")
    
    start_time = None
    elapsed_time = 0

    while True:
        command = input("\nEnter command: ").lower()

        if command == "start":
            if start_time is None:
                start_time = time.time()
                print("Stopwatch started...")
            else:
                print("Already running.")

        elif command == "stop":
            if start_time is not None:
                elapsed_time += time.time() - start_time
                start_time = None
                print(f"Stopped. Elapsed Time: {elapsed_time:.2f} seconds")
            else:
                print("Stopwatch is not running.")

        elif command == "reset":
            start_time = None
            elapsed_time = 0
            print("Stopwatch reset to 0.")

        elif command == "exit":
            print("Exiting Stopwatch...")
            break

        else:
            print("Invalid command! Use start | stop | reset | exit")

        # Live running time display if running
        if start_time is not None:
            current = elapsed_time + (time.time() - start_time)
            print(f"Current Time: {current:.2f} seconds")

if __name__ == "__main__":
    main()
