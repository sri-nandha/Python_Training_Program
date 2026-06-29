class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Edge case: if s1 is longer than s2, s2 cannot contain a permutation of s1
        if len(s1) > len(s2):
            return False
        
        # Initialize frequency maps for 26 lowercase English letters
        s1_counts = [0] * 26
        s2_counts = [0] * 26
        
        # Populate the initial frequency counts for the first window of length len(s1)
        for i in range(len(s1)):
            s1_counts[ord(s1[i]) - ord('a')] += 1
            s2_counts[ord(s2[i]) - ord('a')] += 1
            
        # Slide the window across s2
        for i in range(len(s2) - len(s1)):
            # If frequency counts match, a permutation exists
            if s1_counts == s2_counts:
                return True
            
            # Slide window to the right:
            # 1. Remove the character leaving the left side of the window
            s2_counts[ord(s2[i]) - ord('a')] -= 1
            # 2. Add the character entering the right side of the window
            s2_counts[ord(s2[i + len(s1)]) - ord('a')] += 1
            
        # Final check for the last window position
        return s1_counts == s2_counts
