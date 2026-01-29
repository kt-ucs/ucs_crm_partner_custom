from odoo import models, fields

class CrmLead(models.Model):
	_inherit = 'crm.lead'


	type_of_investment = fields.Many2one(
	related='partner_id.type_of_investment',
	string='Type of Investment',
	store=True,
	readonly=False
	)


	zone_of_interest = fields.Many2one(
	related='partner_id.zone_of_interest',
	string='Zone of Interest',
	store=True,

	)


	investment_status = fields.Selection(
	related='partner_id.investment_status',
	string='Investment Status',
	store=True,

	)


	investor_profile = fields.Selection(
	related='partner_id.investor_profile',
	string='Investor Profile',
	store=True,
	)