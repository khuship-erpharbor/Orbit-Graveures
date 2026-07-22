from odoo import api, fields, models


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    circum = fields.Float(string = "Circum")
    length = fields.Float(string = "Length")
    tmm = fields.Float(string = "TMM")

    @api.model
    def _prepare_purchase_order_line_from_procurement(self, product_id, product_qty, product_uom, 
        location_dest_id, name, origin, company_id, values, po):
        res = super()._prepare_purchase_order_line_from_procurement(product_id=product_id, product_qty=product_qty,  
            product_uom=product_uom, location_dest_id=location_dest_id, 
            name=name, origin=origin, company_id=company_id, values=values, po=po)
        sol = self.env['sale.order.line'].browse(values.get('sale_line_id'))
        if sol:
            res['circum'] = sol.circum
            res['length'] = sol.length
            res['tmm'] = sol.tmm
        return res 
