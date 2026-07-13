from prometheus_client import Counter

SCAN_COUNTER = Counter("sisa_scan_total", "Total number of scans performed")

def inc_scan():
    SCAN_COUNTER.inc()
