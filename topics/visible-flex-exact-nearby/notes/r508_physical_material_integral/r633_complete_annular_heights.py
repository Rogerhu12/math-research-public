"""Full-field real measurements from the saved lower and upper observation graphs."""
import argparse
import gzip
import json
from pathlib import Path
import numpy as np

from r633_const_dirichlet import coefficients
from r633_exterior_comparison import reprice_elliptic_cell
from r633_full_critical_source import GEOMETRY, verified
from r633_height_kernel_observations import seven_height_data
from r633_original_material_moment_data import LD,SM,UP,TO_UNIFORM,known,one,radial_weights
from r633_outer_source_response_prices import outer_price
from r633_projected_primitive_cells import price as energy_price
from r633_saved_height_covariances import seven_originals
from r633_wiener_radial_products import bank_prices,polynomial_data,price,supplemental_data


def one_cell(root,graphs,i,nodes,row,ws,rw,shape,old,change,high,calibration,source_fields):
    ends=nodes[i:i+2];g=row['G']
    ext=not(g['active'] or g['chi'])
    if ext:
        platform=ends[0]<nodes[0]+2**-16 or ends[1]>nodes[-1]-2**-16
        row=reprice_elliptic_cell(row,platform);g=row['G']
    m,tab,points=seven_originals(graphs/f'graph--1-{i}.npz',graphs/f'graph-1-{i}.npz',i,ws,rw,source_fields)
    if not np.array_equal(ends,m['nodes']):raise ValueError('incorrect material nodes')
    m['spatial']=True
    bank=bank_prices(root,ends,g)
    f,sh=seven_height_data(m,shape)
    try:
        pulse,multipliers=supplemental_data(root,i,ends,g)
    except ValueError as exc:
        if str(exc)!='incomplete Wiener inverse for an original radial coefficient':raise
        vals=[energy_price(f,row,old,change,high,bank,sh,t)[0] for t in (True,False)]
        return np.minimum(*vals),'seven heights and energy reciprocal'
    f.update(pulse=pulse,multipliers=multipliers)
    vals=[price(f,row,old,change,high,bank,sh,t)[0] for t in (True,False)]
    method='seven heights and Wiener reciprocal'
    if ext:
        try:elliptic=coefficients(root,ends,g)
        except ValueError as exc:
            if str(exc) not in ('nonelliptic element or changed support','ellipticity sign'):raise
        else:
            m.update(elliptic=elliptic,pulse=pulse,multipliers=multipliers)
            kt,km,kti,kmi=source_fields(i,ends,ws)
            m['boundary']=(kt,kti,points,tab)
            nd,nu,_,_=m['nodeOnly']
            m['momentL2']=[nd[0]+nd[6]+km[0]]
            m['momentUniform']=[nu[0]+nu[6]+kmi[0]]
            l2,sup=calibration;c=l2[i];v=sup[i]
            m['dipPulse']=[np.sum(c[:,0],axis=0)*UP/LD('1.349704e-8')+SM,
                np.sum(np.minimum(v,np.min(c*TO_UNIFORM[None,:,None],axis=1)),axis=0)*UP/LD('1.349704e-8')+SM]
            vals=[outer_price(m,row,old,change,high,bank,t,x) for t,x in zip((True,False),vals)]
            method='seven heights and elliptic Dirichlet comparison'
    return np.minimum(*vals),method


def run(root,graphs,first,end,out,prior,source_fields=known):
    geo=json.loads(gzip.decompress(verified(root,'full-material-coefficient-budgets.json.gz',GEOMETRY)))
    with np.load(one(root,'closed-material-low-flux-profile.npz')) as f:
        nodes=f['nodes'];old=f['heldOriginal'].astype(LD)*UP
        change=f['lowChange'].astype(LD)*UP;high=f['closedHigh'].astype(LD)*UP
    if not (np.array_equal(nodes,geo['nodes']) and 0<=first<end<=4119):raise ValueError('unmatched original elements')
    ws,rw=[np.asarray(v,dtype=LD) for v in radial_weights()];shape=polynomial_data()
    with np.load(one(root/'16226792050','actual-seven-shape-trial.npz')) as cal:
        if not np.array_equal(cal['nodes'],nodes):raise ValueError('calibration mesh')
        calibration=(cal['l2'][:,[0,6]].astype(LD),cal['sup'][:,[0,6],0].astype(LD))
    rows=[]
    for i in range(first,end):
        current=(old[i]+change[i]+high[i])*UP+SM
        method='original physical profile and held pulse'
        if i in prior and i not in range(1,20):
            current=np.minimum(current,np.asarray(prior[i],dtype=LD)*UP+SM)
            method='frozen direct observation'
        elif not geo['rows'][i]['G']['shell']:
            fields=lambda cell,ends,ws:source_fields(root,cell,ends,ws)
            try:
                ans,method=one_cell(root,graphs,i,nodes,geo['rows'][i],ws,rw,shape,old[i],change[i],high[i],calibration,fields)
            except (ArithmeticError,ValueError) as exc:
                if str(exc) not in ('no positive material reserve','incorrect physical pivot or full directed inertia',
                                    'failure of mean-square enclosure','invalid paired physical covariance'):
                    raise
                method='original physical profile after '+str(exc)
            else:
                current=np.minimum(current,ans)
                if i in range(1,20) and i in prior:
                    # Re-evaluate the 19 local pilot elements on the complete saved
                    # original fields. Only this independently computed table is used.
                    comparison=np.asarray(prior[i],dtype=LD)
                    if np.any(np.abs(current-comparison)>LD('2e-4')*comparison+SM):
                        raise ArithmeticError(('original full-source replay differs',i))
        values=current.astype(float)*(1+1e-11)
        if len(values)!=8 or np.any(values<=0) or not np.all(np.isfinite(values)):raise ValueError(('invalid price',i))
        rows.append(dict(cell=i,method=method,physical=values.tolist(),passed=bool(max(values)<.001)))
    out.mkdir(parents=True,exist_ok=True)
    dest=out/f'physical-annular-prices-{first}-{end}.json'
    dest.write_text(json.dumps(rows,separators=(',',':'),sort_keys=True,allow_nan=False)+'\n')
    print('COMPLETE_PHYSICAL_SECTION',first,end,sum(x['passed'] for x in rows),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('input','graphs','published','output'):p.add_argument(key,type=Path)
    p.add_argument('first',type=int);p.add_argument('end',type=int)
    a=p.parse_args();prior=json.loads(a.published.read_text())
    r={k['cell']:k['physical'] for k in prior}
    if len(r)!=len(prior) or any(len(q)!=8 for q in r.values()):raise ValueError('invalid frozen observations')
    run(a.input,a.graphs,a.first,a.end,a.output,r)
