"""Restore all seven prior corrections and use a denser set of contacts
on the remaining three pairs. The verification uses the full time
polynomials and both signed curvature tests throughout every new cell.
"""
import r940_close_the_seventeen_remaining_pairs_on_both_sides_of_the_142_links_at_radius_299 as old
import inspect
from r940_close_the_seventeen_remaining_pairs_on_both_sides_of_the_142_links_at_radius_299 import (
 d,m,g,c,q,sys,Path,A,one,zero,panel,curves,Counter,report,json,hashlib,np,mp,time,start)

def needed():
    old.needed_original()
    recap=json.loads(Path('last/global-recap-0.json').read_bytes())
    seen=set()
    for row in recap:
        i=row['region']
        data=Path('last/global-vertices-%d.json'%i).read_bytes()
        assert hashlib.sha256(data).hexdigest()==row['vertex']
        nodes,recs=json.loads(data)
        old.configure(nodes)
        assert old.region==i
        z=np.zeros((2,72,old.columns,3),dtype='int64')
        for side,t,v in recs:
            assert side in (0,1) and 0<=t<71 and not z[side,t].any()
            z[side,t]=v
        source,parity=old.restrictions()
        assert np.array_equal(z.ravel(),z.ravel()[source]*parity)
        data=Path('last/global-support-%d.json'%i).read_bytes()
        assert hashlib.sha256(data).hexdigest()==row['sha256']
        details=json.loads(data)
        assert {(j,k) for j,k,*_ in details}==old.active
        assert old.active.isdisjoint(seen)
        seen.update(old.active)
        for j,k,level,stats,geo,travel,end,bad in details:
            assert not bad and level<=74.9
            old.allprices[j,k]=level
            old.previous_fields.setdefault((j,k),[]).append((z,old.indices,old.active))
    assert len(seen)==258
    report('RESTORED',layer='full258',count=len(seen),distribution=Counter(old.allprices.values()))
    old.focus={pair for pair,v in old.allprices.items() if v>old.threshold}
    assert old.focus=={(3,76),(54,76),(57,76)}
    return [[[ (i,j) for i in range(a,b+1) for j in range(75,78)] for a,b in [(2,4),(53,58)]]]

def main():
    old.needed_original=old.needed
    old.needed=needed
    old.goal=74.675
    old.steps=64
    # Retain all checker and interpolation definitions unchanged.
    f=inspect.getsource(old.samples)
    f=f.replace('(33,129)','(65,257)').replace('(17,65)','(33,129)')
    f=f.replace(')>=96',')>=380').replace('>.081','>.039').replace('>.021','>.0095')
    f=f.replace('v[sl],24','v[sl],32')
    exec(f,old.__dict__)
    f=inspect.getsource(old.contacts).replace('[:1200]','[:2300]')
    exec(f,old.__dict__)
    f=inspect.getsource(old.recover).replace('range(11)','range(13)').replace('it==10','it==12')
    f=f.replace('threshold+.001-.045*it','threshold-.003-.015*it')
    f=f.replace('.77 if peak<=best+.03 else .40','.58 if peak<=best+.012 else .31')
    exec(f,old.__dict__)
    old.main()
if __name__=='__main__':main()