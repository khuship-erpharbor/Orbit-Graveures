from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    circum = fields.Float(string = "Circum")
    length = fields.Float(string = "Length")
    tmm = fields.Float(compute = "_compute_tmm_value", string = "TMM")

    def _compute_tmm_value(self):
    	for rec in self:
    		rec.tmm = (rec.circum * rec.length)/1000

    def _prepare_procurement_values(self):
        val = super(SaleOrderLine, self)._prepare_procurement_values()
        val["circum"] = self.circum
        val["length"] = self.length
        val["tmm"] = self.tmm
        return val
