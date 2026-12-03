# models/etiqueta.py
from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo.etiqueta'
    _description = 'Etiqueta'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Etiqueta')
    descripcion = fields.Text(string='Descripción')