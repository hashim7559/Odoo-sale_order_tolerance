# -*- coding: utf-8 -*-
from odoo import fields,models,api
class PurchaseOrderLine(models.Model):
    '''
    this class used to inherit purchase order line model to add the tolerance
    fields it will computed based on sale order line tolerance.
    '''
    _inherit = 'purchase.order.line'

    tolerance = fields.Integer(string='Tolerance',compute='_compute_tolerance',
                               store=True)
    demand = fields.Integer()
    @api.depends('order_id')
    def _compute_tolerance(self):
        for record in self:
            sale_order= record.order_id.sale_order_id
            sale_order_line = sale_order.order_line
            for order_line in sale_order_line:
                if order_line.product_id.id == record.product_id.id:
                    record.tolerance = order_line.tolerance
                    record.demand = order_line.product_uom_qty


class PurchaseOrder(models.Model):
    '''
    this class used to inherit purchase order model to add the sale order
    related field and also inherit button confirm.
    '''
    _inherit = 'purchase.order'

    sale_order_id = fields.Many2one(comodel_name='sale.order',
                                    compute='_compute_sale_order_id')

    @api.depends('order_line')
    def _compute_sale_order_id(self):
        for record in self:
            record.sale_order_id  = self.env['sale.order'].search(
                [('purchase_order_id', 'in', record)])


    def button_confirm(self):
        '''
        this function helps to check wether the between the tolerance if not in
        between raise the wizard else not.
        '''
        if not self.env.context.get('from_wizard'):
            count = 0

            for record in self.order_line:
                if record.tolerance:
                    supply = record.product_qty
                    demand = record.demand
                    tolerance = record.tolerance
                    highest = int(demand + tolerance)
                    lowest = int(demand - tolerance)
                    if supply not in range(lowest, highest):
                        return {
                            'type': 'ir.actions.act_window',
                            'name': 'purchase validation',
                            'res_model': 'wizard.stock.picking',
                            'view_mode': 'form',
                            'target': 'new',
                            'context': {
                                'default_purchase_order_id': self.id,
                                'default_source':'purchase',
                            }
                        }
                    else:
                        count +=1
                else:
                    return super().button_confirm()

            if count == len(self.order_line):
                return super().button_confirm()
        else:
            return super().button_confirm()
