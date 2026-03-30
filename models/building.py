from odoo import models, fields # type: ignore

class Building(models.Model):
    _name = 'building'
    _description = 'Building'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'code'

    no=fields.Integer(string='Building No')
    code=fields.Char(string='Building Code')
    description=fields.Text(string='Description')
    name = fields.Char(string='Building Name')
    active = fields.Boolean(string='Active',default=True)