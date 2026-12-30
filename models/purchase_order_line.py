# -*- coding: utf-8 -*-
from odoo import fields,models
class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    tolerance = fields.Integer(string='Tolerance',compute='_compute_tolerance',
                               store=True)
    def _compute_tolerance(self):
        for record in self:
            # print(record.order_id,32434234)
            # print(record.order_id.partner_id.tolerance,2131231231232)
            record.tolerance = record.order_id.partner_id.tolerance

    def demo(self):
        for record in self:
            print('sudoooo')
            print(record.env['res.config.settings']._fields['replenish_on_order'])
            print(record.sale_order_id,record.sale_line_id)
            print(record.sale_line_id)

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    sale_order_ids = fields.Many2one(comodel_name='sale.order',compute='_compute_sale_order_ids',
                                     store=True)

    def _compute_sale_order_ids(self):
        for record in self:
            print(record)
            record.sale_order_ids = self.env['sale.order'].search([('purchase_order_id', '=', record)])

    def cbc(self):
        for record in self:
            print('sudoooo')
            # print(self.sale_order_ids)
            # print(self.sale_order_id)