import plotly.graph_objects as go
from dash import Dash, dcc, html

from main import build_market_snapshot

snapshot = build_market_snapshot()

app = Dash(__name__)
app.title = "MarketPulse"

figure = go.Figure()

for key, label, color in [
    ("instrument_base_100", "AAPL", "#2563eb"),
    ("benchmark_base_100", "S&P 500", "#f59e0b"),
]:
    rows = snapshot[key]

    figure.add_trace(
        go.Scatter(
            x=[row["date"] for row in rows],
            y=[row["value"] for row in rows],
            name=label,
            mode="lines+markers",
            line={"color": color, "width": 3},
        )
    )

figure.update_layout(
    template="plotly_white",
    title="Base-100 Market Comparison",
    xaxis_title="Date",
    yaxis_title="Base 100",
    hovermode="x unified",
)


def metric(label, value, suffix="%"):
    return html.Div(
        [html.P(label), html.H2(f"{value:+.2f}{suffix}")],
        style={
            "background": "white",
            "padding": "25px",
            "borderRadius": "14px",
            "flex": "1",
            "boxShadow": "0 2px 8px #dddddd",
            "color": "#15803d" if value >= 0 else "#dc2626",
        },
    )


app.layout = html.Div(
    [
        html.H1("MarketPulse"),
        html.P("ESILV | Financial Market Analytics"),
        html.P(f"Provider: {snapshot['provider']}"),
        html.P(f"Lookback: {snapshot['lookback']} | Interval: {snapshot['interval']}"),
        html.Div(
            [
                metric("Apple Return", snapshot["instrument_return"]),
                metric("Benchmark Return", snapshot["benchmark_return"]),
                metric("Relative Performance", snapshot["relative_performance"], " pts"),
            ],
            style={"display": "flex", "gap": "20px", "flexWrap": "wrap"},
        ),
        dcc.Graph(figure=figure),
        html.Footer("MarketPulse | Group 04 - Team 04"),
    ],
    style={"background": "#f1f5f9", "padding": "30px", "fontFamily": "Arial", "minHeight": "100vh"},
)

if __name__ == "__main__":
    app.run(debug=False)
