{
    'name': 'Product Owner',
    'version': '1.0',
    'category': 'Product Owner module',
    'depends': ['base', 'product', 'point_of_sale'],
    'data': [
        'views/product_template_view.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'product_owner/static/src/xml/order_line.xml',
            'product_owner/static/src/js/product_owner.js',
        ],
    },
    'application': True,
    'installable': True,
    'sequence': 13,
}
