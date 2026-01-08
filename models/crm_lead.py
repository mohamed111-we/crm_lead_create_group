from lxml import etree
from odoo import models, api

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    @api.model
    def get_view(self, view_id=None, view_type='form', **options):
        res = super(CrmLead, self).get_view(view_id=view_id, view_type=view_type, **options)

        # نطبق التعديل فقط على views اللي فيها زر Create
        if view_type in ('list','form', 'kanban'):
            if not self.env.user.has_group('crm_lead_create_group.group_crm_lead_creator'):
                doc = etree.XML(res['arch'])
                # إخفاء زر Create
                doc.set('create', 'false')
                res['arch'] = etree.tostring(doc, encoding='unicode')

        return res
