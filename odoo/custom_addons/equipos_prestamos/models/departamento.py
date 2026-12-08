# models/departamento.py
from odoo import fields, models


class Departamento(models.Model):
    _name = 'equipo.departamento'
    _description = 'Departamento de la empresa'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código', required=True)
    ubicacion = fields.Char(string='Ubicación')

    empleado_ids = fields.One2many(
        comodel_name='equipo.empleados',
        inverse_name='departamento_id',
        string='Empleados asignados',
    )