# app.py
import dash
from dash import dcc, html, Input, Output
import plotly.express as px
from data import generate_data

df = generate_data()

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Forecast Skill Dashboard"),

    dcc.RangeSlider(
        id='range',
        min=0,
        max=len(df)-1,
        step=1,
        value=[0, 99]
    ),

    dcc.Graph(id='graph'),

    html.Div(id='metrics')
])

@app.callback(
    [Output('graph', 'figure'),
     Output('metrics', 'children')],
    Input('range', 'value')
)
def update(range_vals):
    dff = df.iloc[range_vals[0]:range_vals[1]]

    fig = px.line(dff, x='time', y=['actual', 'predicted'])

    error = ((dff["actual"] - dff["predicted"])**2).mean()

    return fig, f"MSE Error: {error:.4f}"

if __name__ == "__main__":
    app.run(debug=True)