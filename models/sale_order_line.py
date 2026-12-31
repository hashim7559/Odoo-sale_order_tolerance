# -*- coding: utf-8 -*-
from odoo import fields, models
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



class SaleOrder(models.Model):
    '''
    this class used to inherit the sale order model to add purchase order line
    related field and also used to inherit the action confirm button
    '''
    _inherit = 'sale.order'

    purchase_order_id = fields.Many2one('purchase.order')

    def action_confirm(self):
        '''
        this method in used to inherit the action confirm button default flow
        and add one more condition browse the purchase order line with using
        stock_reference_ids.purchase_ids .
        '''
        res = super().action_confirm()
        for record in self:
            if record.stock_reference_ids.purchase_ids:
                record.purchase_order_id = self.env['purchase.order'].browse(
                    record.stock_reference_ids.purchase_ids.id)
        return res
