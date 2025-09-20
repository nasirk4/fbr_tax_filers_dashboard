import dash_bootstrap_components as dbc
from dash import html, dcc, dash_table
from components.layout import (
    make_sidebar, make_filters_row, make_visuals_row, 
    make_info_card, create_upload_component, create_filter_dropdown
)

# File‐upload components
upload_primary = create_upload_component('upload-primary', 'Select Primary File')
upload_secondary = create_upload_component('upload-secondary', 'Select Secondary File')

# Action buttons & status
btn_process = dbc.Button('Process Files', id='btn-process', color="primary", className="me-1", disabled=True, n_clicks=0)
btn_refresh = dbc.Button('Refresh Data', id='btn-refresh', color="secondary", disabled=True, n_clicks=0)
btn_demo = dbc.Button('Load Demo Data', id='btn-demo', color="info", className="mt-2", n_clicks=0)

alert = dbc.Alert(
    "📁 Please upload files or click 'Load Demo Data'",
    id='alert',
    color="info",
    dismissable=True
)

# File info cards
primary_info = make_info_card("Primary File", "No file uploaded", "secondary", id="primary-text")
secondary_info = make_info_card("Secondary File", "No file uploaded", "secondary", id="secondary-text")

# Filters
filter_city = create_filter_dropdown('filter-city', "Select City")
filter_date = create_filter_dropdown('filter-date', "Select Date")
filter_sector = create_filter_dropdown('filter-sector', "Select Sector")
filter_status = create_filter_dropdown('filter-status', "Select Status")

# Visual components
graph_visual = dcc.Graph(id='graph-visual', figure={}, style={'height': '400px'})
table_visual = dash_table.DataTable(
    id='table-visual',
    columns=[{'name': 'Column', 'id': 'Column'}],
    data=[{'Column': 'No data available'}],
    style_table={'overflowX': 'auto', 'height': '300px'},
    page_size=10,
    filter_action="native",
    sort_action="native"
)

# Data storage
data_store = dcc.Store(id='data-store', data=None)

# Sidebar
sidebar = make_sidebar(
    title="📁 File Upload",
    upload_components=[upload_primary, upload_secondary],
    button_components=[btn_process, btn_refresh, btn_demo],
    info_components=[primary_info, secondary_info],
    status_alert=alert
)

# Filters row
filters_row = make_filters_row(
    filter_widgets=[filter_city, filter_date, filter_sector, filter_status]
)

# Visuals row
visuals_row = make_visuals_row(
    panels=[
        ("📊 Revenue by Sector", graph_visual),
        ("📋 Filtered Data", table_visual)
    ],
    widths=[6, 6]
)

# Main content area
main_area = dbc.Col(
    [filters_row, visuals_row],
    width=10,
    className="p-3",
    style={"overflow-y": "auto", "height": "100vh"}
)

# Layout
layout = html.Div([
    data_store,
    dbc.Row([sidebar, main_area], className="gx-0", style={'min-height': '100vh'})
])