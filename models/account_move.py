from odoo import models, fields # type: ignore
from odoo.exceptions import ValidationError , UserError # type: ignore
class AccountMove(models.Model):
    _inherit="account.move"
    
    def action_do_something(self):
        raise UserError("Button works successfully 🚀") 

