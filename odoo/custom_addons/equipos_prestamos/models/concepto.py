# models/concepto.py
from odoo import fields, models


class ConceptoSalarial(models.Model):
    _name = 'equipo.concepto'
    _description = 'Concepto salarial'

    name = fields.Char(string='Nombre', required=True)
    tipo = fields.Selection([
        ('ingreso', 'Ingreso'),
        ('descuento', 'Descuento'),
    ], string='Tipo', required=True, default='ingreso')
    monto_fijo = fields.Float(string='Monto fijo', digits=(10, 2), required=True)
    es_recurrente = fields.Boolean(string='Es recurrente', default=True)