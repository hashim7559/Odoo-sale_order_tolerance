# -*- coding: utf-8 -*-
from odoo import fields,models
class StockPicking(models.TransientModel):
    '''this class used to the wizard to choose it wan be approved or reject.'''
    _name = 'wizard.stock.picking'

    stock_picking_id = fields.Many2one('stock.picking')
    purchase_order_id = fields.Many2one('purchase.order')
    source = fields.Char(string='Source')

    def confirm(self):
        '''
            this function used to add reject button to the wizard to reject
            the order. it calls the button_validate function.with_context
        '''
        print('confirmed')
        print(self.source)
        if self.source == 'delivery':
            return self.stock_picking_id.with_context(from_wizard=True).button_validate()
        elif self.source == 'purchase':
            return self.purchase_order_id.with_context(from_wizard=True).button_confirm()


    def reject(self):
        '''
        this function used to add reject button to the wizard to reject the order.
        '''
        print('rejected')
        return 0
