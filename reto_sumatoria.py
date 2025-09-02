# sumatoria de numeros naturales
def sumatoria(n):
    if n == 0:
        return 0
    else:
        return n + sumatoria(n-1)


sumatoriaN = print(sumatoria(5))
