# -*- coding: utf-8 -*-
{
    'name': 'EHCS Orbit Graweurs Demo',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Purchase',
    'author': "ERP Harbor Consulting Services",
    'website': 'https://www.erpharbor.com',
    'depends': ['sale_mrp', 'purchase_stock', 'sale_purchase'],
    'data': [
        'views/sale_order_views.xml',
        'views/mrp_bom_views.xml',
        'views/mrp_production_views.xml',
        'views/purchase_order_views.xml',
        'views/stock_picking_views.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
