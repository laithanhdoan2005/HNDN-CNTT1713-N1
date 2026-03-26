# -*- coding: utf-8 -*-
from odoo import models, fields

class ChungChiBangCap(models.Model):
    _name = 'chung_chi_bang_cap'
    _description = 'Chứng chỉ & Bằng cấp'

    nhan_vien_id = fields.Many2one('nhan_vien', string="Nhân viên", ondelete='cascade', required=True)
    name = fields.Char("Tên chứng chỉ/Bằng cấp", required=True)
    loai_chung_chi = fields.Selection([
        ('ngoai_ngu', 'Ngoại ngữ'),
        ('tin_hoc', 'Tin học'),
        ('chuyen_mon', 'Chuyên môn'),
        ('khac', 'Khác')
    ], string="Loại chứng chỉ")
    ngay_cap = fields.Date("Ngày cấp")
    noi_cap = fields.Char("Nơi cấp")
