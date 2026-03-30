from odoo import models, fields # type: ignore

class Tag(models.Model):
    _name = 'tag'
    _description = 'Property Tag'

    name = fields.Char(string='Tag Name', required=True)
    