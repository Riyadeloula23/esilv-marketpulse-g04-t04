"""Dash presentation: all financial data comes from the shared application snapshot."""

import argparse
from datetime import date
from pathlib import Path

import plotly.graph_objects as go
from dash import Dash, Input, Output, State, dcc, html

from main import PROVIDERS, build_market_snapshot

THEMES = {
    "dark": {"background": "#111f2a", "text": "#eff6f7", "muted": "#9bacb9", "grid": "#293b48"},
    "light": {"background": "#ffffff", "text": "#142b38", "muted": "#526779", "grid": "#e6ecef"},
}


def load_snapshot(provider):
    """The sole acquisition boundary for initial load and explicit refresh."""
    return build_market_snapshot(provider=provider)


def create_base_100_figure(snapshot, theme="dark"):
    colors = THEMES[theme]
    figure = go.Figure()
    for key, role, color in [
        ("instrument_base_100", "instrument", "#20bba5"),
        ("benchmark_base_100", "benchmark", "#dba450"),
    ]:
        rows = snapshot[key]
        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in rows],
                y=[row["value"] for row in rows],
                name=snapshot[role]["name"],
                mode="lines",
                line={"color": color, "width": 3},
                hovertemplate="%{y:.2f}<extra>%{fullData.name}</extra>",
            )
        )
    figure.add_hline(y=100, line_dash="dot", line_color=colors["muted"], line_width=1)
    figure.update_layout(
        template="plotly_dark" if theme == "dark" else "plotly_white",
        paper_bgcolor=colors["background"],
        plot_bgcolor=colors["background"],
        font={"color": colors["text"], "family": "Arial, sans-serif", "size": 12},
        margin={"l": 48, "r": 24, "t": 54, "b": 42},
        height=390,
        hovermode="x unified",
        legend={"orientation": "h", "x": 0, "y": 1.15},
        xaxis={"gridcolor": colors["grid"], "showgrid": False, "title": None},
        yaxis={"gridcolor": colors["grid"], "title": "Base 100", "fixedrange": True},
        uirevision=theme,
    )
    return figure


def metric(label, value, detail, suffix="%"):
    direction = "positive" if value > 0 else "negative" if value < 0 else "neutral"
    return html.Div(
        [
            html.P(label, className="metric-label"),
            html.H2(f"{value:+.2f}{suffix}", className=f"metric-value {direction}"),
            html.P(detail, className="metric-detail"),
        ],
        className="metric",
    )


def render_comparison(snapshot, error=None, theme="dark"):
    if error or snapshot is None:
        return html.Div(
            [
                html.H2("Market data could not be loaded"),
                html.P(error or "No snapshot is available."),
                html.P(
                    "Check your connection or select the approved teaching sample and load again."
                ),
            ],
            className="error-panel",
            role="alert",
        )
    rows = snapshot["instrument_base_100"]
    first = date.fromisoformat(rows[0]["date"]).strftime("%d %b %Y")
    last = date.fromisoformat(rows[-1]["date"]).strftime("%d %b %Y")
    sample = "APPROVED_SAMPLE" in snapshot["provider"]
    return [
        html.Div(
            [
                html.Span(
                    "HISTORICAL SAMPLE" if sample else "YAHOO FINANCE", className="source-badge"
                ),
                html.Span(snapshot["provider"], className="source-name"),
                html.Span(
                    "Teaching values · not live Bloomberg data"
                    if sample
                    else "Remote historical prices · not a real-time feed",
                    className="source-note",
                ),
            ],
            className="source-bar",
        ),
        html.Div(
            [
                metric(
                    "Instrument return",
                    snapshot["instrument_return"],
                    f"{snapshot['instrument']['name']} · {snapshot['instrument']['ticker']}",
                ),
                metric(
                    "Benchmark return",
                    snapshot["benchmark_return"],
                    f"{snapshot['benchmark']['name']} · {snapshot['benchmark']['ticker']}",
                ),
                metric(
                    "Relative performance",
                    snapshot["relative_performance"],
                    "Instrument return minus benchmark return",
                    " pts",
                ),
            ],
            className="metrics",
        ),
        html.Section(
            [
                html.Div(
                    [
                        html.Div(
                            [
                                html.P("THE COMPARISON", className="eyebrow"),
                                html.H2("A common starting point."),
                            ]
                        ),
                        html.Span("Both series start at 100", className="chart-caption"),
                    ],
                    className="chart-heading",
                ),
                html.Div(
                    [
                        html.Span(f"{snapshot['lookback']} lookback"),
                        html.Span(snapshot["interval"]),
                        html.Span(f"{len(rows)} common observations"),
                        html.Span(f"{first} — {last}"),
                    ],
                    className="date-strip",
                ),
                dcc.Graph(
                    id="comparison-chart",
                    figure=create_base_100_figure(snapshot, theme),
                    config={"displaylogo": False, "responsive": True, "scrollZoom": False},
                ),
                html.P(
                    "Drag to zoom · double-click chart to reset · click legend to show/hide",
                    className="chart-help",
                ),
            ],
            className="chart-panel",
        ),
    ]


def create_app(snapshot=None, provider="bloomberg"):
    """Build an isolated app; an injected snapshot is useful for deterministic validation."""
    app = Dash(
        __name__,
        title="MarketPulse · Market comparison",
        assets_folder=str(Path(__file__).with_name("assets")),
    )
    error = None
    if snapshot is None:
        try:
            snapshot = load_snapshot(provider)
        except (OSError, ValueError, RuntimeError, NotImplementedError) as exc:
            error = str(exc)
    app.layout = html.Div(
        [
            dcc.Store(id="market-snapshot", data=snapshot),
            dcc.Store(id="market-error", data=error),
            html.Header(
                [
                    html.Div(
                        [html.Span("M", className="brand-mark"), html.Span("MarketPulse")],
                        className="brand",
                    ),
                    html.Div(
                        [
                            html.Span("G04 / T04", className="team-label"),
                            dcc.RadioItems(
                                id="theme-select",
                                options=[
                                    {"label": "Dark", "value": "dark"},
                                    {"label": "Light", "value": "light"},
                                ],
                                value="dark",
                                inline=True,
                                className="theme-select",
                            ),
                        ],
                        className="header-controls",
                    ),
                ],
                className="topbar",
            ),
            html.Main(
                [
                    html.Section(
                        [
                            html.Div(
                                [
                                    html.P("MARKET COMPARISON / EQUITIES", className="eyebrow"),
                                    html.H1("Apple vs. the market."),
                                    html.P(
                                        "One instrument. One benchmark. The same perspective.",
                                        className="intro",
                                    ),
                                ]
                            ),
                            html.Div(
                                [
                                    html.Label("Data source", htmlFor="provider-select"),
                                    dcc.Dropdown(
                                        id="provider-select",
                                        options=[
                                            {
                                                "label": "Bloomberg · approved sample",
                                                "value": "bloomberg",
                                            },
                                            {
                                                "label": "Yahoo Finance · remote history",
                                                "value": "yahoo",
                                            },
                                        ],
                                        value=provider,
                                        clearable=False,
                                        searchable=False,
                                    ),
                                    html.Button("Load comparison", id="refresh-data", n_clicks=0),
                                ],
                                className="provider-controls",
                            ),
                        ],
                        className="hero",
                    ),
                    dcc.Loading(
                        html.Div(
                            render_comparison(snapshot, error),
                            id="comparison",
                            **{"aria-live": "polite", "aria-busy": "false"},
                        ),
                        type="circle",
                        color="#20bba5",
                    ),
                    html.Section(
                        [
                            html.Div(
                                [
                                    html.Span("01", className="method-number"),
                                    html.H3("Same dates"),
                                    html.P(
                                        "Only dates shared by both series enter the comparison."
                                    ),
                                ]
                            ),
                            html.Div(
                                [
                                    html.Span("02", className="method-number"),
                                    html.H3("Same starting point"),
                                    html.P("Base 100 makes different price levels comparable."),
                                ]
                            ),
                            html.Div(
                                [
                                    html.Span("03", className="method-number"),
                                    html.H3("Clear performance"),
                                    html.P(
                                        "Relative performance is a difference in percentage points."
                                    ),
                                ]
                            ),
                        ],
                        className="methodology",
                    ),
                    html.Footer(
                        [
                            html.Span("ESILV · Python / Git / Linux"),
                            html.Span("Price returns · dividends excluded · educational use"),
                        ]
                    ),
                ],
                className="main-content",
            ),
        ],
        id="app-shell",
        **{"data-theme": "dark"},
    )

    @app.callback(
        Output("market-snapshot", "data"),
        Output("market-error", "data"),
        Input("refresh-data", "n_clicks"),
        State("provider-select", "value"),
        prevent_initial_call=True,
        running=[(Output("refresh-data", "disabled"), True, False)],
    )
    def refresh_snapshot(_clicks, selected_provider):
        try:
            return load_snapshot(selected_provider), None
        except (OSError, ValueError, RuntimeError, NotImplementedError) as exc:
            # Clear stale data rather than displaying it under another selected source.
            return None, str(exc)

    @app.callback(
        Output("comparison", "children"),
        Output("app-shell", "data-theme"),
        Input("market-snapshot", "data"),
        Input("market-error", "data"),
        Input("theme-select", "value"),
    )
    def render_snapshot(data, data_error, theme):
        return render_comparison(data, data_error, theme), theme

    return app


def main(argv=None):
    parser = argparse.ArgumentParser(description="MarketPulse Dash dashboard")
    parser.add_argument("--provider", choices=PROVIDERS, default="bloomberg")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8050)
    args = parser.parse_args(argv)
    create_app(provider=args.provider).run(debug=False, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
else:
    # Preserve the existing import/WSGI entry point, using only the offline default.
    app = create_app()
