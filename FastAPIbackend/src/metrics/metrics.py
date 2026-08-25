from prometheus_client import Histogram


# Время полной рассылки всем участникам
broadcast_duration = Histogram(
    "ws_broadcast_duration_seconds",
    "Time spent broadcasting websocket messages to all participants",
    ["stage"],
    buckets=(
        0.01,
        0.05,
        0.1,
        0.25,
        0.5,
        1,
        2,
        5,
        10
    )
)


# Время вычислений до рассылки.
tick_compute_duration = Histogram(
    "interactive_tick_compute_duration_seconds",
    "Tick compute duration without broadcast",
    ["stage"],
    buckets=(
        0.001,
        0.01,
        0.05,
        0.1,
        0.25,
        0.5,
        1,
    )
)