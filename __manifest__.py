# -*- coding: utf-8 -*-
{
    'name': 'Sale Order Tolerance',
    'depends': ['base','contacts','sale'],
    'data':
        [
            'views/res_partner_views.xml',
            'views/sale_order_views.xml',
            'views/stock_picking_views.xml',
            'wizard/stock_picking_view.xml',
            'security/ir.access.csv',
            'views/purchase_order_views.xml',
        ]

}
