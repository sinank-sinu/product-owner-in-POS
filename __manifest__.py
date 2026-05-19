
{
    'name': ' Product Owner',
    'version': '1.0',
    'category': 'Product Owner module',
    'depends': ['base','product','point_of_sale'],
    'data': [
        'views/product_template_view.xml',
    ],
    'assets': {
        'point_of_sale.assets': [
            'product_owner/static/src/xml/orderline.xml',
            # 'your_module_name/static/src/xml/OrderReceipt.xml',
        ],
    },
    'application': True,
    'installable': True,
    'sequence': 13,
}