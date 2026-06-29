def longest_unique_substring(s):
    left = 0
    max_len = 0
    seen_characters = set()

    # Move the right side of the window forward
    for right in range(len(s)):
        
        # If the character is already in our window, 
        # shrink from the left until the duplicate is gone
        while s[right] in seen_characters:
            seen_characters.remove(s[left])
            left += 1
            
        # Add the current character to our tracked set
        seen_characters.add(s[right])
        
        # Calculate the size of the current unique window
        window_size = right - left + 1
        
        # Track the maximum length found so far
        if window_size > max_len:
            max_len = window_size
            
    return max_len

# Example test
text = "abcabcbb"
result = longest_unique_substring(text)
print("Length of longest unique substring:", result) # Output: 3 (for "abc")
