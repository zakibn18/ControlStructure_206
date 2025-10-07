n = int(input("Masukkan nilai n untuk batas deret Fibonaci: "))

a, b = 0, 1

print("Deret Fibonaci hingga", n, ":")
while a <= n:
  print(a, end=" ")
  a, b = b, a + b