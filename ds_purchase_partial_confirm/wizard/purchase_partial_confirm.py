# -*- coding: utf-8 -*-

from datetime import datetime

from odoo import models, api, fields, _
from odoo.exceptions import UserError


class PurchasePartialConfirm(models.TransientModel):
    _name = 'purchase.partial.confirm'

    order_id = fields.Many2one('purchase.order', "Purchase Order")
    partner_id = fields.Many2one('res.partner', "Partner", domain="[('supplier_rank', '>', 0)]", required=True)
    # line_ids = fields.One2many('purchase.partial.confirm.line', 'confirm_id')
    purchase_line_ids = fields.One2many('purchase.order.line', compute="_compute_purchase_lines")
    line_plines = fields.Many2many('purchase.order.line', string="Purchase Lines", domain="[('id', 'in', purchase_line_ids)]")

    @api.onchange('order_id')
    def _onchange_order_id(self):
        self.partner_id = self.order_id.partner_id

    @api.depends('order_id', 'line_plines')
    def _compute_purchase_lines(self):
        for order in self:
            if order.order_id:
                order.purchase_line_ids = order.order_id.order_line - order.line_plines
            else:
                order.purchase_line_ids = self.env['purchase.order.line'].search([('state', 'in', ['draft'])]) - order.line_plines

    def make_purchase_order(self):
        self.ensure_one()
        now = datetime.now()
        if len(self.line_plines.order_id.mapped('picking_type_id')) != 1:
            raise UserError(_("The order line is not from one warehouse, please reselect."))
        if self.line_plines.mapped('move_ids'):
            self.line_plines.filtered(lambda x: x.move_ids).write({'move_ids': False})
        if self.order_id and self.line_plines == self.order_id.order_line:
            # 已经选择了全部采购订单行，直接 confirm
            # self.order_id.button_confirm()
            new_order = self.order_id
            pass
        else:
            if self.order_id:
                 new_order = self.order_id.copy(default={'order_line': False})
            else:
                # new_order = self.line_plines[0].order_id.copy(default={'order_line': False})
                new_order = self.env['purchase.order'].create({'partner_id': self.partner_id.id,
                                                               'user_id': self._uid,
                                                               'picking_type_id': self.line_plines.mapped('picking_type_id').id,
                                                               'date_order': now})
            if self.partner_id != new_order.partner_id:
                new_order.partner_id = self.partner_id
            changed_lines = self.line_plines
            # self.order_id.write({'order_line': [(3, line.id ,0 ) for line in changed_lines]})
            ori_orders = self.line_plines.mapped('order_id')
            for order in ori_orders:
                lines = self.line_plines.filtered(lambda x: x.order_id == order)
                order._message_log(body=_("Purchase Order Line %s had been transferred to %s") %
                        (' '.join(['<li>%s</li>' % line.product_id.display_name for line in lines]), new_order.name),
                                   message_type='notification')
                if not order.order_line:
                    order.button_cancel()
                new_order._message_log(body=_("Purchase Order Line %s had been transferred from %s") %
                        (' '.join(['<li>%s</li>' % line.product_id.display_name for line in lines]), order.name),
                                   message_type='notification')
                lines.write({'order_id': new_order.id, 'move_ids': False})
                if hasattr(order, '_reset_sequence'):
                    order._reset_sequence()
            # changed_lines.write({'order_id': new_order.id, 'move_ids': False})
            if hasattr(new_order, '_reset_sequence'):
                new_order._reset_sequence()

        action = self.env.ref("purchase.purchase_rfq").read()[0]
        action["views"] = [(self.env.ref("purchase.purchase_order_form").id, "form")]
        action["res_id"] = new_order.id
        return action
