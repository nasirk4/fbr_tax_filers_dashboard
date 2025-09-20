import pandas as pd
import base64
import io
import plotly.express as px

def parse_upload(contents, filename):
    """
    Parse uploaded Excel file and return a DataFrame.
    """
    content_type, content_string = contents.split(',')
    decoded = base64.b64decode(content_string)
    
    try:
        if 'xlsx' in filename:
            df = pd.read_excel(io.BytesIO(decoded))
            return df
        elif 'csv' in filename:
            df = pd.read_csv(io.BytesIO(decoded))
            return df
    except Exception as e:
        print(e)
        return None

def process_data(primary_df, secondary_df):
    """
    Process the uploaded data and return a combined DataFrame.
    """
    if primary_df is None:
        return None
        
    if secondary_df is not None and not secondary_df.empty:
        if 'ID' in primary_df.columns and 'ID' in secondary_df.columns:
            merged_df = pd.merge(primary_df, secondary_df, on='ID', how='left')
            return merged_df
    
    return primary_df

def generate_demo_data():
    """
    Generate demo data if no files are uploaded.
    """
    cities = ['Islamabad', 'Lahore', 'Karachi', 'Faisalabad', 'Peshawar']
    sectors = ['Retail', 'Services', 'Mfg', 'IT', 'Healthcare']
    statuses = ['Active', 'Inactive', 'Pending', 'Approved', 'Rejected']
    
    data = {
        'City': [cities[i % len(cities)] for i in range(100)],
        'Date': [f"2023-{(i % 12) + 1:02d}-{(i % 28) + 1:02d}" for i in range(100)],
        'Sector': [sectors[i % len(sectors)] for i in range(100)],
        'Status': [statuses[i % len(statuses)] for i in range(100)],
        'Revenue': [1000 + i * 50 for i in range(100)],
        'Tax_Amount': [100 + i * 5 for i in range(100)],
        'ID': [i for i in range(100)]
    }
    
    return pd.DataFrame(data)

def create_bar_chart(df, x_col, y_col, color_col, title):
    """
    Create a standardized bar chart.
    """
    if not df.empty:
        fig = px.bar(df, x=x_col, y=y_col, color=color_col, title=title, barmode='group')
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        return fig
    else:
        fig = px.scatter(title="No data available")
        fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        return fig