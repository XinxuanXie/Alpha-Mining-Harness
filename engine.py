# engine.py — 计算引擎
# 职责：读数据、备好宽表，按公式算因子值，做公式检查。只算不判，不算指标。
# 本文件不调用模型。运行顺序自上而下：参数 → 读数据 → 算公式 → 检查 → 自检。

import ast
import os

import numpy as np
import pandas as pd

# ============================================================
# 参数（本文件内部固定值）
# ============================================================
BASE = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE, "data", "panel.parquet")
SEC_PATH = os.path.join(BASE, "data", "securities.parquet")
MEMB_PATH = os.path.join(BASE, "data", "membership_intervals.parquet")
BENCH_PATH = os.path.join(BASE, "data", "spy_benchmark.parquet")
PRECOMP_PATH = os.path.join(BASE, "data", "precomp_fields.parquet")
FUND_PATH = os.path.join(BASE, "data", "fundamentals.parquet")
FORM4_PATH = os.path.join(BASE, "data", "form4.parquet")
FORM4_FIELDS = ["insider_net_buy_90d", "insider_net_buy_180d",
                "insider_buy_share_90d", "insider_cluster_buy_90d",
                "insider_sell_intensity_90d", "insider_buy_count_90d",
                "insider_sell_count_90d"]  # Form 4 内部人字段（日频滚动值，见 _load_form4）
FUND_FIELDS = ["revenue", "net_income", "total_assets", "book_equity", "rnd",
               "op_income", "capex", "cash", "lt_debt", "shares_out",
               "st_debt", "cfo", "current_assets", "current_liabilities",
               "cogs"]  # EDGAR 基本面字段（季度财报数，见 _load_fundamentals）
# 程序自算的派生字段（经典库公式直接引用，见 _derived_fields；只用当日及以前数据）
DERIVED_FIELDS = ["adv5", "adv10", "adv15", "adv20", "adv30", "adv40", "adv50", "adv60", "adv180",
                  "月成交量", "vw", "典型价", "月收益", "去年同月月收益", "市场三日收益",
                  "上涨日涨幅", "下跌日跌幅", "上涨幅", "下跌幅",
                  "典型价上涨日资金流", "典型价下跌日资金流",
                  "真实波幅", "振幅", "OBV", "已实现方差", "双幂变差", "DX", "α", "买压",
                  "时间序号", "个股在面板中首次出现以来的月数", "换手率"]
LOAD_END = "2016-12-31"   # 数据加载截止日（回测脚本按数据段改这个值）
ID_COL = "permno"          # 股票标识列
FIELDS = ["open", "high", "low", "close", "volume", "mktcap", "mktret",
          "ivol20", "resid_ret", "returns"] + FUND_FIELDS + FORM4_FIELDS + DERIVED_FIELDS  # 公式可用字段（mktret 为市场收益；ivol20、resid_ret 为程序预计算的市场模型残差类字段，窗口固定 20 日；returns 为日收益率 close/delay(close,1)-1，程序派生；其余 15 个为 EDGAR 基本面字段；派生字段见 DERIVED_FIELDS）
MIN_STOCKS = 10            # 当日参与 IC 计算的股票少于此数，当日 IC 记缺失
SECTOR_OF = {}             # permno（int）→ GICS 行业名；load_wide 时填充

# ============================================================
# 读数据：把行情表按字段拆成宽表（行=交易日，列=股票）
# 成分口径：只保留落在 S&P 500 成分区间内的股票-日，区间外置缺失
# ============================================================
def load_wide():
    df = pd.read_parquet(DATA_PATH, filters=[("date", "<=", pd.Timestamp(LOAD_END))])
    df = df.sort_values(["date", ID_COL])
    wide = {}
    for f in ("open", "high", "low", "close", "volume", "mktcap"):
        wide[f] = df.pivot(index="date", columns=ID_COL, values=f)
    close = wide["close"]
    memb = pd.read_parquet(MEMB_PATH)
    by_permno = {int(p): g for p, g in memb.groupby(ID_COL)}
    mask = pd.DataFrame(False, index=close.index, columns=close.columns)
    for col in close.columns:
        g = by_permno.get(int(col))
        if g is None:
            continue
        inside = pd.Series(False, index=close.index)
        for s, e in zip(g["start_date"], g["end_date"]):
            end = pd.Timestamp.max.normalize() if pd.isna(e) else e
            inside |= (close.index >= s) & (close.index <= end)
        mask[col] = inside
    for f in ("open", "high", "low", "close", "volume", "mktcap"):
        wide[f] = wide[f].where(mask)
    # 基本面字段：与行情字段同口径（成分期内才有值，服从 LOAD_END）
    for f, w in _load_fundamentals(close, mask).items():
        wide[f] = w
    # Form 4 内部人字段：同口径（成分期内才有值，服从 LOAD_END），但不前向填充
    for f, w in _load_form4(close, mask).items():
        wide[f] = w
    # 派生字段：日收益率（以前一日收盘为基准；成分区间外的前一日记缺失，收益随之缺失）
    wide["returns"] = wide["close"] / wide["close"].shift(1) - 1
    bench = pd.read_parquet(BENCH_PATH, filters=[("date", "<=", pd.Timestamp(LOAD_END))])
    mkt = bench.set_index("date")["vwretd"].reindex(close.index)
    wide["mktret"] = pd.DataFrame(
        np.repeat(mkt.to_numpy()[:, None], len(close.columns), axis=1),
        index=close.index, columns=close.columns)
    sec = pd.read_parquet(SEC_PATH)
    SECTOR_OF.clear()
    for permno, name in zip(sec[ID_COL], sec["sector_name"]):
        if isinstance(name, str) and name:
            SECTOR_OF[int(permno)] = name
    ivol, resid = _precomp_fields(close, wide["mktret"])
    wide["ivol20"] = ivol.where(mask)
    wide["resid_ret"] = resid.where(mask)
    for f, w in _derived_fields(wide, mask).items():
        wide[f] = w
    return wide

def _load_fundamentals(close, mask):
    """读基本面长表（data/fundamentals.parquet）并转成宽表：
    列为 date、permno、15 个基本面字段，外加 15 个 filed 日期列（此处忽略，只用数值列）。
    值是季度财报数、对齐时已按 filed 披露日期往后填充；此处再按日历向前填充一次，
    使稀疏的披露日行也能对齐到每个交易日（文件本身已是日频时填充无作用）。
    口径与行情字段一致：只服从 LOAD_END（读时过滤），只在成分期内有值（mask 过滤）。
    文件缺失时直接报错，不静默跳过——基本面字段一旦进公式清单就必须真实存在。"""
    if not os.path.exists(FUND_PATH):
        raise FileNotFoundError(
            f"基本面数据缺失：{FUND_PATH} 不存在；含基本面字段的公式无法计算，"
            "请先按 SKILL.md 环境一节生成 data/fundamentals.parquet")
    fund = pd.read_parquet(FUND_PATH, filters=[("date", "<=", pd.Timestamp(LOAD_END))])
    if ID_COL not in fund.columns:
        raise ValueError(f"基本面数据缺列：{FUND_PATH} 缺少标识列 {ID_COL}")
    missing = [f for f in FUND_FIELDS if f not in fund.columns]
    if missing:
        raise ValueError(f"基本面数据缺列：{FUND_PATH} 缺少字段 {missing}")
    fund = fund.sort_values(["date", ID_COL])
    wide = {}
    for f in FUND_FIELDS:
        w = fund.pivot(index="date", columns=ID_COL, values=f)
        w = w.reindex(index=close.index, columns=close.columns).ffill()
        wide[f] = w.where(mask)
    return wide

def _load_form4(close, mask):
    """读 Form 4 内部人字段长表（data/form4.parquet）并转成宽表：
    列为 date、permno 与 7 个内部人字段，行与 panel 2010–2019 子集逐行对齐。
    字段已是日频滚动值（90/180 日历日窗口），可用日为申报日后首个交易日，
    只含可用日不晚于当日的信息。此处不做前向填充——填充会把 2019 年末的
    值带进 2020 年以后并跨越缺口；未映射 CIK 的股票为缺失，已映射但窗口
    内无交易时金额/计数为 0（买入占比无交易时为缺失）。口径与行情字段
    一致：服从 LOAD_END，只在成分期内有值。文件缺失时直接报错。"""
    if not os.path.exists(FORM4_PATH):
        raise FileNotFoundError(
            f"Form 4 数据缺失：{FORM4_PATH} 不存在；含内部人字段的公式无法计算，"
            "请把 form4_aligned.parquet 放到 data/form4.parquet")
    f4 = pd.read_parquet(FORM4_PATH, filters=[("date", "<=", pd.Timestamp(LOAD_END))])
    if ID_COL not in f4.columns:
        raise ValueError(f"Form 4 数据缺列：{FORM4_PATH} 缺少标识列 {ID_COL}")
    missing = [f for f in FORM4_FIELDS if f not in f4.columns]
    if missing:
        raise ValueError(f"Form 4 数据缺列：{FORM4_PATH} 缺少字段 {missing}")
    f4 = f4.sort_values(["date", ID_COL])
    wide = {}
    for f in FORM4_FIELDS:
        w = f4.pivot(index="date", columns=ID_COL, values=f)
        w = w.reindex(index=close.index, columns=close.columns)
        wide[f] = w.where(mask)
    return wide

def _precomp_fields(close, mktret):
    """预计算市场模型残差类字段（窗口固定 20 日，只用当日及以前数据）：
    ivol20 = 个股日收益对市场收益滚动回归的残差标准差（特质波动）；
    resid_ret = 当日残差收益（个股收益减窗口内拟合值）。
    结果缓存到 data/precomp_fields.parquet，缓存存在时直接读。"""
    if os.path.exists(PRECOMP_PATH):
        cached = pd.read_parquet(PRECOMP_PATH)
        ivol = cached.pivot(index="date", columns=ID_COL, values="ivol20")
        resid = cached.pivot(index="date", columns=ID_COL, values="resid_ret")
        return (ivol.reindex(index=close.index, columns=close.columns),
                resid.reindex(index=close.index, columns=close.columns))
    r = close / close.shift(1) - 1
    w = 20
    mean_r = r.rolling(w, min_periods=w).mean()
    mean_m = mktret.rolling(w, min_periods=w).mean()
    var_r = r.rolling(w, min_periods=w).var()
    var_m = mktret.rolling(w, min_periods=w).var()
    cov = r.rolling(w, min_periods=w).cov(mktret)
    beta = cov / var_m
    alpha = mean_r - beta * mean_m
    resid_var = (var_r - beta ** 2 * var_m).clip(lower=0)
    ivol = np.sqrt(resid_var)
    resid = r - (alpha + beta * mktret)
    try:
        long = pd.DataFrame({
            "date": np.repeat(close.index.to_numpy(), len(close.columns)),
            ID_COL: np.tile(close.columns.to_numpy(), len(close.index)),
            "ivol20": ivol.to_numpy().ravel(),
            "resid_ret": resid.to_numpy().ravel()})
        long.to_parquet(PRECOMP_PATH, index=False)
    except Exception:
        pass
    return ivol, resid

def _compute_dx(high, low, close, tr, mask):
    """方向运动指数 DX：+DM/-DM 经 EMA(14) 平滑成 +DI/-DI 后合成。
    +DM/-DM 为方向 movement；真实波幅 tr 由调用方传入。只用当日及以前数据。"""
    prev_high = high.shift(1)
    prev_low = low.shift(1)
    up_move = high - prev_high
    down_move = prev_low - low
    plus_dm = up_move.where((up_move > down_move) & (up_move > 0), 0.0).where(up_move.notna() & down_move.notna())
    minus_dm = down_move.where((down_move > up_move) & (down_move > 0), 0.0).where(up_move.notna() & down_move.notna())
    def ema(s):
        out = s.ewm(span=14, adjust=False, min_periods=14).mean()
        valid = s.notna().rolling(14, min_periods=14).sum() == 14
        return out.where(valid)
    atr = ema(tr)
    plus_di = 100 * ema(plus_dm) / atr
    minus_di = 100 * ema(minus_dm) / atr
    denom = plus_di + minus_di
    dx = 100 * (plus_di - minus_di).abs() / denom
    return dx.where((denom > 0) & atr.notna()).where(mask)

def _compute_cs_alpha(high, low, mask):
    """Corwin-Schultz α：由连续两日（当日与前一日）高低价合成。
    β=[ln(H/L)]^2 两日和，γ=[ln(max(H)/min(L))]^2，α=(√(2β)-√β)/(3-2√2)-√(γ/(3-2√2))。"""
    hl = np.log(high / low)
    beta = hl ** 2 + hl.shift(1) ** 2
    hmax = pd.DataFrame(np.maximum(high.to_numpy(), high.shift(1).to_numpy()),
                        index=high.index, columns=high.columns)
    lmin = pd.DataFrame(np.minimum(low.to_numpy(), low.shift(1).to_numpy()),
                        index=low.index, columns=low.columns)
    gamma = np.log(hmax / lmin) ** 2
    k = 3 - 2 * np.sqrt(2)
    alpha = (np.sqrt(2 * beta) - np.sqrt(beta)) / k - np.sqrt(gamma / k)
    return alpha.where(mask)

def _months_since_first(close, mask):
    """个股在面板中首次出现以来的月数（日历月，自首次出现当月起算）。"""
    out = pd.DataFrame(np.nan, index=close.index, columns=close.columns)
    for col in close.columns:
        s = close[col]
        f = s.first_valid_index()
        if f is None:
            continue
        out[col] = (close.index.year - f.year) * 12 + (close.index.month - f.month)
    return out.where(mask)

def _derived_fields(wide, mask):
    """程序自算的派生字段（经典库公式直接引用）：成交量均值、典型价、月收益、涨跌幅、
    真实波幅、DX、Corwin-Schultz α、买压、时间序号、上市月数等。
    全部只用当日及以前数据（无未来信息），只在成分期内有值（mask 过滤）。"""
    close = wide["close"]
    high = wide["high"]
    low = wide["low"]
    volume = wide["volume"]
    mktret = wide["mktret"]
    returns = wide["returns"]
    out = {}
    for n in (5, 10, 15, 20, 30, 40, 50, 60, 180):
        out[f"adv{n}"] = volume.rolling(n, min_periods=n).mean().where(mask)
    out["月成交量"] = volume.rolling(21, min_periods=21).sum().where(mask)
    typ = (high + low + close) / 3
    out["vw"] = typ.where(mask)
    out["典型价"] = typ.where(mask)
    mret = close / close.shift(21) - 1
    out["月收益"] = mret.where(mask)
    out["去年同月月收益"] = mret.shift(252).where(mask)
    mkt = mktret.iloc[:, 0]
    m3 = (1 + mkt).rolling(3, min_periods=3).apply(lambda w: w.prod() - 1, raw=True)
    out["市场三日收益"] = pd.DataFrame(
        np.repeat(m3.to_numpy()[:, None], len(close.columns), axis=1),
        index=close.index, columns=close.columns).where(mask)
    out["上涨日涨幅"] = returns.clip(lower=0).where(mask)
    out["下跌日跌幅"] = (-returns).clip(lower=0).where(mask)
    up = close - close.shift(1)
    out["上涨幅"] = up.clip(lower=0).where(mask)
    out["下跌幅"] = (-up).clip(lower=0).where(mask)
    dtyp = typ - typ.shift(1)
    mf = typ * volume
    out["典型价上涨日资金流"] = mf.where(dtyp > 0, 0.0).where(dtyp.notna()).where(mask)
    out["典型价下跌日资金流"] = mf.where(dtyp < 0, 0.0).where(dtyp.notna()).where(mask)
    prev_close = close.shift(1)
    tr = pd.DataFrame(np.maximum.reduce([
        (high - low).to_numpy(),
        (high - prev_close).abs().to_numpy(),
        (low - prev_close).abs().to_numpy()]),
        index=close.index, columns=close.columns)
    out["真实波幅"] = tr.where(mask)
    out["振幅"] = ((high - low) / close).where(mask)
    out["OBV"] = (np.sign(returns) * volume).cumsum().where(mask)
    out["已实现方差"] = (returns ** 2).rolling(20, min_periods=20).sum().where(mask)
    out["双幂变差"] = (np.pi / 2 * (returns.abs() * returns.shift(1).abs()).rolling(20, min_periods=20).sum()).where(mask)
    out["DX"] = _compute_dx(high, low, close, tr, mask)
    out["α"] = _compute_cs_alpha(high, low, mask)
    out["买压"] = (close - pd.DataFrame(np.minimum(low.to_numpy(), prev_close.to_numpy()),
        index=close.index, columns=close.columns)).where(mask)
    tdx = pd.DataFrame(np.repeat(np.arange(len(close.index))[:, None], len(close.columns), axis=1),
        index=close.index, columns=close.columns, dtype=float)
    out["时间序号"] = tdx.where(mask)
    out["个股在面板中首次出现以来的月数"] = _months_since_first(close, mask)
    out["换手率"] = (volume * close / wide["mktcap"]).where(mask)
    return out

# ============================================================
# 算公式：表达式只能用算子清单中的算子与二十个字段
# 缺失规则：任一算子所需位置输入缺失，输出缺失；时序窗口缺一日，输出缺失
# ============================================================
def _rank_cs(x):
    # 截面排名：(名次-1)/(股票数-1)，并列取平均名次，缺失不参与
    n = x.notna().sum(axis=1)
    r = x.rank(axis=1, method="average")
    out = (r - 1).div(n - 1, axis=0)
    return out.where(n >= 2)

def _ts_rank(x, d):
    score = pd.DataFrame(0.0, index=x.index, columns=x.columns)
    valid = x.notna().rolling(d, min_periods=d).sum() == d
    for j in range(1, d):
        prev = x.shift(j)
        score = score + (prev < x).astype(float) + 0.5 * (prev == x).astype(float)
    out = score / (d - 1)
    return out.where(valid)

def _ts_corr(x, y, d):
    out = x.rolling(d, min_periods=d).corr(y)
    valid = (x.notna() & y.notna()).rolling(d, min_periods=d).sum() == d
    return out.where(valid)

def _gt(a, b):
    out = (a > b) * 1.0
    mask = a.notna() if hasattr(a, "notna") else None
    if hasattr(b, "notna"):
        mask = b.notna() if mask is None else mask & b.notna()
    return out.where(mask) if mask is not None and hasattr(out, "where") else out

def _rank_sector(x):
    if not SECTOR_OF:
        raise ValueError("行业数据不可用，无法使用 rank_sector")
    out = pd.DataFrame(np.nan, index=x.index, columns=x.columns)
    names = {SECTOR_OF.get(int(c)) for c in x.columns} - {None}
    for name in names:
        cols = [c for c in x.columns if SECTOR_OF.get(int(c)) == name]
        out[cols] = _rank_cs(x[cols])
    return out

def _sector_mean(x):
    if not SECTOR_OF:
        raise ValueError("行业数据不可用，无法使用 sector_mean")
    out = pd.DataFrame(np.nan, index=x.index, columns=x.columns)
    names = {SECTOR_OF.get(int(c)) for c in x.columns} - {None}
    for name in names:
        cols = [c for c in x.columns if SECTOR_OF.get(int(c)) == name]
        m = x[cols].mean(axis=1).to_numpy()
        out[cols] = np.repeat(m[:, None], len(cols), axis=1)
    return out

def _sign(a):
    if hasattr(a, "sub"):
        return (a > 0) * 1.0 - (a < 0) * 1.0
    return float(np.sign(a))

def _sqrt(a):
    if hasattr(a, "where"):
        return np.sqrt(a.where(a >= 0))
    return float(np.sqrt(a)) if a >= 0 else float("nan")

def _inverse(a):
    if hasattr(a, "replace"):
        return (1.0 / a).replace([np.inf, -np.inf], np.nan)
    return 1.0 / a if a else float("nan")

def _power(a, p):
    with np.errstate(invalid="ignore", divide="ignore", over="ignore"):
        if hasattr(a, "pow"):
            return a.pow(p)
        return float(np.power(a, p))

def _signed_power(a, p):
    if hasattr(a, "abs"):
        return _sign(a) * a.abs().pow(p)
    return float(np.sign(a) * (abs(a) ** p))

def _zscore(x):
    m = x.mean(axis=1)
    s = x.std(axis=1)
    out = x.sub(m, axis=0).div(s, axis=0)
    return out.where((s > 0) & (x.notna().sum(axis=1) >= 2))

def _winsorize(x):
    lo = x.quantile(0.01, axis=1)
    hi = x.quantile(0.99, axis=1)
    return x.clip(lower=lo, upper=hi, axis=0)

def _resid_cs(a, b):
    # 逐日截面一元回归 a ~ b 取残差；任一缺失记缺失，有效股票不足或 b 无方差记缺失
    mask = a.notna() & b.notna()
    af = a.where(mask).fillna(0.0)
    bf = b.where(mask).fillna(0.0)
    n = mask.sum(axis=1).astype(float)
    ma = af.sum(axis=1) / n
    mb = bf.sum(axis=1) / n
    da = (af - ma.values[:, None]).where(mask, 0.0)
    db = (bf - mb.values[:, None]).where(mask, 0.0)
    var = (db * db).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        beta = (da * db).sum(axis=1) / var
    out = da - beta.values[:, None] * db
    ok = (n >= MIN_STOCKS) & (var > 0)
    return out.where(mask & ok.values[:, None])

def _where(c, a, b):
    cond = c > 0
    if hasattr(cond, "values"):
        # c 是 DataFrame：逐格选择，a、b 可为 DataFrame 或标量
        av = a.values if hasattr(a, "values") else a
        bv = b.values if hasattr(b, "values") else b
        return pd.DataFrame(np.where(cond.values, av, bv),
                            index=c.index, columns=c.columns)
    return a if cond else b

def _ts_arg_extreme(x, d, want_max):
    # 距窗口内极值出现位置的天数（0 表示就在当日）；窗口含缺失记缺失
    def f(w):
        if np.isnan(w).any():
            return np.nan
        idx = int(np.argmax(w)) if want_max else int(np.argmin(w))
        return float(len(w) - 1 - idx)
    return x.rolling(d, min_periods=d).apply(f, raw=True)

def _ts_beta(a, b, d):
    cov = a.rolling(d, min_periods=d).cov(b)
    var = b.rolling(d, min_periods=d).var()
    out = cov / var
    valid = (a.notna() & b.notna()).rolling(d, min_periods=d).sum() == d
    return out.where(valid & (var > 0))

def _ts_quantile(x, d, q):
    # 过去 d 日（含当日）的 q 分位（q 在 [0, 1] 内）；窗口须满 d 日
    return x.rolling(d, min_periods=d).quantile(q)

def _ts_cov(x, y, d):
    # 过去 d 日两序列的协方差；两序列须 d 日全不缺
    out = x.rolling(d, min_periods=d).cov(y)
    valid = (x.notna() & y.notna()).rolling(d, min_periods=d).sum() == d
    return out.where(valid)

def _ts_downbeta(a, b, d):
    # 下行 beta：Cov(a, b | b<0) / Var(b | b<0)，过去 d 日（b 为市场收益时即 Ang/Chen/Xing 2006 的 downside beta，阈值取 0）；
    # 0 填充法：下行日取原值、其余日取 0，再以 ts_sum 求和除以下行日数；下行日须 >= 20 日且分母方差 > 0；窗口须满 d 日
    down = (b < 0).astype(float).where(b.notna())
    R = a.where(b < 0, 0.0).where(b.notna())
    M = b.where(b < 0, 0.0).where(b.notna())
    n = down.rolling(d, min_periods=d).sum()
    Si = R.rolling(d, min_periods=d).sum()
    Sm = M.rolling(d, min_periods=d).sum()
    Sim = (R * M).rolling(d, min_periods=d).sum()
    Smm = (M * M).rolling(d, min_periods=d).sum()
    mean_i = Si / n
    mean_m = Sm / n
    cov = Sim / n - mean_i * mean_m
    var = Smm / n - mean_m * mean_m
    out = cov / var
    valid = (n >= 20) & (var > 0)
    return out.where(valid)

def _compare(a, b, op):
    # 逐格比较，成立取 1.0、否则 0.0；任一输入缺失则缺失（与 gt 口径一致）
    if op == "lt":
        res = a < b
    elif op == "gt":
        res = a > b
    elif op == "lte":
        res = a <= b
    elif op == "gte":
        res = a >= b
    elif op == "eq":
        res = a == b
    else:
        res = a != b
    out = res * 1.0
    mask = None
    if hasattr(a, "notna"):
        mask = a.notna()
    if hasattr(b, "notna"):
        mask = b.notna() if mask is None else mask & b.notna()
    if mask is not None and hasattr(out, "where"):
        return out.where(mask)
    return out

def _minmax(args, func):
    # min/max 接任意多个参数：逐格依次取小/取大
    out = args[0]
    for a in args[1:]:
        out = func(out, a)
    return out

def _ema(x, d):
    # 指数滑动平均：span=d（alpha=2/(d+1)），adjust=False；须最近 d 日全不缺
    out = x.ewm(span=d, adjust=False, min_periods=d).mean()
    valid = x.notna().rolling(d, min_periods=d).sum() == d
    return out.where(valid)

def _decay_linear(x, d):
    # 线性加权滑动平均：最近一日权重 d，最远一日权重 1；须满窗
    weights = np.arange(d, 0, -1, dtype=float)
    denom = weights.sum()
    out = sum(w * x.shift(i) for i, w in enumerate(weights)) / denom
    valid = x.notna().rolling(d, min_periods=d).sum() == d
    return out.where(valid)

def _scale(x):
    # 截面缩放：x 除以当日截面绝对值之和（和为 1）；当日有效股票不足 2 只或和为 0 记缺失
    denom = x.abs().sum(axis=1)
    out = x.div(denom, axis=0)
    return out.where((denom > 0) & (x.notna().sum(axis=1) >= 2))

def _ts_slope(x, d):
    # 过去 d 日 x 对时间序号（0..d-1）的回归斜率；窗口须满 d 日，d<2 记缺失
    if d < 2:
        return x * np.nan
    s_t = d * (d - 1) / 2
    s_tt = (d - 1) * d * (2 * d - 1) / 6
    denom = d * s_tt - s_t * s_t
    s_x = x.rolling(d, min_periods=d).sum()
    s_tx = sum((d - 1 - j) * x.shift(j) for j in range(d))
    slope = (d * s_tx - s_t * s_x) / denom
    valid = x.notna().rolling(d, min_periods=d).sum() == d
    return slope.where(valid)

def _exp(a):
    # 自然指数；溢出记缺失
    with np.errstate(over="ignore", invalid="ignore"):
        if hasattr(a, "where"):
            out = np.exp(a)
            return out.replace([np.inf, -np.inf], np.nan)
        v = float(np.exp(a))
        return v if np.isfinite(v) else float("nan")

def _ind_neutralize(x):
    # 行业中性化：x 减去本股所在行业的当日截面均值
    return x - _sector_mean(x)

def _ts_product(x, d):
    # 过去 d 日（含当日）的乘积；窗口须满 d 日。用对数和加速：非负输入精确（0 参与则乘积为 0），负输入记缺失
    with np.errstate(divide="ignore", invalid="ignore"):
        lx = np.log(x)
    out = np.exp(lx.rolling(d, min_periods=d).sum())
    valid = x.notna().rolling(d, min_periods=d).sum() == d
    return out.where(valid)

def _ts_fitted(x, y, d):
    # 过去 d 日 x 对 y 的回归、在窗口末日的拟合值；两序列须 d 日全不缺，且 y 在窗口内有方差
    s_x = x.rolling(d, min_periods=d).sum()
    s_y = y.rolling(d, min_periods=d).sum()
    s_xy = (x * y).rolling(d, min_periods=d).sum()
    s_yy = (y * y).rolling(d, min_periods=d).sum()
    denom = d * s_yy - s_y * s_y
    with np.errstate(invalid="ignore", divide="ignore"):
        slope = (d * s_xy - s_x * s_y) / denom
        intercept = (s_x - slope * s_y) / d
        out = intercept + slope * y
    valid = ((x.notna() & y.notna()).rolling(d, min_periods=d).sum() == d) & (denom > 0)
    return out.where(valid)

OPS = {
    "neg": lambda a: -a,
    "abs": lambda a: a.abs() if hasattr(a, "abs") else abs(a),
    "log": lambda a: np.log(a.where(a > 0) if hasattr(a, "where") else a),
    "rank": _rank_cs,
    "rank_sector": _rank_sector,
    "sector_mean": _sector_mean,
    "gt": _gt,
    "delay": lambda a, d: a.shift(d),
    "delta": lambda a, d: a - a.shift(d),
    "ts_mean": lambda a, d: a.rolling(d, min_periods=d).mean(),
    "ts_sum": lambda a, d: a.rolling(d, min_periods=d).sum(),
    "ts_std": lambda a, d: a.rolling(d, min_periods=d).std(),
    "ts_min": lambda a, d: a.rolling(d, min_periods=d).min(),
    "ts_max": lambda a, d: a.rolling(d, min_periods=d).max(),
    "ts_rank": _ts_rank,
    "ts_corr": _ts_corr,
    "sign": _sign,
    "sqrt": _sqrt,
    "inverse": _inverse,
    "power": _power,
    "signed_power": _signed_power,
    "zscore": _zscore,
    "winsorize": _winsorize,
    "resid": _resid_cs,
    "where": _where,
    "ts_median": lambda a, d: a.rolling(d, min_periods=d).median(),
    "ts_skew": lambda a, d: a.rolling(d, min_periods=d).skew(),
    "ts_kurt": lambda a, d: a.rolling(d, min_periods=d).kurt(),
    "ts_decay": lambda a, d: a.ewm(halflife=d, min_periods=d).mean(),
    "ts_count": lambda a, d: a.rolling(d, min_periods=d).sum(),
    "ts_argmax": lambda a, d: _ts_arg_extreme(a, d, True),
    "ts_argmin": lambda a, d: _ts_arg_extreme(a, d, False),
    "ts_beta": _ts_beta,
    "ts_downbeta": _ts_downbeta,
    "ts_quantile": _ts_quantile,
    "ts_cov": _ts_cov,
    "min": lambda *args: _minmax(args, np.minimum),
    "max": lambda *args: _minmax(args, np.maximum),
    "EMA": _ema,
    "decay_linear": _decay_linear,
    "scale": _scale,
    "ts_slope": _ts_slope,
    "exp": _exp,
    "IndNeutralize": _ind_neutralize,
    "ts_fitted": _ts_fitted,
    "ts_product": _ts_product,
}
WINDOW_OPS = {"delay", "delta", "ts_mean", "ts_sum", "ts_std", "ts_min", "ts_max", "ts_rank", "ts_corr",
              "ts_median", "ts_skew", "ts_kurt", "ts_decay", "ts_count", "ts_argmax", "ts_argmin", "ts_beta",
              "ts_downbeta", "ts_quantile", "ts_cov", "EMA", "decay_linear", "ts_slope", "ts_fitted", "ts_product"}

def _eval(node, wide):
    if isinstance(node, ast.Expression):
        return _eval(node.body, wide)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return float(node.value)
        raise ValueError(f"不支持的常数：{node.value!r}")
    if isinstance(node, ast.Name):
        if node.id == "nan":
            return float("nan")  # 常量 nan：缺失值，用于 where 的“否则缺失”分支
        if node.id in FIELDS:
            return wide[node.id]
        raise ValueError(f"不允许的字段名：{node.id}")
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_eval(node.operand, wide)
    if isinstance(node, ast.Compare):
        # 单个比较：a < b、a > b、a <= b、a >= b、a == b、a != b；链式比较不支持
        if len(node.ops) != 1 or len(node.comparators) != 1:
            raise ValueError("只支持单个比较，不支持链式比较")
        a = _eval(node.left, wide)
        b = _eval(node.comparators[0], wide)
        op = node.ops[0]
        if isinstance(op, ast.Lt):
            return _compare(a, b, "lt")
        if isinstance(op, ast.Gt):
            return _compare(a, b, "gt")
        if isinstance(op, ast.LtE):
            return _compare(a, b, "lte")
        if isinstance(op, ast.GtE):
            return _compare(a, b, "gte")
        if isinstance(op, ast.Eq):
            return _compare(a, b, "eq")
        if isinstance(op, ast.NotEq):
            return _compare(a, b, "ne")
        raise ValueError(f"不支持的比较运算符：{type(op).__name__}")
    if isinstance(node, ast.BinOp):
        a = _eval(node.left, wide)
        b = _eval(node.right, wide)
        if isinstance(node.op, ast.Add):
            return a + b
        if isinstance(node.op, ast.Sub):
            return a - b
        if isinstance(node.op, ast.Mult):
            return a * b
        if isinstance(node.op, ast.Div):
            out = a / b
            if hasattr(out, "replace"):
                out = out.replace([np.inf, -np.inf], np.nan)
            return out
        if isinstance(node.op, ast.Pow):
            return _power(a, b)
        raise ValueError("只允许 + - * / ** 五种运算")
    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name) or node.func.id not in OPS:
            raise ValueError(f"不允许的算子：{ast.dump(node.func)[:40]}")
        name = node.func.id
        if name in ("min", "max"):
            if len(node.args) < 2:
                raise ValueError(f"算子 {name} 至少需要 2 个参数，给了 {len(node.args)} 个")
        else:
            arity = {"neg": 1, "abs": 1, "log": 1, "rank": 1, "rank_sector": 1, "sector_mean": 1, "ts_corr": 3,
                     "sign": 1, "sqrt": 1, "inverse": 1, "zscore": 1, "winsorize": 1, "where": 3, "ts_beta": 3,
                     "ts_downbeta": 3, "ts_quantile": 3, "ts_cov": 3, "ts_fitted": 3, "exp": 1, "scale": 1, "IndNeutralize": 1}.get(name, 2)
            if len(node.args) != arity:
                raise ValueError(f"算子 {name} 需要 {arity} 个参数，给了 {len(node.args)} 个")
        args = [_eval(a, wide) for a in node.args]
        if name in WINDOW_OPS:
            if name == "ts_quantile":
                # ts_quantile(x, d, q)：窗口是第 2 个参数，分位是第 3 个参数
                d = args[1]
                if not isinstance(d, float) or d < 1 or d != int(d):
                    raise ValueError("算子 ts_quantile 的窗口 d 必须是正整数")
                args[1] = int(d)
                q = args[2]
                if not isinstance(q, float) or not 0 <= q <= 1:
                    raise ValueError("算子 ts_quantile 的分位 q 必须在 [0, 1] 内")
            else:
                d = args[-1]
                if not isinstance(d, float) or d < 1 or d != int(d):
                    raise ValueError(f"算子 {name} 的窗口 d 必须是正整数")
                args[-1] = int(d)
        return OPS[name](*args)
    raise ValueError(f"不支持的表达式结构：{type(node).__name__}")

def eval_formula(expr, wide):
    """把一条表达式字符串算成因子宽表；不合法时抛 ValueError 并说明原因。"""
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise ValueError(f"表达式语法错误：{e.msg}")
    try:
        out = _eval(tree, wide)
    except TypeError as e:
        raise ValueError(f"公式结构错误：{e}")
    if not isinstance(out, pd.DataFrame):
        raise ValueError("公式结果必须是随股票与日期变化的数值，不能是常数")
    return out

# ============================================================
# 程序检查：白名单
# ============================================================
def check_whitelist(expr):
    """公式用到的算子与字段必须全部在清单内。返回 (是否通过, 超清单的名单)。"""
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        return False, [f"语法错误：{e.msg}"]
    bad = []
    func_ids = {id(n.func) for n in ast.walk(tree) if isinstance(n, ast.Call)}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name):
                bad.append("非简单调用")
            elif node.func.id not in OPS:
                bad.append(f"算子 {node.func.id}")
        elif isinstance(node, ast.Name) and id(node) not in func_ids:
            if node.id not in FIELDS and node.id != "nan":
                bad.append(f"字段 {node.id}")
    return (len(bad) == 0), bad

# ============================================================
# 自检：直接运行本文件时执行（重复运行、截断、白名单）
# ============================================================
if __name__ == "__main__":
    wide = load_wide()
    print("宽表 close 形状:", wide["close"].shape, "| 日期", wide["close"].index.min().date(), "→", wide["close"].index.max().date())
    expr = "-(close / delay(close, 5) - 1)"  # 手写示例：5 日反转
    fac = eval_formula(expr, wide)
    fac2 = eval_formula(expr, wide)
    print("重复运行一致:", fac.equals(fac2))
    cut = {f: w[w.index <= "2010-12-31"] for f, w in wide.items()}
    fac_cut = eval_formula(expr, cut)
    print("截断检验（无未来数据）:", fac_cut.equals(fac[fac.index <= "2010-12-31"]))
    print("白名单通过:", check_whitelist(expr)[0])
    print("白名单拒绝:", check_whitelist("foo(close) + bogus")[0] is False)
