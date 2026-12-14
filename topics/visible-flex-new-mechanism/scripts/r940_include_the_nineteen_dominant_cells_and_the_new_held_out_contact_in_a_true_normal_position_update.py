"""Fit both exchanged caps at the nineteen original high-price cells and the new competitor."""
from r940_fit_a_smooth_normal_displacement_at_the_true_continuous_material_contacts_of_the_quartic_motion import *


def extended_grid(setup, evaluation=False):
    cells = [[6,50],[93,60],[30,50],[95,55],[99,60],[3,60],[96,55],[99,76],[96,92],[118,50],[97,92],[31,50],[41,58],[46,58],[93,92],[40,60],[94,60],[92,92],[111,58],[103,59],[104,59],[103,60]]
    fractions = [.12,.36,.68,.91] if evaluation else [.08,.45,.80]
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
    angles.add(73*np.pi/340)
    radii.add(polar[59]+.5*(polar[60]-polar[59]))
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
    extra=[(int(np.argmin(abs(D.N.v-(polar[k]+.45*(polar[k+1]-polar[k]))))),
            int(np.argmin(abs(D.N.phi-(az+.45)*np.pi/480)))) for az,k in cells]
    extra.extend([(int(np.argmin(abs(D.N.v-(polar[59]+.5*(polar[60]-polar[59]))))),int(np.argmin(abs(D.N.phi-73*np.pi/340)))),(i,j)])
    return D,i,j,sorted(set(extra))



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
    D,Y=archive(setup,old,plan,x,160,3,3,'uniform-normal-train.npy',records,16)
    normals=NormalAtlas(D,Y)
    train=normal_rows(CombinedContacts(D,Y),D,Y,normals)
    del Y
    Path('uniform-normal-train.npy').unlink()
    target,i,j,extra=extended_grid(setup)
    arc=stored(target,old,plan,x,records,16,3,'sharp-normal-train.npy')
    fine=normal_rows(CombinedContacts(target,arc,train.knots,extra),target,arc,normals)
    train.join(fine)
    del fine,arc
    Path('sharp-normal-train.npy').unlink()
    train.step_scale=3.
    train.coefficient_limit=.9
    train.iterations=16
    knots,pol,score=train.fit()
    del train
    np.savez_compressed('normal-nineteen-control.npz',knots=knots,coefficients=pol[:,0],
                        normal_knots=normals.knots,normal_coefficients=normals.coeff)
    assert np.abs(pol[:,1:]).max()==0.
    target,i,j,_=extended_grid(setup,True)
    base=stored(target,old,plan,x,records,4,6,'sharp-normal-held.npy')
    result=dict(score=score,sharp_pair=sharp_pair(target,base,knots,pol,i,j,field=normals.change))
    for a in (0.,.12,.25,.50):
        result['near_'+str(a)]=entire(setup,old,plan,x,target,base,knots,pol,a,records,field=normals.change)
    del base
    Path('sharp-normal-held.npy').unlink()
    held,Y=archive(setup,old,plan,x,170,4,6,'uniform-normal-held.npy',records,4)
    for a in (0.,.12,.25,.50):
        result['uniform_'+str(a)]=entire(setup,old,plan,x,held,Y,knots,pol,a,records,field=normals.change)
    Path('normal-nineteen-result.json').write_text(json.dumps(result,default=float))


if __name__=='__main__':
    main()
