"""Store the actual accepted position field in native-coordinate columns and recheck it."""
from r940_stabilize_the_global_stress_updates_and_reprice_the_actual_full_tangent_circle import *


def raw_secants(base):
    middle=base[142]
    answer=[]
    for axis in range(3):
        end=0 if axis==0 else -1
        ratios=[base[j,0,axis,0,end]/middle[0,axis,0,end] if axis<2 else 1. for j in ANCHORS]
        answer.append(np.stack([base[j,:,axis]-r*middle[:,axis] for j,r in zip(ANCHORS,ratios)]))
    return answer


def convert(table,transform):
    centers=table['centers'];physical=table['co']
    T=[transform['transform_'+str(c)] for c in range(3)]
    counts=[t.shape[0]+2*len(centers) for t in T]
    assert physical.shape==(len(CLOCKS),sum(counts))
    pieces=np.split(physical,np.cumsum(counts)[:-1],axis=1)
    raw=[]
    for columns,t in zip(pieces,T):
        old=t.shape[0]
        raw.append(np.concatenate((columns[:,:old]@t,columns[:,old:]),axis=1))
    return np.concatenate(raw,axis=1)
def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40);m=int(sys.argv[6])
    table=np.load('new-stress-controls.npz',allow_pickle=False)
    transform=np.load('original-secant-transforms.npz',allow_pickle=False)
    centers=table['centers'];co=convert(table,transform)
    assert np.array_equal(table['clocks'],CLOCKS)
    payload=json.dumps(dict(anchors=list(ANCHORS),clocks=CLOCKS.tolist(),centers=centers.tolist(),co=co.tolist()),
                       separators=(',',':'),allow_nan=False)
    Path('canonical-macro-update.json').write_text(payload)
    print('CANONICAL_COORDINATES',hashlib.sha256(payload.encode()).hexdigest(),payload,flush=True)
    angles,W=stress_matrix(16)
    summary={}
    for az,n,low,high in [(112,3,75.89,75.895),(196,5,75.945,75.95),(154,4,76.438,76.442)]:
        D,base=recover_positions(setup,old,plan,x,az,n,'canonical-'+str(az)+'.npy')
        fields=localized_fields(D,raw_secants(base),centers)
        s=true_retest(D,base,fields,co,angles,W,'CANONICAL_TEST_'+str(az))
        assert low<s['minimax_ppm'][0]<=s['minimax_ppm'][1]<high,s
        summary[str(az)]=s
        del fields,D,base
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(summary,default=int))
    np.savez_compressed('cap-controls-'+str(m)+'.npz',co=co,clocks=CLOCKS,centers=centers)
if __name__=='__main__':main()
