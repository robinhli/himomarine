# -*- coding: utf-8 -*-

from odoo import api, fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    harbor_id = fields.Many2one(related="sale_id.harbor_id")
    dock_id = fields.Many2one(related="sale_id.dock_id")
    vessel_id = fields.Many2one(related="sale_id.vessel_id")
