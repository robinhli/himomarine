# Copyright 2017 ForgeFlow S.L.
# Copyright 2017 Serpent Consulting Services Pvt. Ltd.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    @api.model_create_multi
    def create(self, vals_list):
        res = super(SaleOrder, self).create(vals_list)
        res.line_sequence()
        return res

    def write(self, vals):
        """Override the write method to update the sequence of sale order lines
        when the sale order is updated.
        """
        res = super(SaleOrder, self).write(vals)
        if "order_line" in vals:
            self.line_sequence()
            # seq_type = self.env['ir.config_parameter'].sudo().get_param('sale_order_line.sequence.config')
            #
            # if seq_type != 'by_section':
            #     for so in self:
            #         sequence = 1
            #         order_lines = so.order_line.filtered(
            #             lambda order_line: not order_line.display_type
            #         )
            #         n = len("%s" % len(order_lines))
            #         format_str = "%%0%sd" % n
            #         for line in sorted(order_lines, key=lambda order_line: order_line.sequence):
            #             line.visible_sequence = format_str % sequence
            #             sequence += 1
            # else:
            #     for so in self:
            #         sections = so.order_line.filtered(lambda order_line: order_line.display_type == 'line_section')
            #         n_sec = len("%s" % len(sections))
            #         format_sec_str = "%%0%sd" % n_sec
            #         section = 0
            #         sec_str = format_sec_str % section
            #         n_line = 1
            #         order_lines = so.order_line
            #         map_line = {}
            #         for line in sorted(order_lines, key=lambda order_line: order_line.sequence):
            #             if line.display_type == 'line_section':
            #                 format_line_str = "%%0%sd" % len("%s" % n_line)
            #                 for ln in map_line:
            #                     ln.visible_sequence = sec_str + '.' + format_line_str % map_line[ln]
            #                 map_line = {}
            #                 section += 1
            #                 sec_str = format_sec_str % section
            #                 line.visible_sequence = sec_str
            #                 n_line = 1
            #             else:
            #                 map_line[line] = n_line
            #                 n_line += 1
            #         format_line_str = "%%0%sd" % len("%s" % n_line)
            #         for ln in map_line:
            #             ln.visible_sequence = sec_str + '.' + format_line_str % map_line[ln]
        return res

    def line_sequence(self):
        seq_type = self.env['ir.config_parameter'].sudo().get_param('sale_order_line.sequence.config')

        if seq_type != 'by_section':
            for so in self:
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
            for so in self:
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


    @api.depends("order_line")
    def _compute_max_line_sequence(self):
        """Allow to know the highest sequence entered in sale order lines.
        Then we add 1 to this value for the next sequence.
        This value is given to the context of the o2m field in the view.
        So when we create new sale order lines, the sequence is automatically
        added as :  max_sequence + 1
        """
        for sale in self:
            sale.max_line_sequence = max(sale.mapped("order_line.sequence") or [0]) + 1

    max_line_sequence = fields.Integer(
        string="Max sequence in lines", compute="_compute_max_line_sequence", store=True
    )
