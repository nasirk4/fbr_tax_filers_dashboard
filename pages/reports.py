from dash import html, dash_table
import dash_bootstrap_components as dbc

layout = html.Div([
    html.H1("Reports & Exports", className="text-center mb-4"),
    dbc.Row([
        dbc.Col([
            html.H3("Monthly Reports"),
            dbc.ListGroup([
                dbc.ListGroupItem("January 2024 Report"),
                dbc.ListGroupItem("February 2024 Report"),
                dbc.ListGroupItem("March 2024 Report"),
            ])
        ], width=4),
        dbc.Col([
            html.H3("Custom Reports"),
            dbc.Card([
                dbc.CardBody([
                    html.H5("Generate Custom Report"),
                    dbc.Button("Create Report", color="primary"),
                    html.P("Select filters and generate custom reports", className="mt-2")
                ])
            ])
        ], width=8)
    ])
])