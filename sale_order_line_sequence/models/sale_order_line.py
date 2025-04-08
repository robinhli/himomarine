# Copyright 2017 ForgeFlow S.L.
# Copyright 2017 Serpent Consulting Services Pvt. Ltd.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    # re-defines the field to change the default
    sequence = fields.Integer(
        help="Gives the sequence of this line when displaying the sale order.",
        default=9999,
    )

    visible_sequence = fields.Char(
        "Line Number",
        help="Displays the sequence of the line in the sale order.",
        # compute="_compute_visible_sequence",
        # store=True,
        readonly=True,
    )

    @api.depends("sequence", "order_id.order_line")
    def _compute_visible_sequence(self):
        seq_type = self.env['ir.config_parameter'].sudo().get_param('sale_order_line.sequence.config')

        if seq_type != 'by_section':
            for so in self.mapped("order_id"):
                sequence = 1
                order_lines = so.order_line.filtered(
                    lambda order_line: not order_line.display_type
                )
                n = len("%s" % len(order_lines))
                format_str = "%%0%sd" % n
                for line in sorted(order_lines, key=lambda order_line: order_line.sequence):
                    line.visible_sequence = format_str % sequence
                    sequence += 1
        else:
            for so in self.mapped("order_id"):
                sections = so.order_line.filtered(lambda order_line: order_line.display_type == 'line_section')
                n_sec = len("%s" % len(sections))
                format_sec_str = "%%0%sd" % n_sec
                section = 0
                sec_str = format_sec_str % section
                n_line = 1
                order_lines = so.order_line
                map_line = {}
                for line in sorted(order_lines, key=lambda order_line: order_line.sequence):
                    if line.display_type == 'line_section':
                        format_line_str = "%%0%sd" % len("%s" % n_line)
                        for ln in map_line:
                            ln.visible_sequence = sec_str + '.' + format_line_str % map_line[ln]
                        map_line = {}
                        section += 1
                        sec_str = format_sec_str % section
                        line.visible_sequence = sec_str
                        n_line = 1
                    else:
                        map_line[line] = n_line
                        n_line += 1
                format_line_str = "%%0%sd" % len("%s" % n_line)
                for ln in map_line:
                    ln.visible_sequence = sec_str + '.' + format_line_str % map_line[ln]
