from odoo import fields, models


class ProjectProject(models.Model):
    _inherit = "project.project"

    lokasi_proyek = fields.Text(
        string="Lokasi Proyek", help="Lokasi proyek atau deskripsi lokasi"
    )

    source_aplikasi_pendukung = fields.Char(
        string="Aplikasi Pendukung", help="Aplikasi pendukung proyek"
    )

    daftar_pekerja_remote = fields.Json(
        string="Daftar Pekerja Remote", help="Daftar pekerja remote"
    )
