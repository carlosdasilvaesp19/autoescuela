# -*- coding: utf-8 -*-
{
    'name': "autoescuela",
    'summary': "Gestión de autoescuelas, profesores, alumnos y exámenes",
    'description': """
        Módulo de gestión integral para autoescuelas desarrollado en Odoo 17.
        Permite gestionar autoescuelas, profesores, alumnos y exámenes.
    """,
    'author': "Guillermo Beltrán y Carlos Da Silva",
    'website': "https://github.com/carlosdasilvaesp19/autoescuela",
    'category': 'Administración',
    'version': '0.1',
    'depends': ['base'],
    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/autoescuela_menus.xml',
        'views/autoescuela_autoescuela_view.xml',
        'views/autoescuela_profesor_view.xml',
        'views/autoescuela_alumno_view.xml',
        'views/autoescuela_examen_view.xml',
    ],
    'demo': [
        'demo/demo.xml',
    ],
    'application': True,
}
