# -*- coding: utf-8 -*-

from odoo import api, fields, models


class Harbor(models.Model):
    _name = "harbor.harbor"
    _description = "Harbor"

    name = fields.Char(string="Name", required=True)
    code = fields.Char(string="Code", required=True)
    country_id = fields.Many2one("res.country", string="Country", required=True)

    _sql_constraints = [("unique_name", "unique(name)", "Harbor name must be unique."),
                        ("unique_code", "unique(code)", "Harbor code must be unique.")]
