# Diccionario con cada número y sus segmentos (A,B,C,D,E,F,G)
# 1 = encendido, 0 = apagado
display = {
    0: [1,1,1,1,1,1,0],
    1: [0,1,1,0,0,0,0],
    2: [1,1,0,1,1,0,1],
    3: [1,1,1,1,0,0,1],
    4: [0,1,1,0,0,1,1],
    5: [1,0,1,1,0,1,1],
    6: [1,0,1,1,1,1,1],
    7: [1,1,1,0,0,0,0],
    8: [1,1,1,1,1,1,1],
    9: [1,1,1,1,0,1,1]
}

print("Display de 7 segmentos con FOR")
for numero in range(10):  # Recorre del 0 al 9
    segmentos = display[numero]
    print(f"Número {numero} -> segmentos {segmentos}")