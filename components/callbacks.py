from dash import Input, Output, State, callback_context
from dash.exceptions import PreventUpdate
import pandas as pd
from .utils import parse_upload, process_data, generate_demo_data, create_bar_chart

def register_callbacks(app):
    @app.callback(
        [
            Output('btn-process', 'disabled'),
            Output('alert', 'children'),
            Output('alert', 'color'),
            Output('primary-text', 'children'),
            Output('secondary-text', 'children')
        ],
        [
            Input('upload-primary', 'filename'),
            Input('upload-secondary', 'filename'),
            Input('btn-demo', 'n_clicks')
        ],
        [
            State('upload-primary', 'contents'),
            State('upload-secondary', 'contents')
        ]
    )
    def update_ui(primary_fname, secondary_fname, demo_clicks, primary_content, secondary_content):
        ctx = callback_context
        triggered_id = ctx.triggered[0]['prop_id'].split('.')[0] if ctx.triggered else None
        
        if triggered_id == 'btn-demo' and demo_clicks > 0:
            return False, "✅ Demo data loaded. Click 'Process Files' to continue.", "success", "Demo Data", "Not required"
        
        if primary_fname or secondary_fname:
            primary_info = primary_fname if primary_fname else "No file uploaded"
            secondary_info = secondary_fname if secondary_fname else "No file uploaded"
            
            return False, "✅ Files uploaded. Ready to process.", "success", primary_info, secondary_info
        
        raise PreventUpdate

    @app.callback(
        [
            Output('data-store', 'data'),
            Output('filter-city', 'options'),
            Output('filter-date', 'options'),
            Output('filter-sector', 'options'),
            Output('filter-status', 'options'),
            Output('filter-city', 'disabled'),
            Output('filter-date', 'disabled'),
            Output('filter-sector', 'disabled'),
            Output('filter-status', 'disabled'),
            Output('btn-refresh', 'disabled'),
            Output('alert', 'children', allow_duplicate=True),
            Output('alert', 'color', allow_duplicate=True)
        ],
        [
            Input('btn-process', 'n_clicks'),
            Input('btn-demo', 'n_clicks'),
            Input('btn-refresh', 'n_clicks')
        ],
        [
            State('upload-primary', 'contents'),
            State('upload-primary', 'filename'),
            State('upload-secondary', 'contents'),
            State('upload-secondary', 'filename'),
            State('data-store', 'data')
        ],
        prevent_initial_call=True
    )
    def process_files(process_clicks, demo_clicks, refresh_clicks, 
                     primary_content, primary_fname, secondary_content, secondary_fname, current_data):
        ctx = callback_context
        triggered_id = ctx.triggered[0]['prop_id'].split('.')[0] if ctx.triggered else None
        
        if triggered_id == 'btn-refresh' and refresh_clicks > 0:
            if current_data:
                df = pd.DataFrame(current_data)
                return (
                    current_data, 
                    [{'label': i, 'value': i} for i in df['City'].unique()],
                    [{'label': i, 'value': i} for i in df['Date'].unique()],
                    [{'label': i, 'value': i} for i in df['Sector'].unique()],
                    [{'label': i, 'value': i} for i in df['Status'].unique()],
                    False, False, False, False, False,
                    "✅ Data refreshed with current filters.", "success"
                )
            else:
                raise PreventUpdate
        
        if triggered_id == 'btn-demo' and demo_clicks > 0:
            df = generate_demo_data()
            data = df.to_dict('records')
            
            return (
                data, 
                [{'label': i, 'value': i} for i in df['City'].unique()],
                [{'label': i, 'value': i} for i in df['Date'].unique()],
                [{'label': i, 'value': i} for i in df['Sector'].unique()],
                [{'label': i, 'value': i} for i in df['Status'].unique()],
                False, False, False, False, False,
                "✅ Demo data processed successfully.", "success"
            )
        
        if process_clicks > 0 and (primary_content or secondary_content):
            primary_df = None
            secondary_df = None
            
            if primary_content:
                primary_df = parse_upload(primary_content, primary_fname)
            
            if secondary_content:
                secondary_df = parse_upload(secondary_content, secondary_fname)
            
            if primary_df is not None:
                processed_df = process_data(primary_df, secondary_df)
                
                if processed_df is not None:
                    data = processed_df.to_dict('records')
                    
                    return (
                        data, 
                        [{'label': i, 'value': i} for i in processed_df['City'].unique()],
                        [{'label': i, 'value': i} for i in processed_df['Date'].unique()],
                        [{'label': i, 'value': i} for i in processed_df['Sector'].unique()],
                        [{'label': i, 'value': i} for i in processed_df['Status'].unique()],
                        False, False, False, False, False,
                        "✅ Files processed successfully.", "success"
                    )
            
            return (
                None, 
                [], [], [], [],
                True, True, True, True, True,
                "❌ Error processing files. Please check the format.", "danger"
            )
        
        raise PreventUpdate

    @app.callback(
        [
            Output('graph-visual', 'figure'),
            Output('table-visual', 'data'),
            Output('table-visual', 'columns')
        ],
        [
            Input('data-store', 'data'),
            Input('filter-city', 'value'),
            Input('filter-date', 'value'),
            Input('filter-sector', 'value'),
            Input('filter-status', 'value')
        ]
    )
    def update_visualizations(data, selected_cities, selected_dates, selected_sectors, selected_statuses):
        if data is None:
            return {}, [{'Column': 'No data available'}], [{'name': 'Column', 'id': 'Column'}]
        
        df = pd.DataFrame(data)
        
        # Apply filters
        if selected_cities and len(selected_cities) > 0:
            df = df[df['City'].isin(selected_cities)]
        
        if selected_dates and len(selected_dates) > 0:
            df = df[df['Date'].isin(selected_dates)]
        
        if selected_sectors and len(selected_sectors) > 0:
            df = df[df['Sector'].isin(selected_sectors)]
        
        if selected_statuses and len(selected_statuses) > 0:
            df = df[df['Status'].isin(selected_statuses)]
        
        # Create visualization
        fig = create_bar_chart(df, 'Sector', 'Revenue', 'City', 'Revenue by Sector and City')
        
        # Prepare table data
        table_data = df.to_dict('records')
        table_columns = [{'name': col, 'id': col} for col in df.columns]
        
        return fig, table_data, table_columns