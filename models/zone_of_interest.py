from odoo import models, fields

class ZoneOfInterest(models.Model):
	_name = 'zone.of.interest'
	_description = 'Zone of Interest'


	name = fields.Char(string='Name', required=True)