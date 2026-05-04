from odoo import models,fields,api

class SaleOrderInherit(models.Model):
    _inherit='sale.order'

    proprety_id=fields.Many2one('proprety')

    def action_confirm(self):
        res=super(SaleOrderInherit,self).action_confirm()
        print("in confirm action")
        return res
