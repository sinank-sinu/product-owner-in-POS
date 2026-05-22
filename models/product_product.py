from odoo import models, fields

class ProductProduct(models.Model):
    _inherit = 'product.product'

    product_owner_id = fields.Many2one(
        related='product_tmpl_id.product_owner_id',
        string="Product Owner",
        store=True
    )

