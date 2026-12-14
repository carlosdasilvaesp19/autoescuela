{
    'name': "autoescuela",

    'summary': "Gestion de autoescuelas, profesores, alumnos y éxamenes",

    'description': """
        Módulo de gestión integral para autoescuelas desarrollado en Odoo 17.
        Permite gestionar autoescuelas, profesores, alumnos y exámenes.
    """,

    'author': "Guillermo Beltrán y Carlos Da Silva",
    'website': "https://github.com/carlosdasilvaesp19/autoescuela",

    'category': 'Administración',
    'version': '0.1',

    'depends': ['base'],

    # always loaded
    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/autoescuela_autoescuela_view.xml',
        'views/autoescuela_profesor_view.xml',
        'views/autoescuela_alumno_view.xml',
        'views/autoescuela_examen_view.xml',
        'views/autoescuela_menus.xml',  
        'reports/autoescuela_alumno_report.xml',
        'reports/autoescuela_autoescuela_report.xml',
        'reports/autoescuela_examen_report.xml',
        'reports/autoescuela_profesor_report.xml',
    ],

    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
