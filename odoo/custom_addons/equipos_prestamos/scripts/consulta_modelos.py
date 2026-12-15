#montar una variable con respecto al modelo etiqueta
Etiqueta = env['equipo.etiqueta']
etiquetas = Etiqueta.search([])
etiquetas

#limpiar el entorno del shell de odoo
env.cr.rollback()
env.invalidate_all()

#imprimir ids
etiquetas.ids

#vwer lista de un campo especifico
etiquetas.mapped('name')

#filtar por un campo especifico
equipos.filtered(lambda e: e.estado == 'prestado')

#consulta
Equipo.search([('estado', '=', 'disponible')])
Equipo.search([('estado', '=', 'disponible'), ('name', '=', 'Laptop Dell 2-K1Q2')])
for equipo in equipos:
    print("Equipo nombre", equipo.name)
    print("Equipo codigo", equipo.codigo)

for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
    print("Equipo nombre", equipo.name)

contar_equipos = Equipo.search_count([])
print("cantidad equipos: ", contar_equipos)
#cantidad equipos:  6


#ordenar por un campo especifico
equipos.sorted('name', reverse=True) 
equipos.sorted(key =lambda e: (e.categoria, e.name)) 

'''
a = Equipo.browse([1,2,3])
>>> b = Equipo.browse([2,3])
>>> a | b                                        UNION
equipo.prestamos.equipo(1, 2, 3)
>>> a & b                                    INTERSECCION                                    
equipo.prestamos.equipo(2, 3)
>>> a - b                                     DIFERENCIA     
equipo.prestamos.equipo(1,)

'''

'''
>>> for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
...     print('prestamo equipo'+prestamo.equipo_id.name)
... 
>>> for equipo in equipos:
...     print("Equipo: "+ equipo.name)
...     print("Marca: "+ (equipo.marca_id.name or "Sin Marca"))
... 

Equipo: LAPTOP XYZ
Marca: ASUS
Equipo: LAPTOP XSA
Marca: Sin Marca
Equipo: Impresora EPSON L350
Marca: Sin Marca
Equipo: Laptop Dell 2-K1Q2
Marca: Dell

'''
#grupos asociados y grupos de usuario
env.user.name
env.ref('base.group_user')


#contecto usuario
env.context

#sudo - privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])


#Dominios de rango
equipos = Equipo.search([('estado', '!=', 'disponible')])
equipos
equipo.prestamos.equipo(1, 2, 5)

equipos = Equipo.search_count([('name', 'ilike', 'moni%')])
equipos
0

equipos = Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])
equipos
5

equipos = Equipo.search_count([('estado', 'not in', ['disponible', 'mantenimiento'])])
equipos
1

equipos = Equipo.search_count([('name', 'not ilike', 'lap')])
equipos
2

equipos = Equipo.search_count([('id', '>=', 3)])
equipos
4
equipos = Equipo.search_count([('id', '>', 3)])
equipos
3

equipos = Equipo.search_count([('id', '<', 3)])

equipos = Equipo.search(['|',('estado', '=', 'disponible'),('categoria', '=', 'proyector')])

def dominio_equipos(categoria=None, solo_disponibles=False):
    filtro = []
    if categoria:
        filtro.append(('categoria', '=', categoria))
    if solo_disponibles:
        filtro.append(('estado', '=', 'disponible'))
    return env['equipo.prestamos.equipo'].search(filtro)

'''
>>> for equipo in equipos:
...     print("nombre de equipo:", equipo.name)
... 
nombre de equipo: LAPTOP XYZ
nombre de equipo: LAPTOP XSA
nombre de equipo: Laptop Dell 2-K1Q2
nombre de equipo: Laptop HP 754-HK122

'''


'''
SCRIPTS DE CONSULTA HECHO MEDIANTE EMPLEADOS

# montar una variable con respecto al modelo empleados
Empleados = env['equipo.empleados']
empleados = Empleados.search([])

# limpiar el entorno del shell de odoo
env.cr.rollback()
env.invalidate_all()

# imprimir ids
empleados.ids

# ver lista de un campo especifico
empleados.mapped('nombre')

# filtrar por un campo especifico
empleados.filtered(lambda e: e.apellido == 'García')

# consulta
empleados.search([('departamento_id', '=', 2)])
empleados.search([('departamento_id', '=', 3)])
empleados.search([('departamento_id', '=', 1)])

for empleado in empleados:
    print("Nombre del empleado:", empleado.nombre)
    print("Departamento:", empleado.departamento_id.name)

for empleado in Empleados.search([], order='nombre desc', limit=3, offset=0):
    print("Nombre del empleado:", empleado.nombre)

conteo_empleados = Empleados.search_count([])
conteo_empleados

# ordenar por un campo especifico
empleados.sorted(key=lambda e: (e.cedula, e.nombre))

# operaciones de conjuntos
a = Empleados.browse([1, 2, 3])
b = Empleados.browse([2, 3])
a | b
a & b
a - b

# grupos asociados y grupos de usuario
env.user.name
env.ref('base.group_user')

# contexto usuario
env.context

# sudo - privilegios elevados
env['equipo.empleados'].sudo().search_count([])

# Dominios de rango
empleados = Empleados.search([('departamento_id', '!=', 1)])
empleados
empleados = Empleados.search_count([('nombre', 'ilike', 'mat%')])
empleados
empleados = Empleados.search_count([('departamento_id', 'in', [1, 2])])
empleados
empleados = Empleados.search_count([('departamento_id', 'not in', [1, 2])])
empleados
empleados = Empleados.search_count([('nombre', 'not ilike', 'mat')])
empleados
empleados = Empleados.search_count([('id', '>=', 3)])
empleados
empleados = Empleados.search_count([('id', '>', 3)])
empleados
empleados = Empleados.search_count([('id', '<', 3)])
empleados
empleados = Empleados.search(['|', ('departamento_id', '=', 1), ('apellido', '=', 'García')])
empleados

def dominio_empleados(departamento_id=None, apellido=None):
    filtro = []
    if departamento_id:
        filtro.append(('departamento_id', '=', departamento_id))
    if apellido:
        filtro.append(('apellido', '=', apellido))
    return env['equipo.empleados'].search(filtro)

empleados = dominio_empleados(departamento_id=1)
for empleado in empleados:
    print("nombre de empleado:", empleado.nombre)
'''



#CRUD EN SHELL

Etiqueta = env['equipo.etiqueta']
Etiqueta.create([{'name':'pequeño', 'codigo':'EQ-009', 'descripcion': 'descripcion equipos de oficina'},{'name': 'recien llegado', 'codigo':'EQ-123','descripcion':'Articulos cuya publicacion es reciente'}])
equipo.etiqueta(5, 6)

equipos = Equipo.browse(1)
equipos.write({'name':'Laptop Asus Vivobook'})
True
env.cr.commit()


Empleados.search([('departamento_id','=',1)]).write({'salario_base': 900.00})
True
env.cr.commit()

Equipo.create([
    {
    'name': 'Laptop HP TravelMate P2-1',
    'codigo': 'EQ-004',
    'categoria': 'laptop',
    'estado': 'disponible',
    'marca_id': 2,
    'prestamo_ids':[
        Command.create({
            'solicitante_id': 1,
            'fecha_prestamo': '2024-12-01',
        }),
        Command.create({
            'solicitante_id': 2,
            'fecha_prestamo': '2024-12-12',
        }),
    ]
    }
])

etiqueta_eliminar = Etiqueta.browse(5)
etiqueta_eliminar.unlink()
Etiqueta.browse(5).exists()

Equipo.search_read([('estado', '=','disponible')], ['name','codigo'])

env['equipo.prestamos.prestamo']read_group(domain=[],groupby=['estado'],aggregates={'id': 'count'},)

Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:sum'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:avg'])
Prestamo._read_group(domain=[],groupby=[],aggregates=['dias_atraso:min','dias_atraso:max'])

