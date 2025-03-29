# -*- coding: utf-8 -*-

from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    harbor_id = fields.Many2one("harbor.harbor", string="Harbor", readonly=True,
                                states={'draft': [('readonly', False)], 'sent': [('readonly', False)]})
    dock_id = fields.Many2one("dock.dock", string="Dock", domain="[('harbor_id', '=', harbor_id)]", readonly=True,
                              states={'draft': [('readonly', False)], 'sent': [('readonly', False)]})
    vessel_id = fields.Many2one("vessel.vessel", string="Vessel", domain="[('partner_id', '=', partner_id)]",
                                readonly=True, states={'draft': [('readonly', False)], 'sent': [('readonly', False)]})

    @api.onchange("harbor_id", "dock_id", "vessel_id")
    def _onchange_harbor_dock_vessel(self):
        if self.harbor_id or self.vessel_id:
            self.incoterm_location = "%s, %s, %s" % (self.harbor_id.name, self.dock_id.name, self.vessel_id.name)
