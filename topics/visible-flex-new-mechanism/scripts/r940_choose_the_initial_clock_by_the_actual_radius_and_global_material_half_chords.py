"""Test every sampled origin of time on the same complete physical movie."""
from r940_fit_three_coordinate_amplitudes_at_every_quarter_of_the_actual_complete_motion import *
from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore


def main():
    cfg,af=[json.loads(Path(a).read_text()) for a in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for f in sys.argv[3:6]:plan.extend(json.loads(Path(f).read_text()))
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    x=np.load('belt-quartic.npz',allow_pickle=False)['x']
    assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
    records=restore()
    assert len(records)==11 and sum(map(len,records.values()))==68
    az=int(sys.argv[6]);rad=3 if az<200 else 5
    D=Domain(setup,setup.sites,az,rad);V=basis(D,old,False)
    # 16 samples per link catch interior changes.  The fine spatial grid
    # independently retests the part of the clock close to either physical endpoint.
    nt=16 if az<200 else 8
    rows=[];ranges=[]
    for link,t,F,_ in position_stream(D,V,plan,x,records,nt):
        P=F[0];length=np.linalg.norm(P,axis=0)
        peak=np.unravel_index(int(np.argmax(length)),length.shape)
        rows.append([float(link+t),2*float(length[peak]),float(P[0,0,0]),float(P[1,0,-1]),
                     float(D.N.v[peak[0]]),float(D.N.phi[peak[1]])])
        if not ranges:ranges=[length.copy(),length.copy()]
        else:
            ranges[0]=np.minimum(ranges[0],length)
            ranges[1]=np.maximum(ranges[1],length)
    data=np.asarray(rows)
    lo=np.minimum(ranges[0],ranges[0][:,::-1]);hi=np.maximum(ranges[1],ranges[1][:,::-1])
    axislo=data[:,2:4].min();axishi=data[:,2:4].max()
    for i,(link,t,F,_) in enumerate(position_stream(D,V,plan,x,records,nt)):
        length=np.linalg.norm(F[0],axis=0)
        amin,bmax=np.min(lo-length),np.max(hi-length)
        full=max(float(-amin),float(bmax))
        axis=max(axishi-min(rows[i][2:4]),max(rows[i][2:4])-axislo)
        rows[i].extend((axis,full,axis/rows[i][1],full/rows[i][1]))
    assert len(rows)==71*nt+1
    out=np.asarray(rows);ok=out[:,8]>.3
    assert ok.any()
    j=int(np.flatnonzero(ok)[np.argmin(out[ok,1])])
    best=int(np.argmax(out[:,8]));other=int(np.argmax(out[:,9]))
    print('TRUE_CLOCK_DIAMETER',az,rad,nt,'initial',rows[0],'min_diam_axis_gate',rows[j],
          'best_axis_price',rows[best],'best_all_radius_change',rows[other],flush=True)
    print('FIRST_TRUE_CLOCKS',np.array2string(out[:nt+1][:,[0,1,2,3,8]],precision=10),flush=True)
    Path('true-initial-clock.json').write_text(json.dumps({'columns':['clock','diameter_sample','axis_x','axis_y',
        'radius_peak_v','radius_peak_phi','axis_change','half_chord_change','axis_ratio','half_chord_ratio'],
        'rows':rows}))
if __name__=='__main__':main()
