from odoo import api, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def action_confirm(self):
        for order in self:
            if order.amount_total < 500000:
                raise UserError("Minimal Order value adalah 500.000 ")
        return super().action_confirm()
