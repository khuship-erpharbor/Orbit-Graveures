from odoo import fields, models


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    circum = fields.Float(string = "Circum", related='sale_line_id.circum', store=True)
    length = fields.Float(string = "Length", related='sale_line_id.length', store=True)
    tmm = fields.Float(string = "TMM", related='sale_line_id.tmm', store=True)
