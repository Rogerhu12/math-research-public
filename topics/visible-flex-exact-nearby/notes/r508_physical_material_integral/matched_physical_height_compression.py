"""Price the physical 355-height compression in the R596 material halfwave system."""
import json
import math
from pathlib import Path

import numpy as np

def radius():
    rows = json.loads(Path("metric.json").read_text())
    t = np.load("tube-0.03.npy")
    v = np.load("variation-0.03.npy")
    if len(rows) != 2952 or t.shape != (2952, 7) or v.shape != (2952, 13):
        raise ValueError("material clock")
    ends = (4.671418214845624 + .00014, 6.230920331077978 - .00014)
    mid = 5.45176731631273
    result = []
    for side, (start, stop) in enumerate(((ends[0], mid), (mid, ends[1]))):
        fs = 0.
        by_weight = []
        worst_q = 0.
        for weight in (.5, .75, 1., 1.25, 1.5, 2., 2.5, 3., 3.5):
            quotient = 0.
            fs = width = integral_z = 0.
            for i, row in enumerate(rows):
                dt = min(stop + 5e-12, row['r']) - max(start - 5e-12, row['l'])
                if dt <= 0:
                    continue
                width += dt
                wlo = max(1/1.112, row['w'][0] * (1 - 1e-8))
                whi = min(1.726, row['w'][1] * (1 + 1e-8))
                W = max(.627, t[i,6] - 1e-9)
                loC = max(.385, t[i,5] - 1e-9)
                hiQ = t[i,4] + 1e-9
                iq = v[i,7] + 1e-9
                qa = max(.69, 1/iq)
                qb = min(1.5, hiQ)
                rhi = hiQ/qa
                rlo = 1/(iq*qb)
                hiC = min(7.526, hiQ*math.sqrt(4.426)/wlo)
                sx = whi*(1.515*1.142 + .515*hiC)/W
                scale = math.sqrt(4.426/W)
                high_primitive = math.sqrt(rhi)*(sx*(1/weight + 2/(3*math.sqrt(rlo)))
                                                     + 2*scale*math.sqrt(rhi))/(3*355)
                quotient = max(quotient, high_primitive)
                H = v[i,8] + 1e-9
                f = min(H, whi*1.515*.00061/(loC*W))
                fs += dt*(qb*iq*math.e*f*max(1., math.log(max(1., H/max(f,1e-90))))/.0037)/2
                integral_z += dt*(v[i,11]+1e-9)/qa
                worst_q = max(worst_q, rhi)
            if abs(width - (stop-start)) > 8e-9:
                raise ValueError("coverage")
            # m and f_phi costs are nonnegative parts of mass.
            mass = (54.253214,21.183932)[side]
            drift = (.357391,.137078)[side]
            f_price = (.0013361,.0017839)[side]
            r_price = (2.811687,2.212582)[side]
            primitive = 1/weight + 2/3
            price = (r_price + f_price + quotient*mass
                     + max(0., primitive-quotient)*min(fs,mass)
                     + weight*(2*integral_z+(drift+f_price)*primitive))
            by_weight.append([weight]+[math.ceil((x*(1+1e-8)+1e-7)*1e8)/1e8
                                      for x in (quotient,fs,integral_z,worst_q,price)])
        result.append(by_weight)
    i = min(range(len(result[0])), key=lambda k: result[0][k][-1]+result[1][k][-1])
    return [side[i] for side in result]

if __name__ == "__main__":
    print(json.dumps(radius()))
