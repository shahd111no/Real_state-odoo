from odoo import api,fields,models,tools

class PropertyHistory(models.Model):
    _name='property.history'
    _description='Property History'

    user_id=fields.Many2one('res.users')
    property_id=fields.Many2one('proprety')
    old_state = fields.Char()
    new_state = fields.Char()
    reason = fields.Char()