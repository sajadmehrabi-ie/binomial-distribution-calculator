def factorial(number):
    fnumber = int(number)
    fresult = 1
    for i in range(1, fnumber + 1):
            fresult = fresult * i
    return float(fresult)        

def choosing(n, x):
      a = factorial(n)
      nx = float(n - x)
      b = factorial(nx)
      c = factorial(x)
      return float(a / (b * c))

def bmodel(n, x, p):
      parta = choosing(n,x)
      partb = float(((p)**(x)) * ((1 - p)**(n - x)))
      return float(parta * partb)

def totalbmodel():
      bmrest = bmodel(nnumber, 0, pnumber)
      bmsum = 0
      for j in range(0, xnumber + 1):
            print ("P { x =",j,"} =", bmrest)
            bmsum = bmsum + bmrest
            bmrest = (((pnumber)/(1-pnumber)) * ((nnumber - j) / (j+1))) * bmrest
      return float(bmsum)      

nnumber = int(input("Enter n:"))
xnumber = int(input("Enter x:"))
pnumber = float(input("Enter p:"))
#bmresult = bmodel(nnumber, xnumber, pnumber)
#print ("P { x =",xnumber,"} =", bmresult)
bmtotal = totalbmodel()
print ("P { x <=",xnumber,"} =", bmtotal)