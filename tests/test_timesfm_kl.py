"""Pruebas de experiments.timesfm.kl: divergencias, histogramas y seleccion de grupos."""
import numpy as np
import pandas as pd

from experiments.timesfm import kl


def test_identical_histograms_have_zero_divergence():
    counts = np.array([5, 10, 0, 3])
    out = kl.divergences(counts, counts)
    assert out["kl_obs_method"] == 0 and out["kl_method_obs"] == 0 and out["jsd"] == 0


def test_divergence_is_positive_and_asymmetric():
    a, b = np.array([50, 5, 1, 0]), np.array([5, 20, 20, 10])
    out = kl.divergences(a, b)
    assert out["kl_obs_method"] > 0 and out["jsd"] > 0
    assert out["kl_obs_method"] != out["kl_method_obs"]


def test_jsd_is_bounded_by_ln2():
    out = kl.divergences(np.array([1000, 0, 0]), np.array([0, 0, 1000]))
    assert 0 < out["jsd"] <= np.log(2)


def test_hist_counts_everything_and_reports_out_of_range():
    values = np.array([-25.0, -20.0, 0.0, 49.95, 50.0, 60.0])
    counts, out = kl._hist(values, 0.5)
    assert counts.sum() == len(values)
    assert out == 3  # -25, 50.0 y 60; -20 queda dentro
    assert counts[0] == 2  # -25 se pliega al primer bin junto con -20


def test_group_masks_split_tier_and_zone():
    frame = pd.DataFrame({"ID": [1, 1, 2, 3], "FECHA": pd.to_datetime(["2013-01-01", "2013-02-01", "2013-01-05", "2013-03-01"])})
    tier = pd.Series({1: "within", 2: "near", 3: "unsupported"})
    zone = pd.Series({1: 5, 2: 0, 3: 0})
    masks = kl.group_masks(frame, tier, zone)
    assert masks["tier|within"].sum() == 2 and masks["zona|selva A (r) A'"].sum() == 2
    assert masks["zona|resto"].sum() == 2 and masks["mes|01"].sum() == 2


def test_compute_prefers_the_closer_method():
    rng = np.random.default_rng(0)
    obs = rng.normal(20, 5, 20000)
    frame = pd.DataFrame({"ID": 1, "FECHA": pd.Timestamp("2013-01-01"), "obs": obs,
                          "palacios": obs + rng.normal(3, 1, obs.size), "timesfm": obs + rng.normal(0, 1, obs.size)})
    table, hist = kl.compute(frame, pd.Series({1: "within"}), pd.Series({1: 0}))
    t = table[(table.group == "todo") & (table.bin_width == "0.1")].set_index("method")
    assert t.loc["timesfm", "kl_obs_method"] < t.loc["palacios", "kl_obs_method"]
    assert hist[["obs", "palacios", "timesfm"]].sum().tolist() == [20000] * 3


# --------------------------------------------------------------------------- issue #9 (tdew-214.20)

def _two_decimal_grid() -> np.ndarray:
    """Todos los valores con dos decimales en [-20, 50), en centesimas enteras."""
    return np.arange(int(kl.LO * 100), int(kl.HI * 100), dtype=np.int64)


def _expected_bin(cents: np.ndarray, width: float) -> np.ndarray:
    """Bin esperado con aritmetica entera: sin error de redondeo."""
    return (cents - int(kl.LO * 100)) // int(round(width * 100))


def _write_pairs(tmp_path, obs_f32: np.ndarray):
    import pyarrow as pa
    import pyarrow.parquet as pq

    n = len(obs_f32)
    ids = np.arange(n, dtype=np.int64)
    fecha = pd.Timestamp("2013-01-01")
    pal = pa.table({"ID": ids, "FECHA": pa.array([fecha] * n), "TD_obs": obs_f32.astype(np.float32),
                    "pred_tuned": np.linspace(0, 30, n), "pred_clim": np.linspace(0, 30, n),
                    "zone_id": np.zeros(n, dtype=np.int64)})
    tfm = pa.table({"ID": ids, "FECHA": pa.array([fecha] * n), "pred": np.linspace(0, 30, n).astype(np.float32)})
    pq.write_table(pal, tmp_path / "pal.parquet")
    pq.write_table(tfm, tmp_path / "tfm.parquet")
    return tmp_path / "pal.parquet", tmp_path / "tfm.parquet"


def test_load_pairs_rounds_obs_to_two_decimals_in_float64(tmp_path):
    cents = _two_decimal_grid()
    obs32 = (cents / 100).astype(np.float32)
    frame = kl.load_pairs(*_write_pairs(tmp_path, obs32))
    assert frame["obs"].dtype == np.float64
    np.testing.assert_array_equal(frame["obs"].to_numpy(), np.round(obs32.astype("float64"), 2))
    np.testing.assert_array_equal(frame["obs"].to_numpy(), cents / 100)


def test_obs_precision_round_trip_distinguishes_centimes_from_thousandths():
    obs = np.array([-14.75, 19.9, 19.899, 46.47], dtype=np.float32)
    round_trip = kl.round_obs(obs).astype(obs.dtype)
    np.testing.assert_array_equal(round_trip == obs, [True, True, False, True])


def test_float32_obs_on_edges_land_in_their_bin(tmp_path):
    """TD_obs llega en float32 con dos decimales; 19,9 se guarda como 19,8999996 y caia un bin abajo."""
    cents = _two_decimal_grid()
    frame = kl.load_pairs(*_write_pairs(tmp_path, (cents / 100).astype(np.float32)))
    for width in (kl.BIN_FINE, kl.BIN_COARSE):
        nb = len(kl._edges(width)) - 1
        counts, out = kl._hist(frame["obs"].to_numpy(), width)
        expected = np.bincount(_expected_bin(cents, width), minlength=nb)
        assert out == 0
        np.testing.assert_array_equal(counts, expected)
        np.testing.assert_array_equal(kl.bin_index(frame["obs"].to_numpy(), width), _expected_bin(cents, width))


def test_float64_nominal_values_on_edges_land_in_their_bin():
    """Con el decimal nominal en float64, floor((x - LO) / 0,1) tambien fallaba (39,9 / 0,1 = 398,99...)."""
    cents = _two_decimal_grid()
    for width in (kl.BIN_FINE, kl.BIN_COARSE):
        nb = len(kl._edges(width)) - 1
        counts, _ = kl._hist(cents / 100, width)
        np.testing.assert_array_equal(counts, np.bincount(_expected_bin(cents, width), minlength=nb))


def test_values_at_or_above_hi_go_to_last_bin_without_extra_bin():
    values = np.array([49.95, 49.99, 50.0, 50.0, 60.0, np.inf, -np.inf, -25.0, -20.0])
    for width in (kl.BIN_FINE, kl.BIN_COARSE):
        nb = len(kl._edges(width)) - 1
        counts, out = kl._hist(values, width)
        assert len(counts) == nb
        assert counts.sum() == len(values)
        assert out == 6  # 50, 50, 60, inf, -inf, -25
        assert counts[-1] == 6 and counts[0] == 3
        idx = kl.bin_index(values, width)
        assert idx.min() >= 0 and idx.max() == nb - 1


def test_float32_values_at_hi_go_to_last_bin():
    values = np.array([50.0, 55.5], dtype=np.float32)
    for width in (kl.BIN_FINE, kl.BIN_COARSE):
        counts, out = kl._hist(values, width)
        assert len(counts) == len(kl._edges(width)) - 1 and counts[-1] == 2 and out == 2


def test_nan_is_rejected_with_clear_error():
    import pytest

    for width in (kl.BIN_FINE, kl.BIN_COARSE):
        with pytest.raises(ValueError, match="NaN"):
            kl._hist(np.array([1.0, np.nan, 3.0]), width)
        with pytest.raises(ValueError, match="NaN"):
            kl.bin_index(np.array([np.nan], dtype=np.float32), width)


def test_predictions_are_not_rounded_by_hist():
    """TimesFM y Palacios son continuas: 19,899 queda en el bin de [19,8, 19,9), no se redondea a 19,9."""
    counts, _ = kl._hist(np.array([19.899, 19.8999996], dtype=np.float64), kl.BIN_FINE)
    lo = kl._edges(kl.BIN_FINE)[np.flatnonzero(counts)]
    assert lo.tolist() == [19.8]


def test_load_pairs_does_not_round_predictions(tmp_path):
    """Solo el obs se redondea al cargar; una prediccion 19,899 sigue en [19,8, 19,9)."""
    import pyarrow as pa
    import pyarrow.parquet as pq

    fecha = pa.array([pd.Timestamp("2013-01-01")] * 2)
    pq.write_table(pa.table({"ID": np.arange(2), "FECHA": fecha,
                             "TD_obs": np.array([19.9, 19.9], dtype=np.float32),
                             "pred_tuned": np.array([19.899, 19.8999996])}), tmp_path / "pal.parquet")
    pq.write_table(pa.table({"ID": np.arange(2), "FECHA": fecha,
                             "pred": np.array([19.899, 19.8999996], dtype=np.float32)}), tmp_path / "tfm.parquet")
    frame = kl.load_pairs(tmp_path / "pal.parquet", tmp_path / "tfm.parquet")
    np.testing.assert_array_equal(frame["obs"].to_numpy(), [19.9, 19.9])
    np.testing.assert_array_equal(frame["palacios"].to_numpy(), [19.899, 19.8999996])
    np.testing.assert_array_equal(frame["timesfm"].to_numpy(), np.array([19.899, 19.8999996], dtype=np.float32))
    assert frame["timesfm"].dtype == np.float32
    for col in ("palacios", "timesfm"):
        assert kl.bin_index(frame[col].to_numpy(), kl.BIN_FINE).tolist() == [398, 398]
    assert kl.bin_index(frame["obs"].to_numpy(), kl.BIN_FINE).tolist() == [399, 399]
