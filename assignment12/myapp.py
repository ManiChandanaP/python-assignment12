from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import plotly.data as pldata
from waitress import serve

# Initialize Dash app
app = Dash(__name__)
server = app.server   # REQUIRED for Render deployment

# Load dataset
df = pldata.gapminder()

# Get unique countries for dropdown
countries = df['country'].unique()

# Layout
app.layout = html.Div([
    html.H1("GDP Per Capita Growth Dashboard"),

    dcc.Dropdown(
        id='country-dropdown',
        options=[{'label': c, 'value': c} for c in countries],
        value='Canada'
    ),

    dcc.Graph(id='gdp-growth')
])

# Callback to update graph based on selected country
@app.callback(
    Output('gdp-growth', 'figure'),
    Input('country-dropdown', 'value')
)
def update_graph(selected_country):
    filtered_df = df[df['country'] == selected_country]

    fig = px.line(
        filtered_df,
        x='year',
        y='gdpPercap',
        title=f"GDP Per Capita Growth for {selected_country}"
    )

    return fig

# Run the app (new Dash versions)
#if __name__ == '__main__':
    #app.run(debug=True)

if __name__ == '__main__':
    serve(app.server, host='0.0.0.0', port=8050)