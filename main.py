from input_handler import get_user_input
from scanner import run_scan

import time

def main():
    try:
        target, start, end, threads = get_user_input()
        print(f"\nScanning {target} from port {start} to {end} with {threads} threads...\n")
        start_time = time.time()

        run_scan(target, start, end, threads)

        end_time = time.time()
        print(f"\nScan completed in {end_time - start_time:.2f} seconds")

    except KeyboardInterrupt:
        print("\nScan interrupted by user. Exiting...")


if __name__ == "__main__":
    main()