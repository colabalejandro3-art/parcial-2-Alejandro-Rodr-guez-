"Sistema de Compra de Boletas — Cine Metro"

GENEROS = ("Acción","Comedia","Drama","Terror","Animación","Ciencia Ficción")

PELICULAS = {
    1: {"titulo":"Guardianes del Cosmos","genero":GENEROS[5],"precio":14000,"horarios":("14:00","17:30","21:00"),"disp":60},
    2: {"titulo":"La Última Risa","genero":GENEROS[1],"precio":12000,"horarios":("15:00","18:00","20:30"),"disp":45},
    3: {"titulo":"Sombras del Pasado","genero":GENEROS[2],"precio":13000,"horarios":("13:30","16:30","19:30"),"disp":50},
}

CUPONES = {"CINE20":0.2,"ESTUDIANTE":0.15}
historial = []

fmt = lambda x: f"${x:,.0f}"

def pedir(msg, cond):
    while True:
        try:
            v = int(input(msg))
            if cond(v): return v
        except: pass
        print("⚠ Intenta de nuevo")

def cartelera():
    print("\nID | PELÍCULA | PRECIO | DISP")
    for i,p in PELICULAS.items():
        print(i,p["titulo"],fmt(p["precio"]),p["disp"])

def compra():
    cartelera()
    i = pedir("ID: ", lambda x: x in PELICULAS and PELICULAS[x]["disp"]>0)
    p = PELICULAS[i]

    for n,h in enumerate(p["horarios"],1):
        print(n,h)
    h = p["horarios"][pedir("Horario: ", lambda x: 1<=x<=len(p["horarios"]))-1]

    cant = pedir("Boletas: ", lambda x: 0<x<=p["disp"])
    sub = p["precio"]*cant

    cod = input("Cupón: ").upper()
    desc = int(sub*CUPONES.get(cod,0))
    total = sub-desc

    print("Total:",fmt(total))
    input("Pagar (Enter)...")

    p["disp"] -= cant
    historial.append((p["titulo"],h,cant,total))
    print("✅ Compra exitosa")

def ver_historial():
    for c in historial:
        print(c)

def menu():
    while True:
        op = input("\n1.Comprar 2.Ver historial 3.Salir: ")
        if op=="1": compra()
        elif op=="2": ver_historial()
        else: break

if __name__ == "__main__":
    menu()