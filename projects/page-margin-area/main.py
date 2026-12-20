import sys
def solve(a,b,c):
    return max(0,a-2*c)*max(0,b-2*c)
if __name__ == "__main__":
    try:
        values=list(map(int,sys.argv[1:]))
        if len(values)!=3 or any(v<0 or v>1000000 for v in values) or any(v==0 for v in values[1:]):
            raise ValueError("Use valid nonnegative integers; later arguments must be positive")
        print(solve(*values))
    except (ValueError, ArithmeticError) as exc:
        print("Invalid input:",exc,file=sys.stderr);sys.exit(1)
