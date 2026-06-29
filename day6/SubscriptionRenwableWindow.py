def max_renewal_window_basic(num, k):
    left = 0
    max_len = 0

   
    for right in range(len(num)):

        
        current_window = num[left : right + 1]

        
        while max(current_window) - min(current_window) > k:
            left += 1
            current_window = num[left : right + 1]

        
        window_size = right - left + 1

      
        if window_size > max_len:
            max_len = window_size

    return max_len



num = [1, 3, 5, 7, 9]
threshold = 4

result = max_renewal_window_basic(num, threshold)
print("Maximum window size:", result)  # Output: 3
