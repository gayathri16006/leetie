# ──────────────────────────────────────────────────
# Problem  : 151. Reverse Words in a String
# Difficulty: Medium
# Tags     : Two Pointers, String
# Link     : https://leetcode.com/problems/reverse-words-in-a-string/
# Runtime  : 0 ms (beats 100%)
# Memory   : 11988000 (beats 100%)
# Language : python
# Copyright: (c) 2026 gayathri16006. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution:
    def reverseWords(self, s):
        words = s.split()
        words.reverse()
        return " ".join(words)