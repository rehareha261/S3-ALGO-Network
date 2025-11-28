import pickle
import time
import networkx as nx
from collections import deque
from matplotlib import pyplot as plt


class DNSCache:
    def __init__(self, max_size=100, ttl=300):
        self.cache = {}
        self.max_size = max_size
        self.ttl = ttl
        self.access_order = deque()

    def get(self, domain):
        current_time = time.time()
        if domain in self.cache:
            record, timestamp = self.cache[domain]
            if current_time - timestamp < self.ttl:
                self.access_order.remove(domain)
                self.access_order.append(domain)
                return record
            else:
                del self.cache[domain]
                self.access_order.remove(domain)
        return None

    def put(self, domain, record):
        if len(self.cache) >= self.max_size:
            oldest_domain = self.access_order.popleft()
            del self.cache[oldest_domain]

        self.cache[domain] = (record, time.time())
        self.access_order.append(domain)


class Network:
    def __init__(self):
        self.computers = nx.Graph()
        self.dns_cache = DNSCache()

    def add_computer(self, computer):
        self.computers.add_node(computer)

    def add_link(self, computer1, computer2, time):
        self.computers.add_edge(computer1, computer2, time=time)

    def resolve_dns(self, domain):
        record = self.dns_cache.get(domain)
        if record is None:
            # Simulate DNS lookup
            record = f"{domain}_ip"
            self.dns_cache.put(domain, record)
        return record

# Note: The rest of the class remains unchanged.