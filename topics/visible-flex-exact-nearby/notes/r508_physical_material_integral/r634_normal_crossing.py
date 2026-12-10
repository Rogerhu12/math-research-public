"""Crossing number of the axial comparison in the full physical frame enclosures."""
from pathlib import Path
src=Path(__file__).with_name('r634_physical_outer_skirts.py').read_text()
ix=src.index('    dg=-2')
exec(src[:ix]+"""
    axis_n=dot3(axis,[row[2] for row in frame])
    length=Ball(.75,1e-15).sqrt()
    height=axis_n-length*u
    deriv=-p*axis_u-q*axis_v
    margin=np.maximum(np.maximum(low(height),low(-height)),low(s*deriv))
    undecided=(low(height)<=0)&(low(-height)<=0)
    print('normal height',float(low(-s*height)[0]),float(low(s*height)[-1]),
          'margin',float(margin.min()),'possible',int(undecided.sum()),
          'derivative',float(low(s*deriv)[undecided].min(initial=50.)))
    print('crossing slopes',lo(u),hi(u))
    print('failure cells',np.flatnonzero(margin<=0)[:5].tolist())
if __name__=='__main__':
    n=16384
    rows=load_data(Path(sys.argv[1]),Path(sys.argv[2]),n)
    assert min(a[0] for a in rows)<5<max(a[0] for a in rows)
    for row in rows:test(n,*row)
""")
