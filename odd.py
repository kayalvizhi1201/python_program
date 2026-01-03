#!/usr/bin/env python3

def is_even(n: int) -> bool:
    return n % 2 == 0

def main():
    s = input("Enter an integer: ").strip()
    try:
        n = int(s)
    except ValueError:
        print("Not an integer")
        return
    print("even" if is_even(n) else "odd")

if __name__ == "__main__":
    main()