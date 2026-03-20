#  Multi-threaded Port Scanner (Python)

A high-performance port scanner built in Python using socket programming, threading, and queue-based concurrency.

## Features

- Multi-threaded scanning using **queue + worker pattern** for controlled concurrency.
- Supports **customizable port ranges** and **number of threads**.
- Banner grabbing for common services (SSH, HTTP, HTTPS).
- Logs results in **UTF-8 encoded, timestamped results.txt**.
- Professional CLI interface with **argparse**:
  - `target` (required)  
  - `-s / --start` (start port, default: 1)  
  - `-e / --end` (end port, default: 1024)  
  - `-t / --threads` (number of threads, default: 50)
- Graceful handling of **keyboard interrupts** (`Ctrl+C`) and errors.

## Concepts Demonstrated

* Socket programming
* Concurrency (threads + queues)
* Structured programming
* Network fundamentals
* System design patterns

## Usage

```bash
python main.py <target> --start 1 --end 1024 --threads 100
```

Example:

```bash
python main.py scanme.nmap.org --start 20 --end 100 --threads 50
```

## 📂 Project Structure

* main.py → entry point
* scanner.py → scanning engine
* banner.py → banner grabbing
* output.py → display + logging
* input_handler.py → CLI input



## ⚠️ Disclaimer

Use only on systems you own or have permission to scan.
