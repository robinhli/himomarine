
{
    "name": "Sale Order Vessel Port",
    "summary": "Add Vessel and Port to sales order.",
    "version": "18.0.1.0.0",
    "author": "opendott",
    "category": "Sales",
    "license": "AGPL-3",
    "data": [
        "security/ir.model.access.csv",
        "views/dock_views.xml",
        "views/harbor_views.xml",
        "views/sale_views.xml",
        "views/vessel_views.xml",
        "views/stock_picking_views.xml",
        "views/report_deliveryslip.xml",
        "views/report_pro_forma.xml",
        "data/harbor.harbor.csv",
    ],
    "depends": ["sale_stock"],
    "installable": True,
}
