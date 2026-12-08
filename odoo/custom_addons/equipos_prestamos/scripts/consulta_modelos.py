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

#ordenar por un campo especifico
equipos.sorted('name', reverse=True) 
equipos.sorted(key =lambda e: (e.categoria, e.name)) 

'''
a = Equipo.browse([1,2,3])
>>> b = Equipo.browse([2,3])
>>> a | b
equipo.prestamos.equipo(1, 2, 3)
>>> a & b
equipo.prestamos.equipo(2, 3)
>>> a - b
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



