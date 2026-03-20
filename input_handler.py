import argparse
import sys

def get_user_input():
    parser = argparse.ArgumentParser(
        description="Multi-threaded Port Scanner",
        epilog="Example: python main.py scanme.nmap.org -s 20 -e 100 -t 50"
    )

    parser.add_argument("target", help="Target IP or domain")
    parser.add_argument("-s", "--start", type=int, default=1, help="Start port")
    parser.add_argument("-e", "--end", type=int, default=1024, help="End port")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Number of threads")

    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit()

    args = parser.parse_args()

    # validation
    if args.start < 1 or args.end > 65535 or args.start > args.end:
        parser.error("Invalid port range. Must be between 1–65535 and start <= end.")

    if args.threads <= 0:
        parser.error("Threads must be a positive number.")

    return args.target, args.start, args.end, args.threads