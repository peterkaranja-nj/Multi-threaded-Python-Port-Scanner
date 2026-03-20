import socket

def grab_banner(target, port, timeout=1):
    """
    Grab a banner for the given port.
    
    """

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((target, port))

            
            banner = s.recv(1024)
            banner = banner.decode(errors="ignore")  # ignore invalid bytes
            banner = banner.replace("\r", "").replace("\n", " ").strip()  # single line
            return banner[:100]  # limit length to 100 chars

    except Exception:
        return None