import pandas as pd

from figuras import rectangulo
from figuras import triangulo
from figuras import circulo
 
df = pd.read_csv("figuras.csv")
print("El archivo ha sido leido")

for index, row in df.iterrows():
	print(f"Fila {index}: FIGURA={row['FIGURA']}, MEDIDA1={row['MEDIDA1']}, MEDIDA2={row['MEDIDA2']}")
	
	if row ["FIGURA"]=="r":
		base=row["MEDIDA1"]
		altura=row["MEDIDA2"]
		print(rectangulo(base,altura))
	elif row ["FIGURA"]=="t":
		base=row["MEDIDA1"]
		altura=row["MEDIDA2"]
		print(triangulo(base,altura))
	elif row["FIGURA"]=="c":	
		radio=row["MEDIDA1"]
		print(circulo(radio,))

