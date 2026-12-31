# -*- coding: utf-8 -*-
from odoo import fields, models, api
class StockMove(models.Model):
    '''
    this class used to add tolerance field into the stock.move model
    '''
    _inherit = 'stock.move'

    tolerance = fields.Integer(string='Tolerance' ,compute='_compute_tolerance',
                               store=True)


    @api.depends('picking_id')
    def _compute_tolerance(self):
        for record in self:
            print("helloo")
            sale_order = self.picking_id.sale_id
            sale_order_line = sale_order.order_line
            for order_line in sale_order_line:
                if order_line.product_id.id == record.product_id.id:
                    record.tolerance = order_line.tolerance
            purchase_order = self.picking_id.purchase_id
            purchase_order_line = purchase_order.order_line
            for order_line in purchase_order_line:
                if order_line.product_id.id == record.product_id.id:
                    if not record.tolerance:
                        record.tolerance = order_line.tolerance
