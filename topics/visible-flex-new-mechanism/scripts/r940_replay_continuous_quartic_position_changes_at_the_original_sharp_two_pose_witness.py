"""Repeat the original sharp two-pose witness with the archived position correction."""
import inspect
import textwrap

from scipy.linalg import eigvalsh
import r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole as geometry
from r940_fit_whole_cap_positions_against_the_true_continuous_quartic_contact_clocks import *


def material_grid(setup):
    cells = [(6, 50), (30, 50), (93, 60), (95, 55)]
    fractions = [.025, .10, .25, .45, .65, .85, .975]
    polar = np.asarray(setup.sites)
    angles = set([0.])
    radii = set([0.])
    for j, k in cells:
        angles.update((j+v)*np.pi/480 for v in fractions)
        radii.update(polar[k]+v*(polar[k+1]-polar[k]) for v in fractions)
    x = -.306890212
    subrad = .103048978
    phi = (6+(1+x)/2)*np.pi/480
    radius = polar[50]+subrad*(polar[51]-polar[50])
    angles.add(phi)
    radii.add(radius)
    left = np.array(sorted(angles))
    longitude = np.r_[left,np.pi/4,np.pi/2-left[::-1]]
    radius_samples = np.array(sorted(radii))
    # Keep every source formula and evaluate its angular jets at the requested sites.
    old = geometry.Nodes.__init__
    body = textwrap.dedent(inspect.getsource(old))
    needle = 'self.phi=phi=np.linspace(0.,np.pi/2,st["az"]+1)'
    assert body.count(needle) == 1
    namespace = dict(old.__globals__, requested_longitude=longitude)
    exec(body.replace(needle,'self.phi=phi=requested_longitude.copy()'),namespace)
    geometry.Nodes.__init__ = namespace['__init__']
    try:
        D = Domain(setup,np.r_[radius_samples,1.],len(longitude)-1,1)
    finally:
        geometry.Nodes.__init__ = old
    assert np.array_equal(D.N.phi,longitude) and np.allclose(D.N.v,radius_samples,rtol=0,atol=1.e-15)
    i = int(np.argmin(abs(D.N.v-radius)))
    j = int(np.argmin(abs(D.N.phi-phi)))
    print('MATERIAL_POINT',i,j,phi,radius,'full_grid',len(D.N.v),len(D.N.phi),flush=True)
    return D,i,j


def sharp_pair(D,base,knots,pol,i,j,field=None):
    def delta(k):
        if field is None:
            return physical_change(D,base[k],knots,pol[k])
        return field(D,k,knots,pol[k])
    t = .411285846
    times = np.arange(5)/4
    factors = np.array([np.prod((t-np.delete(times,k))/(time-np.delete(times,k))) for k,time in enumerate(times)])
    assert abs(factors.sum()-1.) < 1.e-14
    first = 4*21
    left = np.tensordot(factors,base[first:first+5],axes=1)
    alpha = 4*t - 1.
    corr_left = ((1-alpha)*delta(first+1) + alpha*delta(first+2))
    right = base[0]
    corr_right = delta(0)
    out = {}
    for a in (0.,.12,.5,1.):
        A = left[1:3,:,i,j] + a*corr_left[1:3,:,i,j]
        B = right[1:3,:,i,-1-j] + a*corr_right[1:3,:,i,-1-j]
        B = B.copy()
        B[1] *= -1.
        lam = eigvalsh(A@A.T,B@B.T)
        cost = 1.e6*np.max(abs((lam-1)/(lam+1)))
        out[str(a)] = float(cost)
        print('SHARP_REAL_PAIR',a,cost,flush=True)
    # Locate any reconstruction or label convention error before the continuous-clock test.
    assert abs(out['0.0']-74.7484379010883) < .0003,out
    return out


def main():
    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    coeff = np.load('quarter-position-field.npz',allow_pickle=False)
    knots,pol = coeff['knots'],coeff['coefficients']
    D,i,j = material_grid(setup)
    base = np.lib.format.open_memmap('targeted-quarter.npy',mode='w+',dtype='float64',
                     shape=(285,6,3,len(D.N.v),len(D.N.phi)))
    G = basis(D,old,False)
    for idx,(_,_,Y,_) in enumerate(position_stream(D,G,plan,x,records,4)):
        base[idx] = Y
    assert idx == 284
    base.flush()
    result = {'original_pair':sharp_pair(D,base,knots,pol,i,j)}
    for a in (0.,.12,.5,1.):
        result[str(a)] = entire(setup,old,plan,x,D,base,knots,pol,a,records)
    Path('targeted-quarter-result.json').write_text(json.dumps(result,default=float))

if __name__=='__main__':
    main()
