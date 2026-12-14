# -*- coding: utf-8 -*-
{
    'name': "autoescuela",

    'summary': "Gestion de autoescuelas, profesores, alumnos y éxamenes",

    'description': """
	Módulo de gestión integral para autoescuelas desarrollando en Odoo 17.
	Permite gestionar autoescuels, profesores, alumnos y exámenes.
    """,

    	'author': "Guillermo Beltrán y Carlos Da Silva",
	'website': "https://github.com/carlosdasilvaesp19/autoescuela",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Administración',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
	'security/autoescuela_security.xml',
	'security/ir.model.access.csv',
	'views/autoescuela_menus.xml',
	#'data/autoescuela_sequence.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
	'application': True,

    'data': [
        'security/autoescuela_security.xml',
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/autoescuela_autoescuela_view.xml',
        'views/autoescuela_profesor_view.xml',
        'views/autoescuela_alumno_view.xml',
        'views/autoescuela_examen_view.xml',
        # 'views/autoescuela_menus.xml',  <-- Tu compañero lo añadirá al mergear el Punto 9
    ],
}

