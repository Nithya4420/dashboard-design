import pandas as pd
import dash
from dash import dcc, html
import plotly.express as px
from datetime import date, timedelta


data = {
    'Order Date': [date.today() - timedelta(days=i) for i in range(100)],
    'Sales': [1000, 1200, 800, 1500] * 25,
    'Profit': [150, 200, -50, 300] * 25,
    'Category': ['Furniture', 'Technology', 'Office Supplies', 'Technology'] * 25
}
df = pd.DataFrame(data)


df['Order Date'] = pd.to_datetime(df['Order Date'])


total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()

profit_margin = (total_profit / total_sales) * 100 if total_sales != 0 else 0 

print(f"Total Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")





app = dash.Dash(__name__)


sales_trend = df.groupby('Order Date')['Sales'].sum().reset_index()
fig_trend = px.line(sales_trend, x='Order Date', y='Sales', 
                    title='Sales Trend Over Time')


app.layout = html.Div(children=[
    
    
    html.H1(children='Sales Performance Dashboard', style={'textAlign': 'center'}),
    
    
    html.Div([
        html.Div([
            html.H3("TOTAL SALES"),
            html.P(f"${total_sales:,.0f}"),
        ], style={'padding': '20px', 'flex': 1}),
        
        html.Div([
            html.H3("TOTAL PROFIT"),
            html.P(f"${total_profit:,.0f}"),
        ], style={'padding': '20px', 'flex': 1}),
        
        html.Div([
            html.H3("PROFIT MARGIN"),
            html.P(f"{profit_margin:.2f}%"),
        ], style={'padding': '20px', 'flex': 1}),

    ], style={'display': 'flex', 'justifyContent': 'space-around'}),
    
    html.Hr(), 
    
    
    dcc.Graph(
        id='sales-trend-graph',
        figure=fig_trend
    ),
    
    
    html.Div([
        html.Label("Select Category:"),
        dcc.Dropdown(
            id='category-slicer',
            options=[{'label': i, 'value': i} for i in df['Category'].unique()],
            value=df['Category'].iloc[0],
            clearable=False
        )
    ], style={'width': '30%', 'padding': '20px'}),
    
])


if __name__ == '__main__':
    
    app.run_server(debug=True)