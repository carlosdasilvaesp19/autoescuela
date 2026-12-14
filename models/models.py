from datetime import date
from odoo import api, fields, models, _


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Permite definir las características de una autoescuela'

    name = fields.Char(string='Nombre de la autoescuela', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')

    # Relaciones
    examen_ids = fields.Many2many('autoescuela.examen', string='Exámenes')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesores asignados')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos matriculados')


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Permite definir las características de un profesor de autoescuela'

    name = fields.Char(string='Nombre del profesor', required=True)
    dni = fields.Char(string='DNI del profesor', required=True)
    coche = fields.Char(string='Coche del profesor')
    matricula = fields.Char(string='Matrícula del coche')
    incorporacion = fields.Date(string='Fecha de incorporación')

    # Campo computado
    antiguedad = fields.Integer(string='Antigüedad', compute='_compute_antiguedad')

    # Relaciones
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela asignada')
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos del profesor')

    _sql_constraints = [
        ('dni_profesor_unique', 'UNIQUE(dni)', 'Ya existe un profesor registrado con ese DNI.')
    ]

    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        hoy = date.today()
        for record in self:
            if record.incorporacion:
                record.antiguedad = hoy.year - record.incorporacion.year - (
                    (hoy.month, hoy.day) < (record.incorporacion.month, record.incorporacion.day)
                )
            else:
                record.antiguedad = 0


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Permite definir las características de un alumno'

    name = fields.Char(string='Nombre del alumno', required=True)
    dni = fields.Char(string='DNI del alumno', required=True)
    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Número de matrícula')

    # Relaciones
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string='Profesor habitual')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')

    _sql_constraints = [
        ('matricula_alumno_unique', 'UNIQUE(matricula)', 'Ya existe un alumno registrado con ese número de matrícula.')
    ]


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Permite definir las características de un examen de conducir realizado o pendiente de realizar'

    # Campo autoincrementado por secuencia
    name = fields.Char(
        string="Código del Examen",
        default=lambda self: _('Autogenerado'),
        copy=False,
        readonly=True,
        tracking=True
    )
    fecha = fields.Date(string='Fecha del Examen')
    precio = fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases = fields.Integer(string='Número de clases')
    carnet = fields.Char(
        string='Tipo de Carnet',
        required=True,
        help="AM = Ciclomotores (hasta 50 cc), \n"
            "A1 = Motocicletas (potencia máxima 11 kW), \n"
            "A2 = Motocicletas (potencia máxima 35 kW), \n"
            "A = Motocicletas y triciclos de motor, \n"
            "B = Automóviles (MMA hasta 3.500 kg)"
    )
    aprobado = fields.Boolean(string='Aprobado')

    # Relaciones
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas Asociadas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno a Examinar o Ya Examinado', required=True)
    moneda_id = fields.Many2one('res.currency', string='Moneda')

    # Secuencia al crear el registro
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('Autogenerado')) == _('Autogenerado'):
                vals['name'] = (self.env['ir.sequence'].
                                next_by_code('autoescuela.examen'))
        return super().create(vals_list)

    @api.depends('name', 'carnet')
    def _compute_display_name(self):
        for record in self:
            record.display_name = f"Código Examen: {record.name or ''} - Carnet: {record.carnet or ''}"
    

