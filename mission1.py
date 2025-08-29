import sys

def sum_fourth_power(nums):
    if not nums:
        return 0
    head, *tail = nums
    if head < 0:
        return head**4 + sum_fourth_power(tail)
    else:
        return sum_fourth_power(tail)

def process_test_cases(test_cases):
    if not test_cases:
        return []
    
    X_line, numbers_line, *rest = test_cases
    X = int(X_line.strip())
    numbers = list(map(int, numbers_line.strip().split()))
    
    if len(numbers) != X:
        return [-1] + process_test_cases(rest)
    
    total = sum_fourth_power(numbers)
    return [total] + process_test_cases(rest)

def main():
    # Read input, ignore empty lines
    input_lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    N = int(input_lines[0])
    test_cases = input_lines[1:]
    
    results = process_test_cases(test_cases)
    print(*results, sep='\n')

if __name__ == "__main__":
    main()
