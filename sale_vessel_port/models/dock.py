# -*- coding: utf-8 -*-

from odoo import api, fields, models


class Dock(models.Model):
    _name = "dock.dock"
    _description = "Dock"

    name = fields.Char(string="Name", required=True)
    code = fields.Char(string="Code")
    harbor_id = fields.Many2one("harbor.harbor", string="Harbor", required=True)

    @api.constrains("harbor_id", "name")
    def _check_unique_dock(self):
        for record in self:
            if self.search_count([("harbor_id", "=", record.harbor_id.id), ("name", "=", record.name)]) > 1:
                raise models.ValidationError("Dock name must be unique per harbor.")
