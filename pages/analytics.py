from dash import html, dcc
import dash_bootstrap_components as dbc

layout = html.Div([
    html.H1("Advanced Analytics", className="text-center mb-4"),
    dbc.Row([
        dbc.Col([
            html.H3("Revenue Trends"),
            dcc.Graph(
                figure={
                    'data': [{'x': [1, 2, 3], 'y': [4, 1, 2], 'type': 'bar', 'name': 'SF'}],
                    'layout': {'title': 'Revenue Analysis'}
                }
            )
        ], width=6),
        dbc.Col([
            html.H3("Tax Distribution"),
            dcc.Graph(
                figure={
                    'data': [{'values': [35, 30, 25, 10], 'type': 'pie', 'name': 'Tax Distribution'}],
                    'layout': {'title': 'Tax by Sector'}
                }
            )
        ], width=6)
    ])
])