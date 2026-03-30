from odoo import models, fields , api # type: ignore
from odoo.exceptions import ValidationError , UserError # type: ignore


class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    
    ref = fields.Char(default='New',readonly=True)
    name = fields.Char(string='Name', required=True , default="New Property",size=30)
    description = fields.Text(string='Description',tracking=True)
    postcode = fields.Char(string='Postcode', required=True)
    date_availability = fields.Date(string='Available From',tracking=True, default=fields.Date.today)
    expected_selling_date = fields.Date(string='Expected Selling Date')
    is_late= fields.Boolean(string='Is Late')
    expected_price = fields.Float(string='Expected Price',digits=(0,2))
    selling_price = fields.Float(string='Selling Price', required=True,tracking=True,digits=(0,2), default=0.0)
    diff=fields.Float(string='Price Difference', compute='_compute_price_diff')
    bedrooms = fields.Integer(string='Bedrooms', default=0)
    living_area = fields.Integer(string='Living Area (sqm)')
    facades = fields.Integer(string='Facades')
    garage = fields.Boolean(string='Garage', default=False)
    garden = fields.Boolean(string='Garden', default=False)
    garden_area = fields.Integer(string='Garden Area (sqm)')
    garden_orientation = fields.Selection(
        selection=[
            ('north', 'North'),
            ('south', 'South'),
            ('east', 'East'),
            ('west', 'West')
        ],default='north',
        string='Garden Orientation'
    )
    
    owner_id = fields.Many2one('owner', string='Owner')
    tag_ids = fields.Many2many('tag', string='Tags')
    owner_address = fields.Text(related='owner_id.address', string='Owner Address', readonly=False,store=True)
    owner_phone = fields.Char(related='owner_id.phone', string='Owner Phone', readonly=False,store=True)

    state= fields.Selection(
        selection=[
            ('draft','Draft'),
            ('pending','Pending'),
            ('sold','Sold'),
            ('closed','Closed')
        ],default='draft',
        string='Status'
    )

    line_ids = fields.One2many('property.line', 'property_id', string='Property Lines')
    active = fields.Boolean(string='Active',default=True)

    #stongest validation layer > constraint to ensure unique property names
    _sql_constraints = [
        ('unique_name', 'unique("name")', 'This name is already used for another property.')
    ]

    @api.constrains('bedrooms')
    def _check_bedrooms(self):
        for record in self:
            if not record.bedrooms or record.bedrooms <= 0:  
                raise ValidationError("A property must have at least one bedroom.")
    
    @api.constrains('selling_price')
    def _check_price(self):
        for record in self:
            if record.selling_price <= 0:  
                raise ValidationError("The selling price must be provided and greater than zero.")
    

    @api.depends('expected_price','selling_price')
    def _compute_price_diff(self):
        print("********** Computing price difference. **************")
        for record in self:
            record.diff =  record.selling_price - record.expected_price 
    
    @api.onchange('expected_price')
    def _onchange_expected_price(self):
        for record in self:
            print("********** (on change) Expected price changed. **************")
            if record.expected_price < 0:
                return {
                    'warning': {
                        'title': "Invalid Expected Price",
                        'message': "The expected price cannot be negative.",
                    },
                }

    
    def action_set_to_draft(self):
        for record in self:
            print("********** Setting property to Draft state. **************")
            record.create_history_record(record.state, 'draft')
            record.state = 'draft'

    def action_set_to_pending(self):
        for record in self:
            print("********** Setting property to Pending state. **************")
            record.create_history_record(record.state, 'pending')
            record.state = 'pending'

    def action_set_to_sold(self):
        for record in self:
            print("********** Setting property to Sold state. **************")
            record.create_history_record(record.state, 'sold')
            record.state = 'sold'
    
    def action_set_to_closed(self):
        for record in self:
            print("********** Setting property to Closed state. **************")
            record.create_history_record(record.state, 'closed')
            record.state = 'closed'

    def check_expected_selling_date(self):
        print("********** Checking for late properties. **************")
        property_id=self.search([])
        for rec in property_id:
            if rec.expected_selling_date and rec.expected_selling_date < fields.Date.today() and rec.state !='sold':
                rec.is_late=True
            else:
                rec.is_late=False

    #knowing about env object 
    def action(self):
        print('----------------------------------------')
        # [('name','=','villa zayed')]
        print(self.env['property'].search([('name','=','villa zayed')]))
        print('----------------------------------------')

    #method to create history records
    def create_history_record(self,old_state,new_state,reason=""):
        for rec in self:
            rec.env['property.history'].create({
                'user_id': rec.env.user.id,
                'property_id': rec.id,
                'old_state': old_state,
                'new_state': new_state,
                'reason': reason ,
            })


    def action_open_change_state_wizard(self):
        self.ensure_one()
        if self.state != 'closed':
            raise UserError("Only closed properties can change state via the wizard.")

        action = self.env['ir.actions.actions']._for_xml_id(
            'app_one.change_state_wizard_action'
        )
        action['context'] = dict(self.env.context, default_property_id=self.id)
        return action
    
    def action_open_related_owner(self):
        action=self.env['ir.actions.actions']._for_xml_id('app_one.action_owner')
        view_id=self.env.ref('app_one.owner_view_form').id
        action['res_id']=self.owner_id.id
        action['views']=[[view_id,'form']]
        return action

    @api.model_create_multi
    #CRUD OVERRIDE EXAMPLE
    def create(self,vals):
        res = super(Property,self).create(vals)
        if res.ref == 'New':
            seq = self.env['ir.sequence'].next_by_code('property_seq') or 'New'
            res.ref = seq
        #logic after creation
        print(f"************** Property created with ID: {res.ref} and Name: {res.name} **************")
        return res
    
    def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
        print("********** Custom search logic executed. **************")
        return super(Property, self)._search(
            domain, 
            offset=offset, 
            limit=limit, 
            order=order, 
            access_rights_uid=access_rights_uid
        )

    def write(self, vals):
        res = super(Property, self).write(vals)
        print("********** Custom write logic executed. **************")
        return res
    
    def unlink(self):
        res = super(Property, self).unlink()
        print("********** Custom unlink logic executed. **************")
        return res
    

#property line model
class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'

    property_id = fields.Many2one('property', string='Property')
    area=fields.Float(string='Area (sqm)')
    description=fields.Text(string='Description')