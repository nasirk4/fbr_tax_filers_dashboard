from dash import Dash, html, dcc
import dash_bootstrap_components as dbc
from dash.dependencies import Input, Output

# Import pages
from pages import home, analytics, reports

app = Dash(
    __name__, 
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True
)
server = app.server

# Navigation bar
navbar = dbc.NavbarSimple(
    children=[
        dbc.NavItem(dbc.NavLink("Dashboard", href="/", active="exact")),
        dbc.NavItem(dbc.NavLink("Analytics", href="/analytics", active="exact")),
        dbc.NavItem(dbc.NavLink("Reports", href="/reports", active="exact")),
    ],
    brand="📈 FBR Tax Dashboard",
    brand_href="/",
    color="primary",
    dark=True,
    className="mb-4",
)

# Content container
content = html.Div(id="page-content", className="p-4")

# App layout
app.layout = html.Div([
    dcc.Location(id="url"),
    navbar,
    content
])

# Page routing callback
@app.callback(Output("page-content", "children"), [Input("url", "pathname")])
def render_page_content(pathname):
    if pathname == "/":
        return home.layout
    elif pathname == "/analytics":
        return analytics.layout
    elif pathname == "/reports":
        return reports.layout
    else:
        return html.Div([
            html.H1("404: Not found", className="text-danger"),
            html.Hr(),
            html.P(f"The pathname {pathname} was not recognised..."),
        ])

if __name__ == "__main__":
    app.run(debug=True)