# Programa de Ventas de Pizzería 
# Andres Camilo Ramirez Quesada
# 213022
# Desarrollo de Software
# codigo fuente: autoría propia


#El menú se representa como una matriz: [Nombre del Producto, Categoría,Precio Base].
menu = [
    ["arroz con pollo", "Plato Fuerte", 15000],
    ["Pasta alfredo", "Plato Fuerte",32000],
    ["bandeja paisa", "Plato Fuerte",25000],
    ["Ensalada", "entrada", 15000],
    ["Sopa", "entrada", 8000],
    ["crepp", "Postre", 6000],
    ["brawni con helado", "Postre", 10000],
    ["Copa de Vino", "Bebida", 12000],
]

def calcular_precio_final(producto):
    #Definir la categoría objetivo, el umbral de precio y el descuento a aplicar
    
    categoria_objetivo = "Plato Fuerte"
    umbral_precio = 20000
    descuento = 0.15
    
    nombre, categoria, precio_base = producto #Desempaquetar el producto en sus componentes
  
    
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
        aplico_descuento = True
    else:
        precio_final = precio_base
        aplico_descuento = False
    return precio_final, aplico_descuento


if __name__ == "__main__":
    
    print("-----------Menú del Restaurante-----------")
    for item in menu:
        print(f"{item[0]} | {item[1]} | Precio Base: ${item[2]}")
    
    print("\n---------Productos con Descuento Aplicado---------")
    for item in menu:
        precio_final, aplico_descuento = calcular_precio_final(item)
        if aplico_descuento:
            print(f"{item[0]} | Precio Final: ${precio_final:.2f}")
            
