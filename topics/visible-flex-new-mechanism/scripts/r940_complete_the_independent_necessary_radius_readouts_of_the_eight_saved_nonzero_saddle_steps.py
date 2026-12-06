"""Re-evaluate only the last saved physical step, increasing the required label sector."""
import json
from pathlib import Path
import sys
import numpy as np
from fit import reports
import strong as s

def main(saved, prices, destination):
    dst = Path(destination)
    dst.mkdir(exist_ok=True, parents=True)
    step = np.load(Path(saved) / 'accepted-8.npz')
    x, A, b = (step[k] for k in ('x', 'A', 'pole'))
    files = ('original-labels-middle.npz', 'new-material-middle.npz')
    clouds = [s.Cloud(np.load(Path(prices) / f), offset) for f, offset in zip(files, (0, 73))]
    cover = {(i, j): 1.09 for i in (-1, 1) for j in (-1, 1)}
    records = []
    for level, nr in ((330,150), (620,290)):
        for trial in range(24):
            try:
                Y = s.field(x, level, nr, dst, level == 620, cover)
                break
            except s.MissingSector as error:
                sector = error.sector
                cover[sector] += .016
                print('INCREASE_SECTOR', level, sector, cover[sector], flush=True)
        else:
            raise ValueError('Insufficient parameter cover at independent resolution')
        v, orders, metrics = reports(clouds,Y,A,b)
        record = dict(resolution=level, source_extents={str(k):v for k,v in cover.items()},
                      objective=v, data=metrics, maxima=[t[3] for t in orders],
                      maximum_principal=float(np.max(abs(Y[2])+np.hypot(s.K0,Y[2]))))
        records.append(record)
        print('INDEPENDENT_STRONGER',json.dumps(record),flush=True)
        np.savez_compressed(dst / f'held-{level}.npz', x=x, A=A, pole=b, X=Y[0],N=Y[1],mean=Y[2],
                            rows0=orders[0][0],rows1=orders[1][0],ray0=orders[0][2],ray1=orders[1][2],
                            val0=orders[0][1],val1=orders[1][1],p=s.P,ui=s.IX)
        (dst/'summary.json').write_text(json.dumps(records,ensure_ascii=True,allow_nan=False))
if __name__ == '__main__':
    main(*sys.argv[1:])
