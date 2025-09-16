import dash
from dash import dcc, html
import requests
import json
from dash.dependencies import Input, Output
from datetime import datetime
import plotly.graph_objs as go

API_TOKEN = "3f869902c044ec3d5c016542d69ba5c12e94dd92"
url = f'https://api.waqi.info/feed/@878/?token={API_TOKEN}'

app = dash.Dash(__name__)
aqi_data = []

app.layout = html.Div([
    html.H1("Ho Chi Minh City AQI Monitor"),
    dcc.Graph(id='aqi-graph'),
    dcc.Interval(id='interval', interval=60000, n_intervals=0)
])

@app.callback(Output('aqi-graph', 'figure'), Input('interval', 'n_intervals'))
def update_graph(n):
    try:
        response = requests.get(url)
        data = response.json()
        aqi = data['data']['aqi']
        if aqi != '-' and aqi is not None:
            aqi_data.append((datetime.now(), float(aqi)))
    except:
        pass

    times = [t[0] for t in aqi_data]
    values = [t[1] for t in aqi_data]

    return {
        'data': [go.Scatter(x=times, y=values, mode='lines+markers')],
        'layout': go.Layout(title='Real-Time AQI', xaxis_title='Time', yaxis_title='AQI')
    }

if __name__ == '__main__':
    app.run_server(debug=True)