# -*- codding: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
EQUIPOS =[
    {'codigo': 'EQ-1000', 'name': 'Laptop Dell Latitude 5440', 'categoria': 'laptop'},
    {'codigo': 'EQ-1001', 'name': 'Laptop HP ProBook 450', 'categoria': 'laptop'},
    {'codigo': 'EQ-1002', 'name': 'Proyector Epson EB-X51', 'categoria': 'proyector'},
    {'codigo': 'EQ-1003', 'name': 'Camara Canon EQ7', 'categoria': 'camara'},
    {'codigo': 'EQ-1004', 'name': 'Tripode Manfrotto', 'categoria': 'otro'},
]

creados = 0
for equipo in EQUIPOS:
    if Equipo.search_count([('codigo', '=', equipo['codigo'])]):
        print(f"{equipo['codigo']}: ya existe, se omite")
        continue

    Equipo.create(equipo)
    creados += 1
    print(f"{equipo['codigo']}: creado")

env.cr.commit()
total = Equipo.search_count([])
print(f"\n{creados} equipos nuevos. Total en la base de datos: {total}")

