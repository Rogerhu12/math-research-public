"""Pair the explicit conormal defect of a positive trial with all arrived material heights."""
import argparse
import json
import hashlib
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball, Scalar, ballstack, dot_matrix, root_table
from r508_material_taylor import Taylor
from verified_material_wave_panels import basis, ScalarAngular
from verified_finite_cap_trial import metric, scalar_at, weighted_square, safe_sqrt
from strong_polar_conormal import Height, top, sup
from material_positive_poisson import hi, lo
from complete_material_turning_traces import rows as arrived_rows
from paired_cap_wave_endpoints import trace_rows


def signed_edges(data, trial, incident, domain, old, fresh, side):
    orders = list(np.load(incident)['orders'])
    group = {8:0,15:1,20:2}[orders[0]]
    expected_trial = [["70a21ebe49b95fffdb1325f17cd6dfe71e719ed1263283ac724a780ab871bb87","1c96adefac2786b4a0955af9614bd927af25f35ba2e01fd8d3df9d069f93fbdc","9b0a58811c00e5a5c8eb5a18bea6fb2d68325f616c91e08ab5a06127ef76a922"],["3ed9caec5013973157d4219f56afadd310424b93096bdc03b6b4bc231b695d9f","c0923a1923cdb8da63d6869343a90ea0f70c0f2a1578656cc34a1642d5f6f246","589d5521928b429d00f56f0a813ed3b06f29d26b1d49b3d6a0c6f69a732bd7e1"]]
    expected_incident = [["7e8996841cd22b23baff9cf5d929942946d6d7135ffe7cf4b0e80faca62332c7","c09facec77e89abfe3b541056e35abdc37468d1ad9db9f7f439fc00b890fd5de","21fea5c349d41f748335b310230c89c6949d4197f07ad4e10a7ae50209ff35ba"],["8f833aa232d543494e9fb45547b2121505e0a550cff91485afd8be1a6934b8a1","af1f41c9e96616f6074e9ba9e7c240ee0b2e90bae4b1c5545f7e588a4a7ba0e2","8397ffe36108ebcd23337c8e5ba452f7eda9562255d2c960d189cf0cc7fbbd62"]]
    for path,expected in [(trial,expected_trial[side][group]),(incident,expected_incident[side][group])]:
        with path.open('rb') as stream:
            if hashlib.file_digest(stream,'sha256').hexdigest()!=expected:
                raise ValueError('identity differs from full residual certificate')
    center, shift = [(4.671418214845624, 2.501e-11),
                     (6.230920331077978, 4.501e-10)][side]
    root, fixed = Ball(center, shift), Ball(center, 3e-15)
    count, sg = 4096, 2*side-1
    cs = root_table(count)
    target = np.load(incident)
    Z = Scalar(data/'meta.json', data/'jets.bin')
    AF, T = ScalarAngular(Z, count, cs), Height(trial, cs, orders)
    co = basis(268, count, cs, 1)[0]
    arrivals = ballstack([dot_matrix(h.at(0), co) for h in arrived_rows(old, fresh, fixed)])
    clock = sorted(map(json.loads, (data/'clock.ndjson').read_text().splitlines()),
                   key=lambda row: row['l'])
    left = np.array([r['l'] for r in clock])
    a, b = lo(root), hi(root)
    cuts = np.unique(np.r_[a,b,left[(left>a)&(left<b)],Z.times[(Z.times>a)&(Z.times<b)]])
    bounds = json.loads(domain.read_text())
    output = {}
    for l,r in zip(cuts[:-1], cuts[1:]):
        i, k = Z.times.searchsorted(l, 'right')-1, left.searchsorted(l, 'right')-1
        if k<0 or r>clock[k]['r'] or i<0 or r>Z.times[i+1]:
            raise ValueError('uncovered root leaf')
        u,_,w = metric(clock[k],l,r)
        J = w*w
        v,va,vaa,_,p,pa,_,_ = scalar_at(AF,i,l,r,side==1)
        C,M = (vaa+u*p-J).rng(), (pa-u*va).rng()
        J0=J.rng()
        W=(2*J*v-p*p-va*va).rng()/J0
        pp=(J0*W*W.sqrt()).recip()
        ids=[b for b in range(len(bounds['bounds'])) if bounds['cuts'][b]<=r and l<=bounds['cuts'][b+1]]
        dc=max(bounds['bounds'][b][5] for b in ids)*2.2400000000001
        dm=max(bounds['bounds'][b][4] for b in ids)*2.2400000000001
        dj,du=Ball(3.35e-10),Ball(1.88e-9)
        dc=(Ball(dc)+1.0061e-9)*(1+dj)+dj*8.526+top(J0.recip())*du*(sup(p,96)+4.23e-7)
        dm=(Ball(dm)+1.0061e-9)*(1+dj)+dj*1.143+top(J0.recip())*du*(sup(va,97)+2.30e-8)
        wi=Ball(.630).recip()
        for k,j in enumerate(orders):
            c0=Ball(T.val[0,0,:,k])
            d=T.deg*(Ball(T.val[0,1,:,k])-c0)/(Ball(T.grid[1])-Ball(T.grid[0]))
            ht,ha=dot_matrix(d,T.matrix[0]),dot_matrix(c0,T.matrix[1])
            inc=trace_rows(target,Ball.endpoints(l,r))[k]
            D=-C*ht+sg*M*ha-sg*dot_matrix(inc.at(1),co)
            ref=safe_sqrt(weighted_square(Taylor.const(D),AF.weight*pp*pp,count,1e-25))
            nht=safe_sqrt((ht*ht).sum()*2.51/count)
            nha=safe_sqrt((ha*ha).sum()*2.51/count)
            change=hi(.000005*ref+wi*wi.sqrt()*((dc+dj*7.526)*nht+(dm+dj*1.143)*nha))
            x=D*arrivals
            moment=(x*AF.weight*pp).sum(axis=1)/count
            # Degree D*arrival <=536. On |Im y|<=.044 the R547 weight has modulus <100.
            # Flat RMS is exactly integrated and the sum of all aliased weighted tails <1e-60.
            rms=(Ball(((x*x).sum(axis=1)/count).mag())+1e-190).sqrt()
            lower,upper=(moment+Ball(0.,(rms*1e-55+1e-59).mag())).hull()
            lower = [int(t) for t in np.floor(np.nextafter(lower*1e11,-np.inf))]
            upper = [int(t) for t in np.ceil(np.nextafter(upper*1e11,np.inf))]
            if j not in output:output[j]=[change,lower,upper]
            else:
                c,lo0,hi0=output[j]
                output[j]=[max(c,change),list(map(min,lo0,lower)),list(map(max,hi0,upper))]
    return dict(side=side,scale=100000000000,columns={int(j):v for j,v in output.items()})


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('data','trial','incident','domain','old','fresh'):
        p.add_argument(name,type=Path)
    p.add_argument('side',type=int,choices=[0,1]);a=p.parse_args()
    print(json.dumps(signed_edges(**vars(a)),separators=(',',':')),flush=True)
