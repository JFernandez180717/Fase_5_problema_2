CATEGORIA_CON_DESCUENTO = 'JUGOS'
PRECIO_BASE_UMBRAL = 10000
productos = [
  ['SOPA DE VERDURAS', 'SOPAS', 5000],
  ['CHULETA DE POLLO', 'CARNES', 20000],
  ['COSTILLA BBQ', 'CARNES', 23000],
  ['JUGO DE MANGO', 'JUGOS', 12000],
  ['COCA COLA', 'GASEOSAS', 8000],
  ['BANDEJA PAISA', 'ALMUERZO', 28000]
]

def calcular_precio_final(categoria: str, precio_base: int) -> float:
  return precio_base + (precio_base * 0.15) if categoria == CATEGORIA_CON_DESCUENTO and precio_base > PRECIO_BASE_UMBRAL else precio_base

print('************* MENU RESTAURANTE ***************')
print()
for producto in productos:
  nombre, categoria, precio_base = producto
  precio_final = calcular_precio_final(categoria, precio_base)
  print(f'{nombre}: ${precio_base:.0f} precio final: ${precio_final:.0f}')