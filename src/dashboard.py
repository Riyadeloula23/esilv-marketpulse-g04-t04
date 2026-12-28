"""Dash UI. Acquisition and financial calculations belong to the shared snapshot."""

import argparse
from datetime import date
from pathlib import Path

import plotly.graph_objects as go
from dash import Dash, Input, Output, State, dcc, html

from main import LOOKBACKS, add_market_options, build_market_snapshot, market_roles

MODES = {
    "bloomberg": ("Apple · Sample", "bloomberg", "core"),
    "yahoo": ("Apple · Yahoo", "yahoo", "core"),
    "growth-value": ("Growth vs Value · Yahoo", "yahoo", "growth-value"),
}
CHARTS = {
    "base_100": ("Base 100", "Every series starts at 100 on the first shared trading day."),
    "cumulative": ("Cumulative return", "Price change since the first common close."),
    "daily_return": ("Daily return", "Change from the preceding common close."),
    "drawdown": ("Drawdown", "Percentage below the highest close reached so far."),
}
THEMES = {
    "dark": {
        "panel": "#121e2c",
        "text": "#dfe8f3",
        "muted": "#9eafc3",
        "grid": "#29394c",
        "instrument": "#53dec4",
        "peer": "#a89bff",
        "benchmark": "#ffbe66",
    },
    "light": {
        "panel": "#ffffff",
        "text": "#152d45",
        "muted": "#54697d",
        "grid": "#e1e9f1",
        "instrument": "#008673",
        "peer": "#6951d7",
        "benchmark": "#c46b0b",
    },
}


def load_snapshot(mode, period):
    """Acquire one result per load. The sample has exactly one supported window."""
    if mode not in MODES:
        return None, "Unknown comparison"
    _, provider, view = MODES[mode]
    try:
        return build_market_snapshot(
            provider=provider, view=view, period=period, include_risk=True
        ), None
    except (OSError, ValueError, RuntimeError) as exc:
        # Never relabel the old chart after a failed provider request.
        return None, str(exc)


def comparison_figure(snapshot, theme, chart):
    colors = THEMES[theme]
    figure = go.Figure()
    base = chart == "base_100"
    for role in market_roles(snapshot):
        asset = snapshot[role]
        rows = snapshot[f"{role}_base_100"]
        values = [row["value"] for row in rows] if base else snapshot[f"{role}_risk"][chart]
        figure.add_trace(
            go.Scatter(
                x=[row["date"] for row in rows],
                y=values,
                name=asset["ticker"] if role != "benchmark" else asset["name"],
                mode="lines",
                line={"color": colors[role], "width": 2.4 if chart != "daily_return" else 1.5},
                hovertemplate=("%{y:.2f}" if base else "%{y:+.2f}%")
                + "<extra>%{fullData.name}</extra>",
            )
        )
    figure.add_hline(
        y=100 if base else 0, line_dash="dot", line_color=colors["muted"], line_width=1
    )
    rows = snapshot["instrument_base_100"]
    figure.update_layout(
        template="plotly_dark" if theme == "dark" else "plotly_white",
        paper_bgcolor=colors["panel"],
        plot_bgcolor=colors["panel"],
        font={"color": colors["text"], "family": "Arial, sans-serif", "size": 12},
        margin={"l": 8, "r": 18, "t": 12, "b": 10},
        hovermode="x unified",
        legend={
            "orientation": "h",
            "x": 0.5,
            "xanchor": "center",
            "y": -0.18,
            "yanchor": "top",
            "font": {"size": 11},
        },
        xaxis={
            "showgrid": False,
            "nticks": 6,
            "automargin": True,
            "color": colors["muted"],
            "hoverformat": "%d %b %Y",
        },
        yaxis={
            "gridcolor": colors["grid"],
            "fixedrange": True,
            "automargin": True,
            "ticksuffix": "" if base else "%",
            "zeroline": False,
            "color": colors["muted"],
        },
        uirevision="|".join(
            (
                snapshot["provider"],
                snapshot["instrument"]["ticker"],
                rows[0]["date"],
                rows[-1]["date"],
                chart,
            )
        ),
    )
    return figure


def indicator(text, value, suffix="%"):
    direction = "gain" if value > 0 else "loss" if value < 0 else ""
    return html.Div([html.Span(text), html.Strong(f"{value:+.2f}{suffix}", className=direction)])


def asset_card(snapshot, role):
    asset = snapshot[role]
    is_index = role == "benchmark"
    metrics = [
        indicator("Benchmark return" if is_index else "Period return", snapshot[f"{role}_return"])
    ]
    if not is_index:
        key = "relative_performance" if role == "instrument" else "peer_relative_performance"
        metrics.append(indicator("vs S&P 500", snapshot[key], " pts"))
    risk = snapshot.get(f"{role}_risk")
    details = []
    if risk:
        vol = risk["annualized_volatility"]
        details = [
            html.Div(
                [
                    html.Span("Annualized volatility"),
                    html.B("N/A" if vol is None else f"{vol:.2f}%"),
                ]
            ),
            html.Div([html.Span("Max drawdown"), html.B(f"{risk['max_drawdown']:.2f}%")]),
        ]
    return html.Article(
        [
            html.Div(
                [html.I(), html.H2(asset["name"]), html.Code(asset["ticker"])],
                className="asset-name",
            ),
            html.Div(metrics, className="returns"),
            html.Div(details, className="risk"),
        ],
        className=f"asset {role}",
    )


def render_comparison(snapshot, error=None):
    if error or snapshot is None:
        return html.Div(
            [
                html.H2("Market data could not be loaded"),
                html.P(error or "No snapshot is available."),
                html.P("Try again or select Apple · Sample and load the offline data."),
            ],
            className="error-panel",
            role="alert",
        )
    rows = snapshot["instrument_base_100"]
    first = date.fromisoformat(rows[0]["date"]).strftime("%d %b %Y")
    last = date.fromisoformat(rows[-1]["date"]).strftime("%d %b %Y")
    growth = "peer" in snapshot
    heading = "Growth vs Value" if growth else "Apple vs S&P 500"
    return [
        html.Section(
            [
                html.Div(
                    [
                        html.P("US EQUITIES   /   PERFORMANCE & RISK", className="eyebrow"),
                        html.H1(heading),
                    ]
                ),
                html.Div(
                    [
                        html.Strong(f"{first} – {last}"),
                        html.Span(
                            f"{snapshot['lookback']}  ·  {snapshot['interval']}  ·  "
                            f"{len(rows)} common closes"
                        ),
                    ],
                    className="dates",
                ),
            ],
            className="headline",
        ),
        html.Div(
            [asset_card(snapshot, role) for role in market_roles(snapshot)], className="assets"
        ),
        html.Div(
            [
                html.Span(snapshot["provider"], className="source"),
                html.Span(
                    "Illustrative teaching prices"
                    if "APPROVED_SAMPLE" in snapshot["provider"]
                    else "Historical prices"
                ),
            ],
            className="data-note",
        ),
    ]


def period_options(sample):
    return [
        {
            "label": period.replace("mo", "m").upper(),
            "value": period,
            "disabled": sample and period != "1mo",
        }
        for period in LOOKBACKS
    ]


def controls(mode, period):
    return html.Div(
        [
            html.Div(
                [
                    html.Span("Comparison & source"),
                    dcc.RadioItems(
                        id="provider-select",
                        options=[{"label": item[0], "value": key} for key, item in MODES.items()],
                        value=mode,
                        className="segments",
                    ),
                ]
            ),
            html.Div(
                [
                    html.Span("Lookback"),
                    dcc.RadioItems(
                        id="period-select",
                        options=period_options(mode == "bloomberg"),
                        value=period,
                        className="segments",
                    ),
                ]
            ),
            html.Button("Load comparison", id="refresh-data", n_clicks=0),
        ],
        className="controls",
    )


def create_app(snapshot=None, provider="bloomberg", view="core", period="1mo"):
    """Build an isolated app. No user selection is written to a global variable."""
    app = Dash(
        __name__,
        title="MarketPulse · Market comparison",
        assets_folder=str(Path(__file__).with_name("assets")),
    )
    if provider == "bloomberg" and (view != "core" or period != "1mo"):
        raise ValueError("Select --provider yahoo for Growth vs Value or other periods.")
    mode = "growth-value" if view == "growth-value" else provider
    error = None
    if snapshot is None:
        snapshot, error = load_snapshot(mode, period)

    app.layout = html.Div(
        [
            html.Header(
                [
                    html.Div(
                        [
                            html.Div([html.I(), html.I(), html.I(), html.I()], className="mark"),
                            "MarketPulse",
                        ],
                        className="brand",
                    ),
                    html.Div(
                        [
                            html.Span("ESILV  /  G04 · T04", className="team"),
                            dcc.RadioItems(
                                id="theme-select",
                                options={"dark": "Dark", "light": "Light"},
                                value="dark",
                                className="segments",
                            ),
                        ],
                        className="header-controls",
                    ),
                ],
                className="topbar",
            ),
            html.Main(
                [
                    controls(mode, period),
                    dcc.Loading(
                        [
                            dcc.Store(id="market-snapshot", data=snapshot),
                            dcc.Store(id="market-error", data=error),
                            html.Div(
                                render_comparison(snapshot, error),
                                id="comparison",
                                **{"aria-live": "polite"},
                            ),
                            html.Section(
                                [
                                    html.Div(
                                        [
                                            html.H2("Price history"),
                                            dcc.RadioItems(
                                                id="chart-select",
                                                options={k: v[0] for k, v in CHARTS.items()},
                                                value="base_100",
                                                className="segments",
                                            ),
                                        ],
                                        className="chart-head",
                                    ),
                                    html.P(CHARTS["base_100"][1], id="chart-caption"),
                                    html.Div(
                                        dcc.Graph(
                                            id="comparison-chart",
                                            responsive=True,
                                            config={
                                                "displaylogo": False,
                                                "scrollZoom": False,
                                                "modeBarButtonsToRemove": ["select2d", "lasso2d"],
                                            },
                                        ),
                                        className="plot-frame",
                                    ),
                                ],
                                id="chart-panel",
                                hidden=not snapshot,
                            ),
                        ],
                        type="circle",
                        color="#2cc3a4",
                        target_components={"market-snapshot": "data", "comparison-chart": "figure"},
                        delay_show=150,
                        overlay_style={"visibility": "visible", "opacity": 0.32},
                    ),
                    html.Footer(
                        [
                            html.Span(
                                "Daily closes · Dividends excluded · "
                                "Volatility annualized over 252 sessions"
                            ),
                            html.Span("Drag to zoom · Double-click to reset"),
                        ]
                    ),
                ]
            ),
        ],
        id="app-shell",
        **{"data-theme": "dark"},
    )

    @app.callback(
        Output("period-select", "options"),
        Output("period-select", "value"),
        Input("provider-select", "value"),
        State("period-select", "value"),
    )
    def available_periods(selected, current):
        sample = selected == "bloomberg"
        return period_options(sample), "1mo" if sample else current

    @app.callback(
        Output("market-snapshot", "data"),
        Output("market-error", "data"),
        Input("refresh-data", "n_clicks"),
        State("provider-select", "value"),
        State("period-select", "value"),
        prevent_initial_call=True,
        running=[(Output("refresh-data", "disabled"), True, False)],
    )
    def refresh_snapshot(_clicks, selected, window):
        return load_snapshot(selected, window)

    @app.callback(
        Output("comparison", "children"),
        Output("chart-panel", "hidden"),
        Input("market-snapshot", "data"),
        Input("market-error", "data"),
    )
    def render_snapshot(data, data_error):
        return render_comparison(data, data_error), not data or bool(data_error)

    @app.callback(
        Output("comparison-chart", "figure"),
        Output("chart-caption", "children"),
        Output("app-shell", "data-theme"),
        Input("market-snapshot", "data"),
        Input("theme-select", "value"),
        Input("chart-select", "value"),
    )
    def render_chart(data, theme, chart):
        if not data:
            return {}, "", theme
        if "instrument_risk" not in data:
            chart = "base_100"
        return comparison_figure(data, theme, chart), CHARTS[chart][1], theme

    return app


def main(argv=None):
    parser = argparse.ArgumentParser(description="MarketPulse Dash dashboard")
    add_market_options(parser)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8050)
    args = parser.parse_args(argv)
    try:
        dashboard = create_app(provider=args.provider, view=args.view, period=args.period)
    except ValueError as exc:
        parser.error(str(exc))
    dashboard.run(debug=False, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
else:
    app = create_app()
