from odoo import api, fields, models


class StockPicking(models.Model):
    _inherit = 'stock.move'

    circum = fields.Float(string = "Circum")
    length = fields.Float(string = "Length")
    tmm = fields.Float(string = "TMM")
