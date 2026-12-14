"""An integrated necessary condition for the same material position field at every time."""
from r940_fit_whole_cap_positions_against_the_true_continuous_quartic_contact_clocks import *


def balanced_area_density(jets, weights=None):
    """Return numerical densities of the temporal stress in each material area coordinate."""
    jets = np.asarray(jets, dtype=float)
    count = len(jets)
    if weights is None:
        weights = np.ones((count, 1))
    weights = np.asarray(weights, dtype=float)
    design = [np.ones(count)]
    for w in weights.T:
        design.extend((jets * w[:, None, None]).reshape(count, 6).T)
    for i, w in enumerate(weights.T):
        for v in weights.T[:i+1]:
            q = w*v
            if np.ptp(q) != 0:
                design.append(q)
    design = np.column_stack(design)
    # Center and scale each nonconstant column. Exact algebra gives the same span.
    design[:, 1:] -= design[:, 1:].mean(axis=0)
    sizes = np.linalg.norm(design, axis=0)
    design = design[:, sizes > 0] / sizes[sizes > 0]
    qf, sv, _ = np.linalg.svd(design, full_matrices=False)
    # Keeping even numerically singular extra left vectors can only shrink the test.
    centered = jets - jets.mean(axis=0) if weights.shape[1] == 1 and np.all(weights == 1.) else jets
    grams = centered.transpose(0, 2, 1) @ centered
    fields = grams[:, [0, 0, 1], [0, 1, 1]]
    fields = fields - fields.mean(axis=0)
    rem = fields - qf @ (qf.T @ fields)
    left, val, maps = np.linalg.svd(rem, full_matrices=False)
    detform = np.array([[0., 0., .5], [0., -1., 0.], [.5, 0., 0.]])
    matrix = (val[:, None] * maps) @ detform @ (maps.T * val[None, :])
    eig, vec = np.linalg.eigh(matrix)
    j = np.abs(eig).argmax()
    a = left @ vec[:, j]
    a /= np.sum(np.abs(a))
    value = np.sum(a[:, None] * fields, axis=0)
    return np.sqrt(abs(value[0]*value[2]-value[1]**2)), np.max(np.abs(a @ design)), sv[-1]


def integrate(setup,old,plan,x,records,az,rad):
    D, base = archive(setup,old,plan,x,az,rad,3,'temporal-jets.npy',records,2)
    nr,na = len(D.N.v),len(D.N.phi)
    potential = np.zeros((nr,na))
    areas = np.zeros_like(potential)
    nullerr = 0.
    for i, v in enumerate(D.N.v):
        speed = D.N.L*D.N.C*(1.-v)
        jets = np.moveaxis(np.asarray(base[:,1:3,:,i,:]),(1,2,3),(3,2,1))
        assert jets.shape == (143,na,3,2)
        areas[i] = speed*np.linalg.norm(np.cross(jets[0,:,:,0],jets[0,:,:,1]),axis=-1)
        for k in range(na):
            density, err, _ = balanced_area_density(jets[:,k])
            nullerr = max(nullerr,err)
            potential[i,k] = speed*density
    # Angular trapezoid; append the collapsed polar circle for the radial trapezoid.
    def whole_integral(f):
        along = np.trapezoid(f,x=D.N.phi,axis=1)
        return float(8*np.trapezoid(np.r_[along,0.],x=np.r_[D.N.v,1.]))
    value = whole_integral(potential)
    area = whole_integral(areas)
    diam = 2.986596
    tube_area = (107/75)*np.pi*diam**2
    radius = .2985
    eta = .000075
    nearby = (1+eta/radius)*area+4*np.pi/(3*radius)*((radius+eta)**3-radius**3)
    j = np.unravel_index(np.argmax(potential),potential.shape)
    out=dict(az=az,rad=rad,first_half_clocks=len(base),initial_area=area,balanced_area=value,
        absolute_tube_floor_ppm=1.e6*value/(value+tube_area),
        matched_initial_window_floor_ppm=1.e6*value/(value+nearby),sampled_tube_area=nearby,
        largest_native_density=float(potential[j]),native_site=[float(D.N.v[j[0]]),float(D.N.phi[j[1]])],
        null_numerical_residual=nullerr)
    print('SAMPLED_TEMPORALLY_BALANCED_AREA',json.dumps(out),flush=True)
    del base
    Path('temporal-jets.npy').unlink()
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
    result = [integrate(setup,old,plan,x,records,az,rad) for az,rad in ((80,2),(144,3))]
    Path('balanced-area.json').write_text(json.dumps(result))


if __name__=='__main__':
    main()
