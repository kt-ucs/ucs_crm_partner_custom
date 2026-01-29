from odoo import models, fields

class TypeOfInvestment(models.Model):
	_name = 'type.of.investment'
	_description = 'Type of Investment'


	name = fields.Char(string='Name', required=True)