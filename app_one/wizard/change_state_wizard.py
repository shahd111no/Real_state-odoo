from odoo import api, fields, models

class ChangeState(models.TransientModel):
    _name = 'change.state'
    _description = 'Change State'

    property_id = fields.Many2one('proprety')
    state = fields.Selection([
        ('active', 'Active'),
        ('inactive', 'Inactive'),
    ],default="active")
    reason = fields.Char()

    def action_confirm(self):
        if self.property_id.sel == "closed":
            self.property_id.sel = self.state
            self.property_id.create_history_record(self.state,'closed',self.reason)

