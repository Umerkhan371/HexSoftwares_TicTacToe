def fibonacci_series(n):
    """
    Generate Fibonacci series up to n terms.

    Parameters:
        n (int): Number of terms

    Returns:
        list: Fibonacci series
    """
    if n <= 0:
        return []

    series = []

    a, b = 0, 1

    for _ in range(n):
        series.append(a)
        a, b = b, a + b

    return series


# Example usage
if __name__ == "__main__":
    terms = int(input("Enter number of terms: "))
    result = fibonacci_series(terms)
    print("Fibonacci Series:", result)