from odoo import api, fields, models, tools
class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        res = super().action_confirm()
        print("action confirmed")
        stock_picking = self.env["stock.picking"].search([('sale_id' ,'=', self.id)])
        print(stock_picking)
        if stock_picking:
            print("picking was created")
        return res