from odoo import models, fields # type: ignore

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    property_id = fields.Many2one('property', string='Property')

    def action_confirm(self):
        res = super(SaleOrder,self).action_confirm()
        print("**************inside confirm method (logic added)**************")
        return res
