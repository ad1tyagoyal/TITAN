import polars as pl

candles_data_schema = pl.Struct([
    pl.Field("epoch_time", pl.Int64),
    pl.Field("open", pl.Float64),
    pl.Field("high", pl.Float64),
    pl.Field("low", pl.Float64),
    pl.Field("close", pl.Float64),
    pl.Field("volume", pl.Int64),
])

history_data_schema = {
    "symbol": pl.String,
    "candles_data": pl.List(candles_data_schema)
}
