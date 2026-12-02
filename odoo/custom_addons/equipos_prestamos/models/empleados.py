# models/empleado.py
from odoo import fields, models


class Empleado(models.Model):
    _name = 'equipo.empleados'
    _description = 'Empleados de nomina'

    nombre = fields.Char(string='Nombre', required=True)
    apellido = fields.Char(string='Apellido', required=True)
    correo = fields.Char(string='Correo electrónico', required=True)
    cedula = fields.Char(string='Cédula', required=True)
    salario_base = fields.Float(string='Salario base', required=True)