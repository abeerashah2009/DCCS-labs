#!/usr/bin/env python3
import re
import sys

CANDIDATE = re.compile(r'(?<!\d)(?:\d[ -]?){13,19}(?<=\d)')

def luhn_valid(number: str) -> bool:
    total = 0
    for index, digit in enumerate(reversed(number)):
        value = int(digit)
        if index % 2 == 1:
            value *= 2
            if value > 9:
                value -= 9
        total += value
    return total % 10 == 0

def mask(pan: str) -> str:
    return pan[:6] + "..." + pan[-4:]

def main(paths):
    found = set()
    for path in paths:
        try:
            with open(path, 'r', errors='ignore') as fh:
                for lineno, line in enumerate(fh, 1):
                    for match in CANDIDATE.finditer(line):
                        digits = re.sub(r'[ -]', '', match.group())
                        if 13 <= len(digits) <= 19 and luhn_valid(digits):
                            print(f"{path}:{lineno}  {mask(digits)}")
                            found.add(digits)
        except (IsADirectoryError, FileNotFoundError):
            continue
    print(f"\nDISTINCT_VALID_PANS={len(found)}")

if __name__ == "__main__":
    main(sys.argv[1:])
