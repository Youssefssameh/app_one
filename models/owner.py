from odoo import models, fields # type: ignore

class Owner(models.Model):
    _name = 'owner'
    _description = 'Property Owner'

    name = fields.Char(string='Name', required=True)
    phone = fields.Char(string='Phone Number')
    address = fields.Text(string='Address')

    property_ids = fields.One2many('property', 'owner_id', string='Properties Owned')