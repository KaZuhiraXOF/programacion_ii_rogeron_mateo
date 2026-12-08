# models/empleados.py
from odoo import fields, models


class Empleado(models.Model):
    _name = 'equipo.empleados'
    _description = 'Empleados de nomina'
    _rec_name = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    apellido = fields.Char(string='Apellido', required=True)
    correo = fields.Char(string='Correo electrónico', required=True)
    cedula = fields.Char(string='Cédula', required=True)
    salario_base = fields.Float(string='Salario base', digits=(10, 2), required=True)

    departamento_id = fields.Many2one(
        comodel_name='equipo.departamento',
        string='Departamento',
        ondelete='restrict',
    )

    concepto_ids = fields.Many2many(
        comodel_name='equipo.concepto',
        relation='equipo_empleado_concepto_rel',
        column1='empleado_id',
        column2='concepto_id',
        string='Conceptos salariales',
    )