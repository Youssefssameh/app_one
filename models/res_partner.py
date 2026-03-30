from odoo import models, fields # type: ignore


class ResPartner(models.Model):
    _inherit = 'res.partner'
    
    #adding a new field to res.partner model
    price = fields.Float(string='Price')



