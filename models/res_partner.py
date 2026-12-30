# -*- coding: utf-8 -*-
from odoo import fields, models

class ResPartner(models.Model):
    '''
        this class used to add a tolerance field in the res.partner model.
        to set tolerance to individual partners
    '''
    _inherit = 'res.partner'

    tolerance = fields.Integer(string='Tolerance')
