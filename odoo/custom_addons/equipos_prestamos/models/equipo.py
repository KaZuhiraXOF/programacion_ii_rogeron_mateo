# models/equipo.py
from odoo import fields, models


class Equipo(models.Model):
    _name = 'equipo.prestamos.equipo'
    _description = 'Equipo disponible para préstamo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de inventario')
    categoria = fields.Selection([
        ('laptop', 'Laptop'),
        ('proyector', 'Proyector'),
        ('camara', 'Cámara'),
        ('impresora','Impresora'),
        ('otro', 'Otro'),
    ], string='Categoría')

    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('prestado', 'Prestado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')

    # models/equipo.py — agregar dentro de la clase Equipo existente
    prestamo_ids = fields.One2many(
        comodel_name='equipo.prestamos.prestamo',
        inverse_name='equipo_id',
        string='Historial de préstamos',
    ) 

    etiqueta_ids = fields.Many2many(
        comodel_name='equipo.etiqueta',
        relation='equipo_prestamos_equipo_etiqueta_rel',
        column1='equipo_id',
        column2='etiqueta_id',
        string='Etiquetas',
    )

    marca_id = fields.Many2one(
            comodel_name='equipo.marcas',
            string='Marca',
            ondelete='restrict',
            index=True,
        )