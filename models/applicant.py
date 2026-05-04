from odoo import models, api

class Applicant(models.Model):
    _inherit = 'hr.applicant'

    def write(self, vals):
        result = super().write(vals)
        
        if 'stage_id' in vals:
            template = self.env.ref(
                'auto_email_workflow.email_template_stage_change',
                raise_if_not_found=False
            )
            if template:
                for record in self:
                    template.send_mail(record.id, force_send=True)
        
        return result