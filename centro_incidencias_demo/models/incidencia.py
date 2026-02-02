from odoo import models, fields

class CentroIncidencia(models.Model):
    _name = 'centro.incidencia'
    _description = 'Incidencia interna (demo)'

    name = fields.Char(string='Titulo', required=True)
    description = fields.Text(string='Descripción')
    date = fields.Datetime(string='Fecha', default=fields.Datetime.now)
    state = fields.Selection([
        ('open', 'Abierta'),
        ('in_progress', 'En proceso'),
        ('closed', 'Cerrada')
    ], string='Estado', default='open')