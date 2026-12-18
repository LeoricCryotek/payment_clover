# -*- coding: utf-8 -*-
"""Clover order line items must add up to the charge (2 NYE tickets bug, 12/2026)."""
from odoo.tests.common import BaseCase, tagged

from odoo.addons.payment_clover.models.payment_transaction import clover_order_items


@tagged('post_install', '-at_install')
class TestCloverLineItems(BaseCase):

    def test_two_tickets_unit_price(self):
        self.assertEqual(clover_order_items([('Member Entry\nNew Years Eve', 2000, 2.0)], 2000, 'usd', 'S1'),
                         [{'description': 'Member Entry New Years Eve', 'currency': 'usd', 'amount': 1000, 'quantity': 2}])

    def test_mixed_lines_add_up(self):
        items = clover_order_items([('Member', 4000, 4), ('Wristband', 2500, 1)], 6500, 'usd', 'S2')
        self.assertEqual(sum(i['amount'] * i['quantity'] for i in items), 6500)

    def test_uneven_split_one_item(self):
        self.assertEqual(clover_order_items([('Odd', 1000, 3)], 1000, 'usd', 'S3'),
                         [{'description': '3 x Odd', 'currency': 'usd', 'amount': 1000, 'quantity': 1}])

    def test_partial_or_discount_falls_back(self):
        self.assertEqual(clover_order_items([('M', 2000, 2)], 1500, 'usd', 'S4')[0]['amount'], 1500)
        self.assertEqual(clover_order_items([('M', 2000, 2), ('Disc', -500, 1)], 1500, 'usd', 'S5')[0]['description'], 'S5')
