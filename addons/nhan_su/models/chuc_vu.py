# -*- coding: utf-8 -*-
from odoo import models, fields

class ChucVu(models.Model):
    _name = 'chuc_vu'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Chức vụ'

    name = fields.Char("Tên chức vụ", required=True, tracking=True)
    mo_ta = fields.Text("Mô tả")
