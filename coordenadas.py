#dijitar um numero xis
x=int(input("dijite o valor Xis:  "))
#dijitar um numero ipisilol
y=int(input("dijite o valor ipisilol:  "))
#se o valor xis e o valor ipisilol for positivo a coordenada e do quadrante 1
if x > 0 and y > 0:
    print(f"a coordenada  {x},",f"{y} pertence ao quadrante 1")
#se o valor xis é negativo valor ipisilol for pisitivo a coordenada e do quadrante 2
elif x < 0 and y > 0:
    print(f"a coordenada  {x},",f"{y} pertence ao quadrante 2")
#se o valor xis e o valor ipisilol for negativo a coordenada e do quadrante 3
elif x < 0 and y < 0:
    print(f"a coordenada  {x},",f"{y} pertence ao quadrante 3")
#se o valor xis é positivo valor ipisilol for negativo a coordenada e do quadrante 4
elif x > 0 and y < 0:
    print(f"a coordenada {x},",f"{y} pertence ao quadrante 4")
#se n for nenhum é nulo
else:
    print(f"a coordenada {x},",f"{y} não faz parte de nenhum quadrante")