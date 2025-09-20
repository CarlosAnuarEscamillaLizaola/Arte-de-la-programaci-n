import math 
def rectangulo(base,altura):
	area = base * altura
	perimetro = 2 * (base + altura)
	return f"El area es de: {area}, el perimetro de: {perimetro}."

def triangulo(base,altura):
	area=(base*altura)/2
	hipotenusa=math.sqrt(pow(base,2)+pow(altura,2))
	perimetro=base+altura+hipotenusa
	return f"El area es de: {area}, el perimetro de: {perimetro}."

def circulo(radio,):
	area=math.pi*(radio**2)
	perimetro=math.pi*(radio*2)
	return f"El area es de: {area}, el perimetro de: {perimetro}."
