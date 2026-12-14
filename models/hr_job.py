"""@file
Perfil de puesto sobre `hr.job` (fase 5, paso 1).

En la app cada puesto tenía un perfil: misión, características del puesto, aspectos ergonómicos,
responsabilidades, tareas y requisitos. La descripción va al campo estándar `description`. Lo que es de otros
pasos queda afuera: las competencias requeridas van a las habilidades del puesto (`hr_skills`, paso 7) y a quién
reporta el puesto, al organigrama (fase 6).
"""
from odoo import fields, models


class HrJob(models.Model):
    """Puesto con su perfil."""

    _inherit = "hr.job"
    _rec_names_search = ["name", "code"]

    code = fields.Char(string="Código", index="trigram", tracking=True, help="Código del perfil de puesto.")
    area = fields.Char(string="Área", tracking=True)
    mission = fields.Text(string="Misión", tracking=True)
    dedication = fields.Char(string="Dedicación")
    shifts = fields.Char(string="Turnos")
    travel = fields.Char(string="Viajes")
    staff_in_charge = fields.Char(string="Personal a cargo")
    physical_load = fields.Char(string="Carga física")
    cognitive_load = fields.Char(string="Carga cognitiva")
    emotional_load = fields.Char(string="Carga emocional")
    external_coverage = fields.Boolean(
        string="Lo cubren externos", help="El puesto lo pueden ocupar externos (agencia, contratistas, pasantes).")
    other_requirements = fields.Text(string="Otros requisitos", help="Requisitos que no entran en las listas.")
    duty_ids = fields.One2many("hr.job.duty", "job_id", string="Responsabilidades y tareas", copy=True)
    responsibility_ids = fields.One2many(
        "hr.job.duty", "job_id", string="Responsabilidades", domain=[("kind", "=", "responsibility")])
    task_ids = fields.One2many("hr.job.duty", "job_id", string="Tareas principales", domain=[("kind", "=", "task")])
    requirement_ids = fields.One2many("hr.job.requirement", "job_id", string="Requisitos", copy=True)
