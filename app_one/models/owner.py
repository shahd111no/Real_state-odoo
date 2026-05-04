from odoo import models,fields,api

class Owner(models.Model):
    _name = 'owner'

    name = fields.Char()
    phone = fields.Char()
    add = fields.Char()
    proprety_ids= fields.One2many('proprety','owner_id')
