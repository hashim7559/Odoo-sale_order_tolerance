# -*- coding: utf-8 -*-
from odoo import api, fields, models
class SaleOrderLine(models.Model):
    '''
    this class used to add tolerance field into the sale order line model
    '''
    _inherit = 'sale.order.line'

    tolerance = fields.Integer(string='Tolerance' , compute='_compute_tolerance',
                               store=True, readonly=False)

    def _compute_tolerance(self):
        for record in self:
            if record.order_id.partner_id.tolerance != 0 :
                record.tolerance = record.order_id.partner_id.tolerance
            else:
                record.tolerance = 0

    def cb(self):
        print("hello")
        print(self.sale_id)


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    purchase_order_id = fields.Many2one('purchase.order',
                                        compute='_compute_purchase_order_id',
                                        store=True)

    def _compute_purchase_order_id(self):
        for record in self:
            if record.stock_reference_ids.purchase_ids:
                record.purchase_order_id=self.env['purchase.order'].browse(record.stock_reference_ids.purchase_ids.id)

    def cbc(self):
        print("hello00")
        print(self.purchase_order_id,121212121212)
        print(self.stock_reference_ids.purchase_ids)