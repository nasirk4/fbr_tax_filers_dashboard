import dash_bootstrap_components as dbc
from dash import html, dcc

def make_sidebar(title, upload_components, button_components, status_alert, info_components=None, width=2):
    """
    Constructs the left‐hand sidebar column.
    """
    children = (
        [html.H4(title, style={'margin': '10px 0'})]
        + upload_components
        + [html.Div(button_components, style={'margin': '10px 0'})]
        + (info_components if info_components else [])
        + [status_alert]
    )
    return dbc.Col(
        children,
        width=width,
        className="bg-light vh-100 p-3",
        style={"overflow-y": "auto"}
    )

def make_filters_row(filter_widgets, width_each=3, justify="end", spacing_class="mb-3"):
    """
    Constructs a single row of evenly spaced filter dropdowns.
    """
    cols = [dbc.Col(fw, width=width_each) for fw in filter_widgets]
    return dbc.Row(cols, justify=justify, className=spacing_class)

def make_visuals_row(panels, widths=None, col_class="p-2"):
    """
    Constructs a row of visualization panels.
    panels: list of tuples [(header_str, component), ...]
    widths: list of ints summing to <= 12
    """
    n = len(panels)
    if widths is None:
        widths = [12 // n] * n
    cols = []
    for (hdr, comp), w in zip(panels, widths):
        cols.append(
            dbc.Col(
                [html.H4(hdr, style={'margin': '10px 0'}), comp],
                width=w,
                className=col_class
            )
        )
    return dbc.Row(cols)

def make_info_card(title, content, color="primary", id=None):
    """
    Creates an information card for displaying upload status.
    """
    return dbc.Card(
        dbc.CardBody([
            html.H5(title, className="card-title"),
            html.P(content, className="card-text", id=id)
        ]),
        color=color,
        inverse=True,
        className="mt-2"
    )

def create_upload_component(component_id, text):
    """
    Creates a standardized upload component.
    """
    return dcc.Upload(
        id=component_id,
        children=html.Div([
            'Drag or ' ,
            html.A(text)
        ]),
        style={
            'width': '100%',
            'height': '60px',
            'lineHeight': '60px',
            'borderWidth': '1px',
            'borderStyle': 'dashed',
            'borderRadius': '5px',
            'textAlign': 'center',
            'margin': '10px 0'
        },
        accept='.xlsx,.csv',
        multiple=False
    )

def create_filter_dropdown(component_id, placeholder, multi=True, disabled=True):
    """
    Creates a standardized filter dropdown.
    """
    return dcc.Dropdown(
        id=component_id, 
        placeholder=placeholder, 
        multi=multi,
        disabled=disabled
    )