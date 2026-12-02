# ──────────────────────────────────────────────────
# Problem  : 66. Plus One
# Difficulty: Easy
# Tags     : Array, Math
# Link     : https://leetcode.com/problems/plus-one/
# Runtime  : 1 ms (beats 15%)
# Memory   : 12248000 (beats 39%)
# Language : python
# Copyright: (c) 2026 gayathri16006. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def plusOne(self, digits):
       num = int(''.join(map(str, digits)))
       num += 1
       return list(map(int, str(num)))