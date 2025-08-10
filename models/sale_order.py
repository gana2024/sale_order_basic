# -*- coding: utf-8 -*-

##############################################################################
#    Copyright (c) 2021 CODOOS SRL. (http://codoos.com)
#    Maintainer: Eng.Ramadan Khalil (<rkhalil1990@gmail.com>)
#    It is forbidden to publish, distribute, sublicense, or sell copies
#    of the Software or modified copies of the Software.
##############################################################################

from odoo import api, fields, models, _
from odoo.exceptions import ValidationError, UserError
from datetime import datetime, date
from datetime import date, timedelta


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    approval_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], default='draft', string="Approval Status", tracking=True , readonly=True)

    priority = fields.Selection([
        ('0', 'Low  🟢'),
        ('1', 'Normal  🟡'),
        ('2', 'High  🔴'),
    ], string="Priority" ,readonly=True , compute="_compute_priority")

    delivery_date = fields.Date(string="Delivery Date"  , readonly=True)

    margin = fields.Monetary(string="Margin", compute="_compute_margin" , readonly=True)

    @api.depends('order_line.product_id', 'order_line.product_uom_qty', 'order_line.price_unit')
    def _compute_margin(self):
        for order in self:
            total_margin = 0.0
            for line in order.order_line:
                cost = line.product_id.standard_price * line.product_uom_qty
                total_margin += line.price_subtotal - cost
            order.margin = total_margin

    def action_request_approval(self):
        for order in self:
            if order.amount_total < 10000:
                order.approval_state = 'approved'
            else:
                order.approval_state = 'pending'

    def action_approve(self):
        for order in self:
            if order.amount_total >= 10000:
                if not self.env.user.has_group('sale_order_basic.group_sales_manager'):
                    raise UserError(_("Only Sales Manager can approve orders of 10,000 or more , Please sent request for approval."))
            order.write({'approval_state': 'approved'})

    def action_reject(self):
        self.write({'approval_state': 'rejected'})

    def action_confirm(self):
        for order in self:
            if order.approval_state != 'approved':
                raise UserError(_("You can only confirm approved orders."))

            if order.amount_total < 10000:
                order.delivery_date = date.today() + timedelta(days=7)
            elif order.amount_total <= 100000:
                order.delivery_date = date.today() + timedelta(days=5)
            else:
                order.delivery_date = date.today() + timedelta(days=2)

        return super(SaleOrder, self).action_confirm()

    @api.depends('margin')
    def _compute_priority(self):
        for order in self:
            margin = order.margin or 0
            if margin < 10000:
                order.priority = '0'
            elif 10000 <= margin <= 100000:
                order.priority = '1'
            else:
                order.priority = '2'


