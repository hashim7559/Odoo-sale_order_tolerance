from odoo import api, fields, models
class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    tolerance = fields.Integer(string='Tolerance' , compute='_compute_tolerance',
                               store=True, readonly=False)

    def _compute_tolerance(self):
        if self.order_id.partner_id.tolerance != 0 :
            self.tolerance = self.order_id.partner_id.tolerance
        else:
            self.tolerance = 0