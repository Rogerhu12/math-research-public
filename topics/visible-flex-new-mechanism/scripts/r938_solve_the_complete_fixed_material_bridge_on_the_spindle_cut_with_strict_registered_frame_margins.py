"""Build, fit and independently read one complete fixed-material surface from the admitted geometry."""
import argparse
from bisect import bisect_right
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import ctx
import r938_enclose_the_six_true_spindle_traces_at_every_returned_material_label as true_cut
import r938_fit_the_complete_registered_spindle_bridge_after_equalizing_each_physical_quarter_latitude as root
import r938_transport_the_two_physical_rims_without_a_short_position_collar_and_restore_the_transverse_mirror_jet as carrier
import r938_move_one_registered_spindle_surface_in_original_material_coordinates_with_fixed_hard_rims_and_mirrors as real



class FixedRadius:
    """The identical piecewise rational radius used by the directed quarter certificate."""
    def __init__(self,ref):
        self.knots=list(map(Fraction,ref['physical_knots']))
        self.coefficients=[]
        p,v=Fraction(ref['p0']),Fraction(ref['v0'])
        factors=[list(map(Fraction,r)) for r in [ref['weight'],*ref['curvature_carriers'],ref['a']]]
        for j,(l,r) in enumerate(zip(self.knots[:-1],self.knots[1:],strict=True)):
            acc=[Fraction(1)]
            for f in factors:
                new=[Fraction(0)]*(len(acc)+1)
                for i,a in enumerate(acc):
                    new[i]+=a*f[j]
                    new[i+1]+=a*(f[j+1]-f[j])
                acc=new
            h=r-l
            # Local coordinate x=(s-l)/h. The two antiderivatives start from p,v.
            P=[p,h*v,*[h*h*a/((i+1)*(i+2)) for i,a in enumerate(acc)]]
            self.coefficients.append(P)
            p=sum(P);v+=h*sum(a/(i+1) for i,a in enumerate(acc))
        if (p,v)!=(Fraction(ref['p1']),Fraction(ref['v1'])):
            raise ValueError('The fixed material does not have its two certified radial moments')

    @lru_cache(maxsize=2048)
    def __call__(self,s):
        x=Fraction.from_float(float(s))
        if x<0 or x>self.knots[-1]:raise ValueError('Physical station outside the selected fixed meridian')
        i=min(max(bisect_right(self.knots,x)-1,0),len(self.coefficients)-1)
        a=(x-self.knots[i])/(self.knots[i+1]-self.knots[i]);value=Fraction(0)
        for c in reversed(self.coefficients[i]):value=value*a+c
        return float(value)


class SelectedRim(root.prior.Complete):
    def __init__(self,cut_radius,*args):
        super().__init__(*args);self.cut_radius=cut_radius
    def ends(self,u):
        key=u.tobytes()
        if key not in self.memo:
            first=[];last=[]
            for start in range(0,len(u),64):
                v=u[start:start+64]
                first.append(root.prior.parent.geom.AngleRead(self.wa,v,32768).all(self.cf))
                end=self.R.jet((self.cut_radius-self.c.P)/self.c.v,v,arrival=True)[0]
                end[0,0,:,2]+=self.dh;last.append(end)
            self.memo[key]=[np.concatenate(a,axis=2) for a in (first,last)]
        return self.memo[key]


class WholeCut(root.Full):
    def __init__(self,portbody,*args):
        self.portbody=portbody;super().__init__(portbody,*args)
    def ends(self,u):return self.portbody.ends(u)


class PreliminaryCut(WholeCut):
    """The same two registered rims in their original quarter coordinate."""
    def position(self,s,u):
        uv=u%(2*np.pi);Q=np.pi/2;g=np.minimum((uv/Q).astype(int),3)
        r=np.where(g%2==0,uv-g*Q,(g+1)*Q-uv);t=np.clip(r/Q,0.,1.)
        flip=np.stack((np.where((g==0)|(g==3),1,-1),np.where(g<2,1,-1),np.ones_like(g)),axis=-1)
        sign=np.where(g%2==0,1,-1)
        native=self.ends(uv);projected=self.model.ends(r)
        dif=[a-b*flip[None,None]*np.array([sign**j for j in range(3)])[None,:,:,None]
             for a,b in zip(native,projected,strict=True)]
        self.parity=np.max([np.max(np.linalg.norm(row,axis=-1),axis=-1) for row in dif],axis=0)
        ans=[];ports=self.model.rims(t)
        for x in s:
            C,D,_,_=self.model.fields(float(x),t,self.width,self.bulge,ports)
            native=C+D
            W=np.stack([native[i,j]*flip*((sign/Q)**j)[:,None] for i,j in root.prior.parent.orders])
            for side,delta in enumerate(dif):
                if abs(x-side*self.f.L)>=self.op['port_width']:continue
                for k,(i,j) in enumerate(root.prior.parent.orders):
                    for b in range(3):W[k]+=root.proto.radial_card(x,self.f.L,side,self.op['port_width'],b)[i]*delta[b,j]
            ans.append(W)
        return np.stack(ans,axis=1)


def layout(full,control,op,spec,donor,knots=False):
    nr,na,dr,du=spec;L=full.model.L
    u=np.unique(np.r_[np.arange(4)*np.pi/2,2*np.pi*(np.arange(na)+du)/na])
    s=np.unique(np.r_[0.,L,L*(np.arange(1,nr-1)+dr)/(nr-1),
        full.model.axis.knot if knots else full.model.axis.knot[::4]])
    W=full.position(s,u);p=np.array([full.portbody.radius(float(z)) for z in s])
    evaluated_p=np.array([full.model.axial(float(z))[0][0] for z in s])
    p_error=float(np.max(abs(p-evaluated_p)))
    if p_error>1e-11:raise ArithmeticError('Floating mirror quadrature did not evaluate the fixed radius')
    hard=full.ends(u)
    seams=[np.max(np.linalg.norm(W[:,j]-root.prior.parent.six(d),axis=-1),axis=1).tolist()
        for j,d in zip((0,-1),hard,strict=True)]
    if np.max(seams)>5e-7:raise ValueError('Complete physical six-trace seam changed')
    g=real.FixedMaterial(s,u,p,W,control,donor,full.f.height)
    rep=dict(seams=seams,station_count=len(s),angle_count=len(u),mirror_radius_evaluation_error=p_error,
        full_projection_nine_error=full.parity.tolist(),arclength_registered=bool(full.reports))
    if full.reports:rep.update(minimum_center_margin=float(min(x['center_margin'] for x in full.reports)),
        root_amplitudes=[float(min(x['root'] for x in full.reports)),float(max(x['root'] for x in full.reports))],
        minimum_length_derivative=float(min(x['root_derivative'] for x in full.reports)),
        minimum_positive_parameter_speed=float(min(x['material_positive_lower'] for x in full.invs)),
        true_to_spline_speed_relative=float(max(x['physical_to_interpolated_speed_error'] for x in full.invs)))
    return g,rep


def jsonvalue(obj):
    if isinstance(obj,np.generic):return obj.item()
    if isinstance(obj,np.ndarray):return obj.tolist()
    raise TypeError('Cannot serialize '+type(obj).__name__)


def main():
    cli=argparse.ArgumentParser()
    for k in ('config','parent','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator']
    out=args.out;out.mkdir(parents=True,exist_ok=True)
    now=time.perf_counter_ns();doc=dict(status='entered',new_axis_programs=0,new_shoulder_or_cap_solves=0,
        seeds=[],steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-now
        q=out/'summary.tmp';q.write_text(json.dumps(doc,default=jsonvalue,allow_nan=False)+'\n');q.replace(out/'summary.json')
    def write_npz(name,**obj):return root.prior.archive(out/name,**obj)
    save()
    try:
        for pin in cfg['files']:
            path=args.parent/pin.get('as_name',pin['name'])
            with path.open('rb') as f:
                if path.stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('The selected finite geometry or shoulder field changed')
        loc=lambda i:args.parent/cfg['files'][i].get('as_name',cfg['files'][i]['name'])
        result=json.loads(loc(3).read_bytes())
        if not result['selected_continuation'] or result['strict_latitude']['physical_exclusions'] or result['strict_registered_meridians']['excluded_for_registered_data']:
            raise ValueError('The parent records a strict obstruction or an unresolved terminal registration outside its window')
        with np.load(loc(2),allow_pickle=False) as z:axes={k:z[k].copy() for k in z.files}
        radius=FixedRadius(json.loads(str(axes['rational_radius_definition'])))
        L,H=float(axes['L']),float(axes['height']);record=result['fixed_input']
        if L!=record['length'] or H!=record['pole_height']:raise ValueError('The frozen metric, length or cap placement changed')
        with np.load(loc(0),allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();lower=z['six_at_labels'].transpose(1,0,2,3).copy()
        with np.load(loc(1),allow_pickle=False) as z:
            cap,ruled=root.prior.receiver(z);upper=z['physical_covered_cap_six'].copy()
            actual_cut=record['final_radius']
            if not .43<=actual_cut<=.70 or abs(actual_cut-.55)<1e-8:raise ValueError('The receiving circle was not changed')
            stored_labels=z['material_u'].copy()
            end=ruled.jet((actual_cut-cap.P)/cap.v,stored_labels,arrival=True)[0]
        with np.load(loc(4),allow_pickle=False) as port:
            check=end.copy();check[0,0,:,2]+=H-cap.H
            if (float(port['p'])!=actual_cut or float(port['height'])!=H or not np.array_equal(port['u'],stored_labels)
                    or np.max(np.abs(check-port['nine']))>1e-10):
                raise ValueError('The complete meridian search and the convex-length surface use different receiving rims')
            ctx.prec=op['receiver_precision']
            doc['true_spindle_six']=true_cut.RuledSpindle(actual_cut,H).compare(port['u'],port['nine'])
            save()
        used=np.linspace(cap.P,.75,19)<actual_cut
        upper=np.concatenate((upper[:,:28],upper[:,28:][:,used],root.prior.parent.six(end)[:,None,::2]),axis=1)
        waist=root.prior.parent.prev.relief.Waist(cfg['design'],160)
        parents=SelectedRim(actual_cut,carrier.geom.lift.MirrorLift(axes),cf,waist,cap,ruled,(lower,upper),op,{})
        parents.radius=radius
        curves=carrier.Curves(axes,root.Ports(parents),op)
        control=real.PositionControls(L,op['control_breaks'],op['angular_modes'])
        rad=record['working_ball'];dh=H-cap.H;donors=[(lower,0.),(upper,dh)]
        short=[(w[:,::2,::3],s) for w,s in donors]
        zero=np.zeros(control.size)
        doc.update(fixed_input=record,hard_turn_junctions=result['permanent_zero_knots'],control_size=control.size,
            finite_axis_trace=curves.trace_read,raw_hard_corner_identity_error=curves.port_identity_error,
            two_axes_to_raw_rim_transverse_reconciliation=curves.angle_endpoint_error)
        save();best=None
        def whole(spec):
            kind,width,bulge=spec
            cls=WholeCut if kind=='registered' else PreliminaryCut
            return cls(parents,curves,(width,bulge),op['register_order'],op,(lower,upper))
        for pair in op['seed_charts']:
            try:
                work,read=layout(whole(pair),control,op,op['work'],short)
                check,read2=layout(whole(pair),control,op,op['selection'],short)
                a=work.inspect(zero,rad,False,op)[0];b=check.inspect(zero,rad,False,op)[0]
                score=max(real.score(a),real.score(b));rec=dict(ray=pair,layouts=[read,read2],physical=[a,b])
                if np.isfinite(score) and (best is None or score<best[0]):best=(score,pair,work,check)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec=dict(ray=pair,failed=repr(e))
            doc['seeds'].append(rec);save()
        if best is None:
            doc['status']='no_regular_seed_on_both_layouts';save();return
        old,pair,work,check=best;doc['fixed_length_ray']=pair;z=zero.copy()
        for tr in op['physical_trusts']:
            d,entry=real.direction(work,z,op,rad,tr);entry.update(center=z.tolist(),direction=None if d is None else d.tolist(),trial=[],accepted=0)
            doc['steps'].append(entry);save()
            if d is None:continue
            selected=(old,z.copy(),0.)
            for frac in op['fractions']:
                trial=z+frac*d
                try:
                    reads=[v.inspect(trial,rad,False,op)[0] for v in (work,check)]
                    score=max(map(real.score,reads));entry['trial'].append(dict(fraction=frac,physical=reads))
                    if score<selected[0]-1e-8:selected=(score,trial,frac)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:entry['trial'].append(dict(fraction=frac,failed=repr(e)))
                save()
            old,z,entry['accepted']=selected
            entry['selected']=z.tolist();entry['merit']=float(old)
            write_npz('last-complete-world-controls.npz',control=z,chart=pair[0],ray=pair[1:],length=L,height=H);save()
        for i,spec in enumerate(op['held']):
            held,read=layout(whole(pair),control,op,spec,donors,True)
            rec,_,W=held.inspect(z,rad,False,op)
            axes_u=np.searchsorted(held.u,np.arange(4)*np.pi/2)
            rec['free_field_six_vs_fixed_mirrors']=np.max(np.linalg.norm((W-held.base)[:,:,axes_u],axis=-1),axis=(1,2)).tolist()
            rec['free_field_six_vs_fixed_ports']=np.max(np.linalg.norm((W-held.base)[:,[0,-1]],axis=-1),axis=(1,2)).tolist()
            name='new-whole-registered-spindle-%d.npz'%i
            dat=write_npz(name,s=held.s,u=held.u,p=held.p,six=W,control=z,ray=pair,length=L,height=H)
            doc['held'].append(dict(registered=read,physical=rec,archive=dat));save()
        doc.update(status='complete_two_independent_world_reads',
            scope='The selected complete marked map is evaluated with one fixed chart and both actual hard rims. The added functions are positions in the original fixed material labels. Every reported first and second derivative is from that same resulting map. The chosen signed normal balls and all spectral readings are finite tests; no continuous reach bound is inferred.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
