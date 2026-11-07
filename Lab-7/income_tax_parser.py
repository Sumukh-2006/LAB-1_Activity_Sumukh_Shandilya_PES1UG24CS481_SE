def clean_pan(pan):
    """
    Removes spaces from a PAN and upper-cases it.
    Assumes pan is a non-empty string.
    Hardened against null/non-string inputs and malformed text.
    """
    if not isinstance(pan, str):
        return ""
    return pan.strip().replace(' ', '').upper()

def parse_amount(text):
    """
    Converts an amount such as 'Rs 12,50,000' into an int.
    Assumes only digits remain after removing 'Rs', commas and spaces.
    Hardened against null/non-string inputs, empty strings, and malformed characters.
    """
    if not isinstance(text, str):
        return 0
    cleaned = text.replace('Rs.', '').replace('Rs', '').replace(',', '').replace(' ', '').strip()
    try:
        return int(cleaned)
    except (ValueError, TypeError):
        return 0

def parse_tax_slab(line):
    """
    Parses 'LOW-HIGH:RATE' into a (low, high, rate) tuple.
    Assumes the line is always in that exact format.
    Hardened against null/non-string inputs, missing delimiters, and non-numeric values.
    """
    if not isinstance(line, str):
        return 0, 0, 0
    try:
        limits, rate = line.split(':')
        low, high = limits.split('-')
        return int(low.strip()), int(high.strip()), int(rate.strip())
    except (ValueError, TypeError, AttributeError):
        return 0, 0, 0

def main():
    print("==== Running clean_pan ====")
    value = input("Enter a PAN (e.g. abcde 1234f): ")
    print("Cleaned PAN:", clean_pan(value))

    print("\n==== Running parse_amount ====")
    value = input("Enter an amount (e.g. Rs 12,50,000): ")
    print("Amount in rupees:", parse_amount(value))

    print("\n==== Running parse_tax_slab ====")
    value = input("Enter a tax slab as LOW-HIGH:RATE (e.g. 250000-500000:5): ")
    print("Tax slab (low, high, rate):", parse_tax_slab(value))

if __name__ == "__main__":
    main()
