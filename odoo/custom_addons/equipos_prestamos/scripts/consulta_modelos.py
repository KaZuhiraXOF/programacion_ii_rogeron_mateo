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