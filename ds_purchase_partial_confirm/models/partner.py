# -*- coding: utf-8 -*-

from odoo import api, fields, models


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    num_lines = fields.Integer("Number of Lines", compute="_compute_num_lines")

    @api.depends('order_line')
    def _compute_num_lines(self):
        for order in self:
            order.num_lines = len(order.order_line)
