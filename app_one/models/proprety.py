from odoo import models, fields ,api
from odoo.exceptions import ValidationError


class Proprety(models.Model):
    _name = 'proprety'
    _inherit = ['mail.thread','mail.activity.mixin']




    name = fields.Char(required=1 ,default="new",size=20)
    ref = fields.Char(default="new",readonly=1)
    id1 = fields.Integer()
    z= fields.Boolean(groups="app_one.property_manager_group")
    active= fields.Boolean(default="False")
    d=fields.Date()
    bedrooms=fields.Integer()
    dt= fields.Datetime(string="Date Availability",tracking=True)
    sel = fields.Selection([
        ('active','Active'),
        ('inactive','Inactive'),
        ('closed','Closed')
    ])
    expected_selling_data = fields.Date(tracking=True)
    is_late = fields.Boolean(default=False)
    line_ids=fields.One2many('proprety.line','property_id')
    owner_id = fields.Many2one('owner')
    tag_ids = fields.Many2many('tag')
    owner_address =fields.Char(related='owner_id.add', readonly=0)
    _sql_constraints = [
        ('unique', 'unique(name)', 'this name is exist')
    ]

    def action_active(self):
        for rec in self:
            rec.create_history_record(rec.sel,'active',"")
            rec.sel ="active"

    def action_inactive(self):
        for rec in self:
            rec.create_history_record(rec.sel, 'inactive',"")
            rec.sel ="inactive"


    @api.constrains('id1')
    def _check_id1(self):
        for rec in self:
            if rec.id1 == 0:
                raise ValidationError("The proprety id is 0")



    @api.model_create_multi
    def create(self,vals):
        res = super(Proprety,self).create(vals)
        print("in create")
        return res

    # @api.model
    # def _search(self,domain,offset=0,limit=None,order=None):
    #     res = super(Proprety,self)._search(domain,offset=0,limit=None,order=None)
    #     print("in search read")
    #     return res

    def write(self,vals):
        res = super(Proprety,self).write(vals)
        print("inside update")
        return res

    def unlink(self):
        res = super(Proprety,self).unlink()
        print("inside delete")
        return res


    def action_closed(self):
        for rec in self:
            rec.create_history_record(rec.sel,'closed')
            rec.sel ='closed'

    def check_expected_selling_data(self):
        property_ids = self.search([])
        for rec in property_ids:
            if(rec.expected_selling_data and  rec.expected_selling_data < fields.Date.today()):
                rec.is_late = True


    @api.model
    def create(self,vals):
        res = super(Proprety,self).create(vals)
        if res.ref=='new':
            res.ref=self.env['ir.sequence'].next_by_code('property_sequence')
        return res


    def action_open_related_owner(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.owner_action')
        view_id = self.env.ref('app_one.owner_view_form').id
        action['res_id']=self.owner_id.id
        action['views'] = [[view_id,'form']]
        return action

    def create_history_record(self,new_state,old_state,reason):
        for rec in self:
            rec.env['property.history'].create({
                'user_id': rec.env.uid,
                'property_id': rec.id,
                'old_state': old_state,
                'new_state': new_state,
                'reason': reason or "",
            })

    def action_open_change_state_wizard(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.change_state_wizard_action')
        action['context'] = {'default_property_id': self.id}
        return action








class PropertyLine(models.Model):
    _name = 'proprety.line'


    area = fields.Float()
    description = fields.Char()
    property_id = fields.Many2one('proprety')