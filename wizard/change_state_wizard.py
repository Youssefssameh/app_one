from odoo import models, fields

class ChangeStateWizard(models.TransientModel):
    _name = 'change.state'
    _description = 'Wizard to Change State'

    property_id=fields.Many2one('property', string='Property')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending')
    ],default='draft', string='State')
    reason = fields.Char(string='Reason')

    def action_confirm(self):
        self.property_id.state = self.state
        #create history record
        self.property_id.create_history_record('closed', self.state, self.reason)

