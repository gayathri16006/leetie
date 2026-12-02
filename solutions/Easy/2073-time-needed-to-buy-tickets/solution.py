# ──────────────────────────────────────────────────
# Problem  : 2073. Time Needed to Buy Tickets
# Difficulty: Easy
# Tags     : Array, Queue, Simulation
# Link     : https://leetcode.com/problems/time-needed-to-buy-tickets/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12172000 (beats 61%)
# Language : python
# Copyright: (c) 2026 gayathri16006. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        time = 0
        for i in range(len(tickets)):
            if i <= k:
                time += min(tickets[i], tickets[k])
            else:
                time += min(tickets[i], tickets[k] - 1)
        return time
        
        