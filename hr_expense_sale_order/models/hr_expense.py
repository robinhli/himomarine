# -*- coding: utf-8 -*-

from odoo import api, fields, models


class HrExpense(models.Model):
    _inherit = "hr.expense"

    sale_order_id_for_cost = fields.Many2one("sale.order", string="Cost TO")

