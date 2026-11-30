"""Cap derivatives through the genuine nonlinear physical Robin endpoint."""
import bisect
import concurrent.futures
import functools
import hashlib
import multiprocessing
import os
import subprocess
import tempfile
import threading
from fractions import Fraction as F
from pathlib import Path

import fourfold_codazzi_selected_cap_third_angular as cap

d=cap.d
adj=cap.adj
L,R=cap.L,cap.R
rt,up,need=cap.rt,cap.up,cap.need
TOP=d.TOP
WF='.github/workflows/visible-exact-selected-cap-terminal-bulk.yml'
CONTRACT=TOP/'notes/2026-11-30-selected-cap-terminal-bulk-contract.md'
LOWCAP=[(2142,6075),(1313,3889),(1116,3099),(1038,3095),(872,3091),(772,3089),
        (698,3088),(685,3087),(676,3086),(670,3085),(665,3084),(661,3083)]


def tail_square(m):
    # sum over positive quarter modes only; each is replicated in both real fields/signs below.
    stop=max(96,m)
    def term(j):
        return F((893+320*j)**2,(4*j)**5)
    return sum((term(j) for j in range(m+1,stop+1)),F(0))+F(1,4**5)*(
        F(893**2,4*stop**4)+F(2*893*320,3*stop**3)+F(320**2,2*stop**2))


def total_from_strong(H):
    # Exact two-sign/two-component Cauchy coefficient once the scalar is removed.
    sq=tail_square(12); high=2*rt(sq)*H
    direct=F('.000271189695')+high
    # Dual of the H^{5/2} ellipsoid with the twelve known positive coefficient boxes.
    best=direct;K=rt(sq)/H
    for scale in (F(1),F(9,8),F(5,4),F(3,2),F(7,4),F(2),F(5,2),F(3),F(4),F(6)):
        lam=K*scale
        bound=lam*H**2+sq/lam
        for j,pair in enumerate(LOWCAP,1):
            M=4*j;w=893+80*M
            peak=F(w,2)/lam/M**5
            for ceil in pair:
                x=min(peak,F(ceil,10**12))
                bound+=2*w*x-2*lam*M**5*x*x
        best=min(best,bound)
    return up(high),up(F('.000035959925')+best)


class Telescope:
    def __init__(self,records):
        self.records=records
        self.rad=[records[0][1]]
        self.coord=[F(0)]
        for row in records:
            self.rad.append(row[2]);self.coord.append(self.coord[-1]+(row[2]-row[1])*row[6])
        need(self.rad[0]==L and self.rad[-1]==R,'full true outer cap')
        self.band=functools.lru_cache(None)(lambda a:cap.windows(records,a,R))
        self.base=functools.lru_cache(None)(lambda a:cap.localized(records,a))

    def S(self,r):
        j=min(len(self.records)-1,bisect.bisect_right(self.rad,r)-1)
        return self.coord[j]+self.records[j][6]*(r-self.rad[j])

    def radius(self,s):
        j=min(len(self.records)-1,bisect.bisect_right(self.coord,s)-1)
        return self.rad[j]+(s-self.coord[j])/self.records[j][6]

    def estimate(self,lo):
        stop=self.S(lo)
        best=None
        for offset in (F(0),F(1,8),F(1,4),F(3,8),F(1,2),F(5,8),F(3,4)):
            for split in ((1,1,1),(1,1,2),(1,2,1),(2,1,1),(1,2,3),(3,2,1)):
                left=stop*offset
                step=(stop-left)/sum(split)
                edges=[left]
                for sk in split:edges.append(edges[-1]+step*sk)
                V=[self.base(self.radius(left))]
                for k in (1,2,3):
                    w=self.band(self.radius(edges[k-1]))
                    G=sum(c*v for c,v in zip(cap.gauss_coeff(k,w['phys']),V))
                    A=4*V[-1]/(edges[k]-edges[k-1])+F('2.062')*G+cap.forcing(k,w,V)/cap.lower_sqrt(w['glo'])
                    affine=F('3.1e-14')**2*144**(2*k-1)/F('1.96')
                    coef=F('.683')
                    V.append(up((A+rt(A*A+4*coef*affine))/(2*coef)))
                w=self.band(lo)
                M=[up(v/cap.lower_sqrt(w['glo'])) for v in cap.physical_to_moving(w,V)]
                rr=cap.moving_radial(w,M)
                H=rt(M[2]*M[3]/(R-lo)+2*M[3]*rr)
                if best is None or H<best[0]:best=(H,V,M,rr,edges)
        H,V,M,rr,edges=best
        high,total=total_from_strong(H)
        return dict(radial_interval=[str(lo),str(R)],starts_in_original_radius=[str(self.radius(e)) for e in edges],
             weighted_physical_orders=list(map(d.decimal,V)),unweighted_moving_orders=list(map(d.decimal,M)),
             original_radial_second=d.decimal(rr),true_continuous_moving_Hfivehalves=d.decimal(H),
             genuine_tail_above_twelve=d.decimal(high),genuine_all_component_body_spend=d.decimal(total),
             strict_body_contact_excluded=total<F('.0008'))


def run(tree,old,work):
    native=d.get_native(tree,old);path=work/'moments';path.mkdir();mom=d.capture(path)
    need(mom[adj.obs.CM][3]==L and mom[-1][4]==R,'authentic endpoints')
    cap.CTX=path,native,mom
    records=[];chain=bytes(32);optical=F(0)
    with concurrent.futures.ProcessPoolExecutor(max_workers=3,mp_context=multiprocessing.get_context('fork')) as pool:
        for row in pool.map(cap.cell,range(adj.obs.CM,d.CELLS),chunksize=8):
            row.append(cap.physical_jets(row[3:5]))
            optical+=(row[2]-row[1])*row[6]
            item=[row[0],str(row[1]),str(row[2]),str(optical),list(map(str,row[-1]))]
            chain=hashlib.sha256(chain+hashlib.sha256(d.prim.canonical(item)).digest()).digest()
            records.append(row)
    need(len(records)==1347 and all(a[2]==b[1] for a,b in zip(records,records[1:])),'all genuine native cells')
    telescope=Telescope(records)
    observations=[]
    for i in range(16,50):
        row=telescope.estimate(F(i,16))
        print('TERMINAL_BODY_ROW',row['radial_interval'],row['genuine_all_component_body_spend'],flush=True)
        observations.append(row)
    return dict(complete=True,actual_full_nonlinear_robin=True,cap_cells=len(records),
                optical_coordinate_chain=chain.hex(),full_optical_lower=str(optical),observations=observations,
                all_frequencies_and_running_mean=True,old_science_calls=0)


def main():
    ev=os.environ['GITHUB_SHA'];tree=Path(os.environ['GITHUB_WORKSPACE']).resolve()
    need(os.environ['GITHUB_REPOSITORY']==d.prim.REPO and os.environ['GITHUB_RUN_ATTEMPT']=='1','first true terminal body target')
    subjects=['README.md',str(TOP/'README.md'),str(CONTRACT),WF,str(d.RELAY),str(d.PARAM)]
    subjects += [str(TOP/'results'/name) for name in (
        'R207-actual-unweighted-full-angular-positive-cap-displacement.md',
        'R213-actual-third-angular-positive-cap-energy-and-continuous-high-body-spending.md',
        'R214-actual-twelve-moving-harmonics-and-exclusion-of-a-positive-body-contact.md',
        'R216-fractional-physical-Robin-flux-on-the-actual-positive-branch.md',
        'R197-actual-independent-moving-mean-throughout-the-positive-body.md')]
    subjects.append(str(TOP/'notes/2026-11-30-selected-cap-third-angular-contract.md'))
    for m in (cap,cap.mean,adj,adj.obs,d,d.native,d.nominal,d.prim,d.poly,d.tent,d.tent.audit,d.tent.original,d.tent.charged):
        subjects.append(str(TOP/'scripts'/Path(m.__file__).name))
    subjects.append(str(TOP/'scripts'/Path(__file__).name))
    stop=threading.Event();lock=threading.Lock()
    def check():
        with lock:
            subprocess.run(['git','pull','--rebase','origin','main'],check=True)
            subprocess.run(['git','diff','--quiet',ev,'HEAD','--',*subjects],check=True)
            h=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
            print('TERMINAL_BODY_RULE_HEAD',h,flush=True);return h
    def watch():
        while not stop.wait(1790):
            try:check()
            except BaseException:os._exit(92)
    check();threading.Thread(target=watch,daemon=True).start()
    with tempfile.TemporaryDirectory() as keep:res=run(tree,tree/'finite-original',Path(keep))
    res.update(event=ev,source_sha256=d.tent.sha(Path(__file__).read_bytes()),latest_rule_checked_head=check())
    h=d.emit('TERMINAL_BODY_RESULT',res);print('TERMINAL_BODY_SHA256',h,flush=True);stop.set()


if __name__=='__main__':
    main()
