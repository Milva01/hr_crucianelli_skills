"""@file
Líneas del perfil de puesto: responsabilidades y tareas, y requisitos (formación, experiencia, conocimientos),
cada uno obligatorio o deseable, como en el perfil de la app.
"""
from odoo import fields, models


class HrJobDuty(models.Model):
    """Una responsabilidad o una tarea principal del puesto."""

    _name = "hr.job.duty"
    _description = "Responsabilidad o tarea del puesto"
    _order = "job_id, kind, sequence, id"

    job_id = fields.Many2one("hr.job", string="Puesto", required=True, index=True, ondelete="cascade")
    company_id = fields.Many2one(related="job_id.company_id", store=True)
    kind = fields.Selection(
        [("responsibility", "Responsabilidad"), ("task", "Tarea principal")], string="Tipo", required=True,
        default="responsibility")
    sequence = fields.Integer(default=10)
    name = fields.Text(string="Descripción", required=True)


class HrJobRequirement(models.Model):
    """Un requisito del puesto."""

    _name = "hr.job.requirement"
    _description = "Requisito del puesto"
    _order = "job_id, category, sequence, id"

    job_id = fields.Many2one("hr.job", string="Puesto", required=True, index=True, ondelete="cascade")
    company_id = fields.Many2one(related="job_id.company_id", store=True)
    category = fields.Selection(
        [("education", "Formación académica"), ("experience", "Experiencia"), ("knowledge", "Conocimientos")],
        string="Tipo", required=True, default="education")
    requirement = fields.Selection(
        [("mandatory", "Obligatorio"), ("desirable", "Deseable")], string="Exigencia", required=True,
        default="mandatory")
    sequence = fields.Integer(default=10)
    name = fields.Char(string="Descripción", required=True, help="Orientación de la formación, o qué experiencia "
                       "o conocimiento se pide.")
    level = fields.Char(string="Nivel", help="Nivel de formación (secundario, terciario...) o de conocimiento.")
    duration = fields.Char(string="Duración", help="Para la experiencia: cuánto tiempo.")
