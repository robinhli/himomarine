# -*- coding: utf-8 -*-

from odoo import api, fields, models


class Vessel(models.Model):
    _name = "vessel.vessel"
    _description = "Vessel"

    name = fields.Char(string="Name", required=True)
    code = fields.Char(string="Code")
    partner_id = fields.Many2one("res.partner", string="Owner", required=True)

    @api.constrains("partner_id", "name")
    def _check_unique_vessel(self):
        for record in self:
            if self.search_count([("partner_id", "=", record.partner_id.id), ("name", "=", record.name)]) > 1:
                raise models.ValidationError("Vessel name must be unique per owner.")
