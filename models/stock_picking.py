# -*- coding: utf-8 -*-
from odoo import  models
class StockPicking(models.Model):
    '''this function used to inherit the stock picking model'''
    _inherit = 'stock.picking'

    def button_validate(self):
        '''this function used to add extra info to the button validation'''

        if not self.env.context.get('from_wizard'):
            count = 0
            for record in self.move_ids:
                if record.tolerance:
                    demand = record.product_uom_qty
                    supply = record.quantity
                    highest = int(demand + record.tolerance)
                    lowest = int(demand - record.tolerance)
                    if supply not in range(lowest, highest):
                        result ={
                            'type': 'ir.actions.act_window',
                            'name': 'validation',
                            'res_model': 'wizard.stock.picking',
                            'view_mode': 'form',
                            'target': 'new',
                            'context': {
                                'default_stock_picking_id': self.id,
                                'default_source':'delivery'
                            },
                        }
                        return result
                    else:
                        count += 1
                else:
                    return super().button_validate()
            if count:
                if len(self.move_ids) == count:
                    return super().button_validate()
        else:
            return super().button_validate()
