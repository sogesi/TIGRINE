
from odoo import fields, models


class DocumentAttachment(models.Model):
    """Store Information of Attachment"""
    _name = "document.attachment"
    _description = 'Signup Attachments'
    _rec_name = 'document'

    document = fields.Char(string="Pièce jointe",)
