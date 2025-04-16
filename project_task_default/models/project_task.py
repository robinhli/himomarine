
from odoo import models, api


class ProjectTask(models.Model):
    _inherit = "project.task"

    @api.model_create_multi
    def create(self, values):
        res = super(ProjectTask, self).create(values)
        for t in res:
            t.description += """
<p><br></p>

<table class="table table-bordered o_table">
    <tbody>
        <tr>
            <td>
                <p>Time Sheet</p>
            </td>
            <td><br></td>
            <td><br></td>
            <td><br></td>
            <td><br></td>
        </tr>
        <tr style="height: 52px;">
            <td>
                <p>Date:<br>(DD/MM/YYYY)</p>
            </td>
            <td>
                <p>Start</p>
            </td>
            <td>
                <p>Embarkation</p>
            </td>
            <td>
                <p>Disembark</p>
            </td>
            <td>
                <p>End</p>
            </td>
        </tr>
        <tr>
            <td><br></td>
            <td><br></td>
            <td><br></td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
        </tr>
        <tr style="height: 52px;">
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
        </tr>
    </tbody>
</table>
<p><br></p>
<table class="table table-bordered o_table">
    <tbody>
        <tr>
            <td>
                <p>Chief Officer:</p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p>Master:</p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p>Ship Stamp:</p>
            </td>
        </tr>
        <tr style="height: 52px;">
            <td>
                <p>Signature:</p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p>Signature:</p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
        </tr>
        <tr>
            <td>
                <p>Date:</p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p>Date:</p>
            </td>
            <td>
                <p><br></p>
            </td>
            <td>
                <p><br></p>
            </td>
        </tr>
    </tbody>
</table>
<p><br></p>
"""
        return res
