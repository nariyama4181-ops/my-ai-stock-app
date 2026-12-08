import numpy as np
import pandas as pd
import pytest

import daily_batch


def make_df(seed=42, n=90, drift=0.0):
    rng = np.random.default_rng(seed)
    close = 1000 + np.cumsum(rng.normal(drift, 9, n))
    return pd.DataFrame(
        {"Close": close, "Volume": rng.integers(700, 1800, n).astype(float)}
    )


def test_insight_returns_text():
    out = daily_batch.generate_dynamic_insight("テスト銘柄", make_df())
    assert isinstance(out, str)
    assert len(out) > 10
    assert "解析エラー" not in out


def test_broadcast_without_token_does_not_post(monkeypatch):
    def fake_post(*args, **kwargs):
        raise AssertionError("requests.post must not be called without LINE_TOKEN")

    monkeypatch.setattr(daily_batch.requests, "post", fake_post)
    monkeypatch.setattr(daily_batch, "LINE_TOKEN", "")
    daily_batch.broadcast_line("テストメッセージ")


def test_run_daily_scan_with_fake_download(monkeypatch):
    def fake_download(tickers, period="1y", progress=False, **kwargs):
        frames = {
            t: make_df(seed=100 + i, drift=(i % 5 - 2) * 0.6)
            for i, t in enumerate(tickers)
        }
        data = pd.concat(frames, axis=1)
        data.columns = data.columns.swaplevel(0, 1)
        return data

    monkeypatch.setattr(daily_batch.yf, "download", fake_download)
    report = daily_batch.run_daily_scan()
    assert "TOP 10" in report
    assert len(report) > 100
