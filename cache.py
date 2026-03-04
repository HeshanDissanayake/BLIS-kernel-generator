"""
Cache simulation and analysis module for memory access patterns.
"""


class Cache:
    """Simple cache simulator for analyzing memory access patterns."""
    
    def __init__(self, size, line_size, associativity):
        """
        Initialize cache simulator.
        
        Args:
            size: Total cache size in bytes
            line_size: Cache line size in bytes
            associativity: Set associativity (1 for direct-mapped, size/line_size for fully associative)
        """
        self.size = size
        self.line_size = line_size
        self.associativity = associativity
        self.num_sets = size // (line_size * associativity)
        
        # Statistics
        self.hits = 0
        self.misses = 0
        self.accesses = 0
        
        # Cache storage: list of sets, each set contains list of (tag, valid, lru_counter)
        self.cache = [[None] * associativity for _ in range(self.num_sets)]
        self.lru_counters = [[0] * associativity for _ in range(self.num_sets)]
    
    def access(self, address):
        """
        Simulate a cache access.
        
        Args:
            address: Memory address to access
            
        Returns:
            True if hit, False if miss
        """
        self.accesses += 1
        
        # Calculate set index and tag
        set_index = (address // self.line_size) % self.num_sets
        tag = address // (self.line_size * self.num_sets)
        
        # Check for hit
        for i in range(self.associativity):
            if self.cache[set_index][i] == tag:
                self.hits += 1
                self._update_lru(set_index, i)
                return True
        
        # Miss - find victim and replace
        self.misses += 1
        victim = self._find_lru(set_index)
        self.cache[set_index][victim] = tag
        self._update_lru(set_index, victim)
        return False
    
    def _update_lru(self, set_index, way):
        """Update LRU counters after access."""
        for i in range(self.associativity):
            if i == way:
                self.lru_counters[set_index][i] = 0
            else:
                self.lru_counters[set_index][i] += 1
    
    def _find_lru(self, set_index):
        """Find LRU way in the set."""
        return self.lru_counters[set_index].index(max(self.lru_counters[set_index]))
    
    def get_stats(self):
        """Return cache statistics."""
        hit_rate = self.hits / self.accesses if self.accesses > 0 else 0
        return {
            'hits': self.hits,
            'misses': self.misses,
            'accesses': self.accesses,
            'hit_rate': hit_rate,
            'miss_rate': 1 - hit_rate
        }
    
    def reset(self):
        """Reset cache state and statistics."""
        self.hits = 0
        self.misses = 0
        self.accesses = 0
        self.cache = [[None] * self.associativity for _ in range(self.num_sets)]
        self.lru_counters = [[0] * self.associativity for _ in range(self.num_sets)]


def analyze_access_pattern(addresses, cache_config):
    """
    Analyze memory access pattern with given cache configuration.
    
    Args:
        addresses: List of memory addresses
        cache_config: Dictionary with 'size', 'line_size', 'associativity'
        
    Returns:
        Dictionary with cache statistics
    """
    cache = Cache(**cache_config)
    
    for addr in addresses:
        cache.access(addr)
    
    return cache.get_stats()