from queue import Queue, Empty
from threading import Thread

from banner import grab_banner
from output import display_result

import socket


def scan_port(target, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            result = s.connect_ex((target, port))
            return result == 0
    except Exception:
        return False


def run_scan(target, start, end, thread_count):
    port_queue = Queue()

    for port in range(start, end + 1):
        port_queue.put(port)

    def worker():
        while True:
            try:
                port = port_queue.get_nowait()
            except Empty:
                break

            if scan_port(target, port):
                banner = grab_banner(target, port)
                display_result(port, banner)

            port_queue.task_done()

    threads = []

    for _ in range(thread_count):
        t = Thread(target=worker)
        t.start()
        threads.append(t)

    port_queue.join()

    for t in threads:
        t.join()