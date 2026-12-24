from odoo import fields, models, api
class StockMove(models.Model):
    _inherit = 'stock.move'

    tolerance = fields.Integer(string='Tolerance' ,related='sale_order_line_id.tolerance',
                               store=True)
    sale_order_line_id = fields.Many2one('sale.order.line',compute='_compute_order_line_id', store=True)

    @api.depends('picking_id')
    def _compute_order_line_id(self):
        # self.sale_order_line_id = False
        print("dddd", self.picking_id.sale_id)
        sale_order= self.picking_id.sale_id
        sale_order_line = sale_order.order_line
        for order_line in sale_order_line:
            print(3434,order_line.product_id.id)
            print(1111,self.product_id)
            # if order_line.product_id.id == self.product_id.id:
            #     self.sale_order_line_id = order_line.id

    def _compute_tolerance(self):
        self.tolerance = self.picking_id.id
        print(12345678)

    @api.onchange('picking_id')
    def _onchange_picking_id(self):
        print(12345678,"Heloo")