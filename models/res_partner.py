from odoo import models, fields

class ResPartner(models.Model):
	_inherit = 'res.partner'


	type_of_investment = fields.Many2one(
	'type.of.investment',
	string='Type of Investment'
	)


	zone_of_interest = fields.Many2one(
	'zone.of.interest',
	string='Zone of Interest'
	)


	investment_status = fields.Selection(
	[
	('new', 'New'),
	('active', 'Active'),
	('past', 'Past'),
	],
	string='Investment Status'
	)


	investor_profile = fields.Selection(
	[
	('corporate', 'Corporate'),
	('individual', 'Individual'),
	],
	string='Investor Profile'
	)