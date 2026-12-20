import sys
def solve(a,b):
    return a*100/b if a<=b else -1
if __name__ == "__main__":
    try:
        values=list(map(int,sys.argv[1:]))
        if len(values)!=2 or any(v<0 or v>1000000 for v in values) or any(v==0 for v in values[1:]):
            raise ValueError("Use valid nonnegative integers; later arguments must be positive")
        print(solve(*values))
    except (ValueError, ArithmeticError) as exc:
        print("Invalid input:",exc,file=sys.stderr);sys.exit(1)
