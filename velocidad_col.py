import random

zonas = ["Escolar", "Urbanas", "Rurales", "Nacionales"]
velocidad = random.uniform(0, 200)
zona_rand = random.choice(zonas)

if zona_rand == "Escolar":
    if velocidad <= 30:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. No infringes la norma (límite 30 km/h)")
    else:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. Infringes la norma, reduce a 30 km/h")
elif zona_rand == "Urbanas":
    if velocidad <= 60:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. No infringes la norma (límite 60 km/h)")
    else:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. Infringes la norma, reduce a 60 km/h")
elif zona_rand == "Rurales":
    if velocidad <= 80:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. No infringes la norma (límite 80 km/h)")
    else:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. Infringes la norma, reduce a 80 km/h")
elif zona_rand == "Nacionales":
    if velocidad <= 100:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. No infringes la norma (límite 100 km/h)")
    else:
        print(f"Estás a {velocidad:.1f} km/h en zona {zona_rand}. Infringes la norma, reduce a 100 km/h")
    