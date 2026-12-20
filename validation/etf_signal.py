"""Annual prefix replay with next-close entry and 21-session forward rankings."""
import sys
from pathlib import Path
import hashlib
import pandas as pd
import numpy as np
from scipy.stats import spearmanr
from validation.replay import load, stats, D, C

source = Path(sys.argv[1])
if hashlib.sha256(source.read_bytes()).hexdigest() != '82347fef112a5f04dc2b5accf947f362eefe1a0a89f1c59bf143a369ab63e32e':
    raise ValueError('wrong snapshot')
dual = C['project'].startswith('dual')
ledger = load()
if dual:
    from scripts.evaluate_dual_momentum_v1 import load_data, UNIVERSE
    from backtest.dual_momentum import excess_momentum, run_dual_momentum, DualMomentumConfig
    def prices(end):
        return load_data(source,end,UNIVERSE)['close']
    def scores(end):
        return excess_momentum(prices(end),DualMomentumConfig()).drop(columns='BIL')
else:
    from scripts.evaluate_tsmom_v33_t1 import load_data, independent_horizon_scores, calibrate
    data = load_data(source,pd.Timestamp('2016-12-30'))
    slopes = {h:calibrate(s,data['returns'])['slope'] for h,s in independent_horizon_scores(data).items()}
    if not all(v>0 for v in slopes.values()):
        raise ValueError('blocked calibration')
    def prices(end):
        return load_data(source,end)['close']
    def scores(end):
        signals = independent_horizon_scores(load_data(source,end))
        return sum(s*slopes[h] for h,s in signals.items())/3

end = pd.Timestamp('2020-12-31')
close = prices(end)
full = scores(end)
rows=[]
for year in range(2017,2021):
    prefix = scores(pd.Timestamp(f'{year}-12-31'))
    pd.testing.assert_frame_equal(prefix,full.loc[:prefix.index[-1]])
    days = prefix.loc[str(year)].groupby(lambda t:t.month).tail(1)
    for date, signal in days.iterrows():
        i = close.index.get_loc(date)
        if i+22>=len(close) or close.index[i+22].year!=year:
            rows.append([date,None,0,None])
            continue
        realized = close.iloc[i+22]/close.iloc[i+1]-1
        pair = pd.concat([signal,realized],axis=1).dropna()
        ic = spearmanr(*pair.values.T).statistic if len(pair)>2 and pair.iloc[:,0].nunique()>1 else None
        rows.append([date,close.index[i+22],len(pair),ic])
ic = pd.DataFrame(rows,columns=['decision','end','names','rank_ic'])
ic.to_csv(D/'signal_ic.csv',index=False)
print(ic.rank_ic.count(),ic.rank_ic.mean(),ic.rank_ic.mean()/ic.rank_ic.std())
if dual:
    sweep=[]
    for k in [2,3,4]:
        daily = run_dual_momentum(close,config=DualMomentumConfig(top_k=k))[0]
        if k==3:
            np.testing.assert_allclose(daily.loc[ledger.index,'net_return'],ledger.net_return,atol=1e-10)
        sweep.append(dict(k=k,**stats(daily.loc['2017':,'net_return'])))
    pd.DataFrame(sweep).to_csv(D/'breadth.csv',index=False)
