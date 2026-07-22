from odoo import fields, models


class StockRule(models.Model):
    _inherit = 'stock.rule'

    def _get_stock_move_values(self, product_id, product_qty, product_uom, location_id, name, origin, company_id, values):
        res = super(StockRule, self)._get_stock_move_values(product_id, product_qty, product_uom, location_id, name, origin, company_id, values)
        res['circum'] = values.get('circum')
        res['length'] = values.get('length')
        res['tmm'] = values.get('tmm')
        return res
