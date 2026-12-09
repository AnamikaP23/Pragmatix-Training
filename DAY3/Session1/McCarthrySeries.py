n=101
def mcC(n):
    if n>100:
        return n-10
    mcC(mcC(n+11))
print(mcC(n))