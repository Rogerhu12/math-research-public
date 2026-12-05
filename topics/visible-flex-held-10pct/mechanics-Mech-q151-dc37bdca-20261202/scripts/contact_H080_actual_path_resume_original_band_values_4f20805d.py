"""Continue a measured H080 compliant path with its own archived weights on the same material support."""
import argparse
from hashlib import sha256
import inspect
import json
from pathlib import Path
import sys
import traceback

BASE=Path(__file__).resolve().parents[1]

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def require(condition,message):
    if not condition:
        raise ValueError(message)

def changed(function, replacements, extra):
    source=inspect.getsource(function)
    for before,after in replacements:
        require(source.count(before)==1,'Different measured source: '+function.__name__)
        source=source.replace(before,after)
    scope=dict(function.__globals__,**extra)
    exec(compile(source, str(Path(__file__).resolve())+'::'+function.__name__, 'exec'),scope)
    return scope[function.__name__]

def run(a):
    require(digest(a.weight_plan)==a.weight_plan_sha256,'Different target weight registration')
    w=json.loads(a.weight_plan.read_bytes())
    for n,h in w['operators'].items():
        require(digest(BASE/'scripts'/n)==h,'Different chronological transport '+n)
    require(digest(a.registration)==a.registration_sha256==w['source_registration_sha256'] and
            digest(a.resume)==a.resume_sha256==w['resume_registration_sha256'],'Different start reconstruction')
    a.weight_source=BASE/w['source_weight_path']
    require(digest(a.weight_source)==w['source_weight_sha256'],'Different original 38-band source')
    a.profile='archived_36_and_own_native_outer'
    import contact_639_first_return_primary_source_disk_4f20805d as resume
    import contact_H080_compliant_natural_A_first_return_4f20805d as owner
    import contact_original_synchronous_pad_quadrature_4f20805d as donor
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    require(digest(owner.__file__)==w['source_material_kernel_sha256']==w['original_accepted_implementation'],'Different H080 owner')
    for n,h in resume.HELPERS.items():
        require(digest(BASE/'scripts'/n)==h,'Different original continuation helper '+n)
    parent=json.loads(a.resume.read_bytes())
    plan=json.loads(a.registration.read_bytes())
    require(parent['owner_module']==owner.__name__ and plan['end'] in ('sync','free') and
            w['fixture']=='H080-compliant-'+plan['end'],'Different compliant fixture')
    with_root=a.grid_dir/'registered_quadrature_receipt'
    rr,pack=branch_archive(parent,with_root)
    with pack:
        raw=member(pack,rr,w['recovered_quadrature_member'])
        require(sha256(raw).hexdigest()==w['original_quadrature_member_sha256'],'Different parent material evidence')
        checked=json.loads(raw)
        grid=checked['grids']['96']
        require(grid['current']==grid['independent']==w['fine_weights'] and
                grid['centers_sha256']==grid['direct_centers_sha256']==w['own_centers_sha256'] and
                checked['fixture']==plan['end'] and checked['profile']==w['own_original_machine_profile'],
                'Previous weight or center evidence belongs to another held field')
    source=BASE/plan['pad_profile']
    require(digest(source)==plan['pad_profile_sha256'] and digest(owner.profiles.__file__)==plan['implementations'][Path(owner.profiles.__file__).name],
            'Different input physical profile')
    profile=json.loads(source.read_bytes())
    require(profile['physical_geometry']==w['physical_geometry'] and profile['old_weights']==w['old_weights'] and
            profile['fine_weights']==w['fine_weights'],'Different H080 weight hashes')
    # Both 0 rows are the same native H080 grid area. Import all 36 interior rows only.
    weights=changed(donor.original_pads,[('            if index is not None:',
                 '            if index is not None and i!=0:')],{})
    previous=owner.execute
    def restore_current_parent(args):
        return owner.restore(args)
    owner.execute=changed(previous,REPLACEMENTS,dict(original_weights=weights,weight_plan=w,restore=restore_current_parent))
    try:
        return resume.execute(a,parent,owner,plan,profile)
    finally:
        owner.execute=previous

REPLACEMENTS=[["                    expected.append(raw(np.linalg.norm(np.cross(ref[1],ref[2]),axis=-1)*wr[:,None]*(2*np.pi/nt)))","                    direct=np.linalg.norm(np.cross(ref[1],ref[2]),axis=-1)*wr[:,None]*(2*np.pi/nt)\n                    expected.append(raw(direct))\n                    check(np.array_equal(direct>0,b.weights>0) and\n                          np.linalg.norm(direct-b.weights)<2e-12*max(np.linalg.norm(b.weights),np.finfo(float).tiny),\n                          'Different directly measured band area')"],["            check(actual==expected and np.array_equal(contact.rest_centers,skin0),","            check(actual==reg['fine_weights'] and actual[0]==expected[0] and np.array_equal(contact.rest_centers,skin0),"],["        cp=Contact(sh,96,3072,param.radius)","        cp=original_weights(a,weight_plan,Contact,sh,param.radius)"],["            declared=np.zeros(639);travel=np.zeros(2)","            check(hist.doc['nodes'] and hist.doc['physical_model']==model_id,'Different chronological model after band transport')\n            last=max(map(int,hist.doc['nodes']))\n            lx,ld,saved=hist.restore(last);bind(lx)\n            check(raw(lx)==saved['actual']['x_sha256'] and raw(ld)==saved['actual']['d_sha256'],'Different actual predecessor')\n            control=LoadedControl(sh,ex,cp,W,param,np.deg2rad(saved['theta_deg']),identity)\n            before_read=high.traversals\n            measured=control.read(high,lx,ld)[2];original=saved['actual']\n            fields=['membrane_J','bending_J','total_potential_J','finger_N','finger_travel_mm','projected_inf',\n                    'upper_drive_torque_Nm','lower_drive_torque_Nm']\n            check(before_read==high.traversals and control.allowed(measured) and\n                  control.operator_identity==saved['operator_identity'] and\n                  all(np.allclose(measured[n],original[n],atol=2e-10,rtol=2e-8) for n in fields),\n                  'Resumed physical controls, held gradient or moments differ')\n            save(a.out/'retained_field_after_band_restore.json',dict(index=last,x=raw(lx),d=raw(ld),original=original,\n                current=measured,extra_shell_traversals=high.traversals-before_read,registered_bands=masses))\n            declared=np.zeros(639);travel=np.zeros(2)"]]

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('registration','resume','weight-plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    for name in ('registration','resume','weight-plan'):
        parser.add_argument('--'+name+'-sha256',required=True)
    parser.add_argument('--through-index',type=int,default=144,choices=range(145))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    try:sys.exit(run(args))
    except Exception as error:
        args.out.mkdir(parents=True,exist_ok=True)
        (args.out/'failure_registered_weights.json').write_text(json.dumps(dict(type=type(error).__name__,error=str(error),
            trace=traceback.format_exc()[-6000:]),indent=2)+'\n')
        raise
