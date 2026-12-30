# 205. Isomorphic Strings
# https://leetcode.com/problems/isomorphic-strings/

# Problem:
# Given two strings s and t, determine whether they are isomorphic.
# Each character in s must consistently map to exactly one character in t.
# Two different characters in s cannot map to the same character in t.
# A character is allowed to map to itself.

# --------------------------
# Approach: Two Hash Maps
# --------------------------
# Time: O(n)
# Space: O(n)
#
# Description:
# - Use dict1 to store mappings from characters in s to characters in t.
# - Use dict2 to store reverse mappings from characters in t to characters in s.
# - The first check ensures one character in s does not map to multiple
#   different characters in t.
# - The second check ensures two different characters in s do not map
#   to the same character in t.
# - If either mapping is inconsistent, return False.
# - If every character pair follows a valid one-to-one mapping, return True.

class Solution(object):
    def isIsomorphic(self, s, t):
        dict1 = dict()  # Maps characters from s to t
        dict2 = dict()  # Maps characters from t back to s

        # Compare characters at the same positions in both strings
        for char_s, char_t in zip(s, t):
            # If char_s was previously mapped, it must still map to char_t
            if char_s in dict1 and dict1[char_s] != char_t:
                return False

            # If char_t was previously mapped, it must still map back to char_s
            if char_t in dict2 and dict2[char_t] != char_s:
                return False

            # Save the mapping in both directions
            dict1[char_s] = char_t
            dict2[char_t] = char_s

        # All character mappings were valid and consistent
        return True