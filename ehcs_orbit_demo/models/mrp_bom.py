# Part of Odoo. See LICENSE file for full copyright and licensing details.
from odoo import fields, models


class MrpBom(models.Model):
    _inherit = 'mrp.bom'

    job_type = fields.Selection([
        ('re-engraving correction','Re-Engraving Correction'),
        ('dcrc','DCRC'),
        ('fabrication','Fabrication'),
        ('engraving copper cylinder','Engraving Copper Cylinder'),
        ('stock','Stock'),
        ('supplied','Supplied'),
        ('FabricationSupplied','Fabrication + Supplied'),
        ('reeengraving','Re-Engraving as it is')],string = "Job Type")
