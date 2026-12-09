"""Release the endpoint affine shape alongside all local world and common torus metric controls."""
from fractions import Fraction as Q
from inspect import getsource
from pathlib import Path
import json, subprocess
import numpy as np
from flint import arb, ctx
from scipy import sparse

import r940_continue_the_true_121_phase_torus_bank_with_all_shape_columns_and_the_distributed_relative_metric_differential as distributed
import r940_sharpen_the_complete_initial_diameter_of_the_actual_moved_torus_by_adaptive_directions_of_its_saved_net_and_material_control_hull as width
import r940_transfer_the_enclosed_middle_torus_positions_to_each_genuinely_accepted_endpoint_bounded_spline_step_without_repeating_the_raw_oracle as transfer

previous=distributed.previous
common=distributed.common
old_local=common.local
NREG=135
SLOTS=138
OUTPUT="initial-affine-shape-and-local-material-update-on-the-true-121-phase-torus"


class AffineJet(common.physics.material.JetTensor):
    """The final three vector-control rows at each knot form a world-space 3 x 3 affine increment."""
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        if self.shape!=(13,NREG,3):raise ValueError("unrecognized physical basis")
        self.shape=(13,SLOTS,3)
        self.nd=int(np.prod(self.shape))
        self.nvars=self.nd+int(np.prod(self.hshape))
    def spatial(self,co,idx=(0,1,2,3,4,5)):
        local=super().spatial(co[:,:NREG],idx)
        matrix=np.einsum("tk,kij->tij",self.W,co[:,NREG:],optimize=True)
        return local+np.einsum("tpdc,tce->tpde",self.X[:,:,list(idx)],matrix,optimize=True)
    def vjp(self,a):
        base=super().vjp(a)
        n=13*NREG*3
        load=2*self.L.transpose(0,2,1)[None]@self.logdiff(a)@self.T
        per_time=np.einsum("tpdc,tpde->tce",self.X[:,:,1:3],load,optimize=True)
        affine=np.einsum("tk,tce->kce",self.W,per_time,optimize=True)
        physical=np.concatenate((base[:n].reshape(13,NREG,3),affine),axis=1)
        return np.r_[physical.ravel(),base[n:]]


class AffineRows(old_local.LocalRows):
    def row(self,t,sites,shared=None):
        result=super().row(t,sites,shared)
        affine=sum((self.X[t,p].T@v for p,v in sites),np.zeros((3,3)))
        ids=[];vals=[]
        for k in self.Q[t]:
            ids.extend(3*(k*SLOTS+NREG)+np.arange(9))
            vals.extend((self.m.W[t,k]*affine).ravel())
        extra=sparse.csr_matrix((vals,(np.zeros(len(ids),int),ids)),shape=(1,self.nvar))
        merged=result+extra
        merged.eliminate_zeros()
        return merged


def coherent_directional_bank(old,reg,latest):
    source=np.load(previous.one("directed-initial-position-normal-and-material-grid.npz"))
    receipt=json.loads(previous.one("entire-initial-diameter-and-intrinsic-cover-of-the-current-torus.json").read_text())
    st=source["integer_stations"];den=int(source["coordinate_denominator"])
    if not receipt["complete"] or int(source["unresolved"]) or receipt["leaves"]!=len(st) or den!=10**8:
        raise ArithmeticError("incomplete original intrinsic net")
    ell=Q(*map(int,source["net_radius"]));curv=Q(int(source["curvature_upper"]))
    if ell!=Q(receipt["cover_radius"]) or curv!=Q(receipt["global_curvature_upper"]):
        raise ValueError("intrinsic remainder identity")
    np.ascontiguousarray(st[:,5:11],dtype="<i8").tofile("width-initial-net-boxes.bin")
    initial=transfer.sum_controls([old["reduced_controls"],old["complete_controls"],*reg,*latest],0)
    boxes=[]
    for xyz in initial:
        bounds=[]
        for value in xyz:
            a=den*value;bounds.extend((a.numerator//a.denominator,-((-a.numerator)//a.denominator)))
        boxes.append(bounds)
    np.array(boxes,dtype="<i8").tofile("control-hull-at-initial-step-0.bin")
    source=width.previous.CPP[:width.previous.CPP.index("int main(int argc")]
    body=Path(width.__file__).with_suffix(".cpp").read_text()
    old_condition='if(cell.upper<=best+tol||cell.scale>=(I(1)<<levels))'
    body=distributed.replace_once(body,old_condition,
        'if((cell.scale>=16 && cell.upper<=best+tol)||cell.scale>=(I(1)<<levels))')
    body=distributed.replace_once(body,'closed_upper=std::max(closed_upper,cell.upper);leaves++;continue;',
        '''std::cout<<"LEAF "<<cell.face<<" "<<cell.j<<" "<<cell.k<<" "<<cell.scale<<" "<<cell.upper<<"\\n";
                closed_upper=std::max(closed_upper,cell.upper);leaves++;continue;''')
    Path("affine-body-directed-widths.cpp").write_text("#include <cmath>\n"+source+body)
    subprocess.run(["g++","-std=c++17","-O3","affine-body-directed-widths.cpp","-o","affine-body-directed-widths"],check=True)
    result=subprocess.run(["./affine-body-directed-widths","250","16","1"],check=True,text=True,capture_output=True)
    bank=[];summary=None
    for line in result.stdout.splitlines():
        if line.startswith("LEAF "):
            face,j,k,m,bd=map(int,line.split()[1:]);v=[0,0,0]
            v[face]=m;v[(face+1)%3]=j;v[(face+2)%3]=k
            bank.append([v,m,bd])
        else:summary=list(map(int,line.split()))
    if len(bank)!=summary[2] or summary[1]!=4*(summary[1]-len(bank))+12:raise ArithmeticError("incomplete projective cover")
    save=dict(nodes=summary[1],leaves=len(bank),unit=den,ambient_margin=str(curv*ell**2),directions=bank)
    Path("true-initial-difference-body-directional-cover.json").write_text(json.dumps(save,separators=(",",":")))
    return bank,curv*ell**2,den


def rational(a):return Q(*float(a).as_integer_ratio())


def bound(x):
    if isinstance(x,Q):return arb(x.numerator)/x.denominator
    return arb(x)


def upper(x,unit=10**10):
    y=int(np.ceil(float(x.upper())*unit))
    while not arb(y)/unit>=x:y+=1
    return Q(y,unit)


def lower(x,unit=10**10):
    y=int(np.floor(float(x.lower())*unit))
    while not arb(y)/unit<=x:y-=1
    return Q(y,unit)


def magnitude(u):return sum(x*x for x in u).sqrt()


def row_vector(v,mat):
    return [sum(v[i]*mat[i][j] for i in range(3)) for j in range(3)]


def ball_matrix(m):
    return [[bound(rational(float(v))) for v in row] for row in m]


def vector_interval(a,b):
    l=bound(Q(a));h=bound(Q(b))
    return (l+h)/2+arb(0,((h-l)/2).upper())


def actual_chords(endpoint,layers):
    # The original directed endpoints after the first two material displacements
    # are retained. Later reduced/full increments use exactly the same registered marks.
    labels=[[previous.exact(x) for x in row] for row in endpoint["material_labels"]]
    vectors=[]
    for phase,knot in enumerate((0,-1)):
        shifts=transfer.material.value(transfer.sum_controls(layers,knot),labels,15,9)
        (first,second),_=transfer.material.move_endpoint(endpoint["registered_world_boxes"][phase],shifts)
        first_box,first_error=first
        second_box,second_error=second
        error=bound(first_error+second_error)
        vectors.append([vector_interval(c-b,d-a)+arb(0,error.upper())
                        for (a,b),(c,d) in zip(first_box,second_box,strict=True)])
    return labels,vectors


class EndpointBudget:
    def __init__(self,bank,margin,den,labels,chords,terminal_lower):
        self.chords=chords;self.labels=labels;self.terminal_lower=bound(terminal_lower)
        self.margin=bound(margin);self.unit=[]
        self.guides=[]
        root2=arb(2).sqrt()
        for q,m,numer in bank:
            v=list(map(arb,q));l=magnitude(v);u=[x/l for x in v]
            cap=bound(Q(numer,den));eta=2*root2/m
            self.unit.append((u,cap,eta))
            uv=np.array(q,dtype=float)/np.linalg.norm(q)
            self.guides.append((uv,float(cap)))
    def price(self,co):
        M=[ball_matrix(co[k,NREG:]) for k in (0,-1)]
        F=[magnitude([v for row in a for v in row]) for a in M]
        local=[]
        for phase,knot in enumerate((0,-1)):
            c=[[rational(v) for v in row] for row in co[knot,:NREG]]
            local.append(c)
        diameter_shift=transfer.material.control_diameter(local[0])
        max_ratio=arb(0)
        for v,h,angle in self.unit:
            a=row_vector(v,M[0]);value=h*(magnitude([w+dw for w,dw in zip(v,a)])+angle*F[0])
            max_ratio=max(max_ratio,value.upper())
        D=upper(max_ratio+(1+F[0])*self.margin+bound(diameter_shift))
        lengths=[]
        for phase in (0,1):
            v=self.chords[phase]
            d=row_vector(v,M[phase])
            both=transfer.material.value(local[phase],self.labels,15,9)
            x=[a+b+bound(s-r) for a,b,r,s in zip(v,d,*both)]
            lengths.append(magnitude(x))
        motion=lower(max((lengths[1]-lengths[0]).lower(),(lengths[0]-lengths[1]).lower())/2)
        # Initial reference and this endpoint are different shapes. The diameter of
        # the last parent loses at most the final spline control diameter after its affine step.
        terminal=(1-F[1])*self.terminal_lower-bound(transfer.material.control_diameter(local[-1]))
        image=lower((terminal-bound(D))/2)
        matrices=[np.linalg.norm(mat) for mat in co[:,NREG:]]
        maxnorm=max(sum(rational(x)**2 for x in mat.ravel()) for mat in co[:,NREG:])
        return dict(global_D0_upper=str(D),global_material_motion_lower=str(motion),global_image_motion_lower=str(image),
            maximum_affine_Frobenius=float(max(matrices)),positive_ambient_affine_every_time=maxnorm<1,
            certified=bool(D<=Q(191,20) and motion>=3*D/10 and image>0 and maxnorm<1),
            lengths=[[str(lower(x)),str(upper(x))] for x in lengths])


def direction_rows(system,budget):
    # Tangent rows select initial diameter directions. The independent nonlinear
    # all-direction enclosure in EndpointBudget.price decides acceptance.
    rows=[];bounds=[];n=system.nvar+2
    for v,diam in budget.guides:
        if diam<9.27:continue
        values=(diam*np.outer(v,v)).ravel()
        ids=3*NREG+np.arange(9)
        rows.append(sparse.csr_matrix((values,(np.zeros(9,int),ids)),shape=(1,n)))
        bounds.append(9.5497-diam-float(budget.margin.mid()))
    return sparse.vstack(rows,format="csr"),np.asarray(bounds)

class CertifiedMiddleContacts:
    """Use the stored true raw-coordinate jet and its matching material basis, at each retained point."""
    def __init__(self,latest):
        import r940_compute_genuine_signed_distance_material_two_jets_at_the_middle_contacts_of_the_three_repaired_torus_fields as core
        self.core=core
        data=json.loads(previous.one("directed-true-middle-material-jets-and-curvatures-at-four-successive-torus-worlds.json").read_text())
        if data["three_successors"]!=48222779415 or data["phase"]!="1/2" or data["quantization"]!=2**40:
            raise ValueError("unrecognized previously certified registered middle jets")
        coeff=transfer.sum_controls(latest,6) if len(latest) else [[Q(0)]*3 for _ in range(NREG)]
        self.sites=[]
        for site in data["stages"][-1]["fields"]:
            z=[core.Jet([core.old.ball_from_ints(*v) for v in row]) for row in site["registered_material_twojet"]]
            basis=[(i*9+j,wi*wj) for i,wi in core.cardinal_jet(z[0],15) for j,wj in core.cardinal_jet(z[1],9)]
            w=[[core.old.ball_from_ints(*v) for v in row] for row in site["physical_six"]]
            for k in range(6):
                for axis in range(3):
                    w[k][axis]+=sum(b.a[k]*bound(coeff[j][axis]) for j,b in basis)
            self.sites.append((int(site["source_material"]),basis,w))
    def pencils(self,system):
        cones=[];rhs=[];names=[]
        maximum_error=0.
        rng=np.random.default_rng(6452769)
        probe=rng.uniform(-.03,.03,size=(SLOTS,3))
        target=np.eye(2)
        for number,basis,w in self.sites:
            v=np.array([[float(x.mid()) for x in row] for row in w])
            tangent=v[1:3];gram=tangent@tangent.T
            normal=np.cross(*tangent);normal/=np.linalg.norm(normal)
            W=np.linalg.inv(np.linalg.cholesky(gram))
            second=(v[3:]@normal)[[0,1,1,2]].reshape(2,2)
            estimate=W@second@W.T
            ids=np.array([j for j,a in basis])
            local=np.array([[float(a.a[k].mid()) for j,a in basis] for k in range(6)])
            for sign in (-1,1):
                values=np.einsum("kij,ij->k",old_local.COMPONENTS,target+sign*common.R*estimate)
                block=[]
                for d,matrix in enumerate(old_local.COMPONENTS):
                    M=W.T@matrix@W
                    weight=np.array((M[0,0],2*M[0,1],M[1,1]))
                    vload=weight@v[3:]
                    loads=np.zeros((6,3));loads[1:3]=2*M@tangent-sign*common.R*(np.linalg.solve(gram,tangent@vload))[:,None]*normal
                    loads[3:]=sign*common.R*weight[:,None]*normal
                    q=sparse.lil_matrix((1,system.nvar+2))
                    q[0,(3*(6*SLOTS+ids[:,None])+np.arange(3)).ravel()]=-(local.T@loads).ravel()
                    q[0,3*(6*SLOTS+NREG)+np.arange(9)]=-(v.T@loads).ravel()
                    if d==0:q[0,system.nvar]=-1.
                    block.append(q.tocsr())
                J=sparse.vstack(block,format="csr")
                change=local@probe[ids]+v@probe[NREG:]
                eps=2e-6/(1+np.linalg.norm(W@change[1:3]))
                def trial(factor):
                    y=v+factor*change;T=y[1:3]
                    nn=np.cross(*T);nn/=np.linalg.norm(nn)
                    beta=(y[3:]@nn)[[0,1,1,2]].reshape(2,2)
                    return np.einsum("kij,ij->k",old_local.COMPONENTS,W@(T@T.T+sign*common.R*beta)@W.T)
                actual=(trial(eps)-trial(-eps))/(2*eps)
                sub=J[:,6*SLOTS*3:7*SLOTS*3]
                maximum_error=max(maximum_error,float(np.max(abs(actual+sub@probe.ravel())/(1+abs(actual)))))
                cones.append(J);rhs.extend(values);names.append(("registered_normal_coordinate_focal",number,sign))
        if maximum_error>5e-7:raise ArithmeticError(("registered focal pencil derivative",maximum_error))
        self.local_fd_error=maximum_error
        return sparse.vstack(cones,format="csc"),np.asarray(rhs),names
    def price(self,co):
        B=ball_matrix(co[6,NREG:]);C=[[bound(rational(v)) for v in row] for row in co[6,:NREG]]
        result=[]
        for number,basis,w in self.sites:
            moved=[]
            for k,row in enumerate(w):
                aff=row_vector(row,B)
                moved.append([a+b+sum(bl.a[k]*C[j][axis] for j,bl in basis)
                              for axis,(a,b) in enumerate(zip(row,aff))])
            hi,lo=self.core.curvature(moved)
            interval=[lower(bound(Q(191,200))*lo),upper(bound(Q(191,200))*hi)]
            result.append((number,*interval))
        return dict(lower_max=str(max(v[1] for v in result)),upper_max=str(max(v[2] for v in result)),
            strict_working_exclusions=[v[0] for v in result if v[1]>1],
            verified_working_focal_at=[v[0] for v in result if v[2]<1],materials=len(result))

def main():
    ctx.prec=160
    common.R,common.D=.955,9.55
    old=json.loads(previous.one("two-actual-material-updates-directed-endpoint-motion.json").read_text())
    previous_report=json.loads(previous.one("post-interval-contact-torus-continuation.json").read_text())
    report=json.loads(previous.one(distributed.OUTPUT+".json").read_text())
    if not old["both_proved"] or not previous_report["complete"] or previous_report["accepted_count"]!=3:
        raise ValueError("incomplete registered endpoint source")
    if not report["complete"] or report["parent"]!=48222779415 or report["phase_count"]!=121:
        raise ValueError("only the actual completed 121-phase parent may be continued")
    with np.load(previous.one("supplemental-directed-curvature-materials-on-the-actual-torus.npz")) as labels, np.load(
            previous.one("post-interval-contact-torus-continuation.npz")) as original, np.load(previous.one(distributed.OUTPUT+".npz")) as actual:
        reg=original["extra_world_layers"];latest=actual["extra_world_layers"]
        if len(latest)!=report["accepted_count"] or latest.shape[1:]!=(13,NREG,3):
            raise ValueError("missing parent material displacement")
        world=actual["final_six"];h=actual["final_common_two"];z=actual["material"];t=actual["phases"]
        bank,margin,den=coherent_directional_bank(labels,reg,latest)
    if world.shape!=(121,1612,6,3) or not np.array_equal(z[:2],old["material_labels"]):
        raise ValueError("the 121-phase field or landmark identities have changed")
    layers=[*reg,*latest]
    labels,chords=actual_chords(old,layers)
    all_end=transfer.sum_controls(layers,-1)
    terminal=max(Q(old["terminal_diameter_lower"])-transfer.material.control_diameter(all_end),lower(magnitude(chords[1])))
    budget=EndpointBudget(bank,margin,den,labels,chords,terminal)
    strict_contacts=CertifiedMiddleContacts(latest)
    initial=budget.price(np.zeros((13,SLOTS,3)))
    if not initial["certified"]:raise ArithmeticError(("initial width or macro envelope",initial))
    print("TRUE PARENT ENDPOINTS",json.dumps(initial),flush=True)
    weight=distributed.quadrature(t,z)
    raw_solve=getsource(common.solve)
    def replace(a,b):
        nonlocal raw_solve
        raw_solve=distributed.replace_once(raw_solve,a,b)
    replace("n=system.nvar;N=n+2","n=system.nvar;N=n+2\n    coverage,upper=direction_rows(system,budget)\n    A=sparse.vstack((A,coverage),format='csc');b=np.r_[b,upper]\n    tight_J,tight_h,tight_names=strict_contacts.pencils(system);J=sparse.vstack((J,tight_J),format='csc');h=np.r_[h,tight_h]")
    replace("    identity=sparse.eye(N,format=\"csc\")",
        "    bounds[:3*NREG]=np.minimum(bounds[:3*NREG],.00135)\n    identity=sparse.eye(N,format=\"csc\")")
    replace('    linear_names.append(("macro",))','    linear_names.append(("macro",))\n    linear_names.extend(("initial_affine_width_tangent",i) for i in range(len(upper)))\n    cone_names.extend(tight_names)')
    replace("q=np.zeros(N);q[col]=1.", "q=np.zeros(N);q[col]=1.\n        if col==-1:q[:n]+=system.distributed_gradient")
    replace("return x,dict(exact_linearized_epigraph_lower=certified",
        "return x,dict(exact_linearized_objective_lower=certified,objective=('geometry' if col==-2 else 'peak_plus_weighted_RMS_linearization')")
    solve_scope=dict(common.__dict__,budget=budget,direction_rows=direction_rows,NREG=NREG,strict_contacts=strict_contacts)
    exec(raw_solve,solve_scope)
    controlled=solve_scope["solve"]
    checks=[]
    def solve(rows,keys,p,scale):
        if not np.array_equal(rows.m.W[np.argmin(abs(t-.5))],np.eye(13)[6]) or rows.m.W.min()<0 or abs(rows.m.W.sum(axis=1)-1).max()>1e-13:
            raise ArithmeticError("the retained 13-knot time basis changed")
        if not hasattr(rows,"distributed_gradient"):
            g,fd=distributed.rms_jet(rows.m,weight);rows.distributed_gradient=distributed.WEIGHT*g
            checks.extend(fd)
        return controlled(rows,keys,p,scale)
    def assessed(m,y,logs):
        p,active=common.assess(m,y,logs)
        p["distributed_rms"]=distributed.rms(logs,weight)
        return p,active
    run_source=getsource(common.main)
    def exchange(a,b):
        nonlocal run_source
        run_source=distributed.replace_once(run_source,a,b)
    exchange("X,h,z=load_input();t=np.arange(97)/96","X,h,z,t=actual_input()")
    exchange("m=physics.material.JetTensor(","m=AffineJet(")
    exchange("rows=local.LocalRows(m);fd=local.verify(rows,R)","rows=AffineRows(m);fd=local.verify(rows,R)")
    exchange("origin,active=assess(m,X,m.R)","origin,active=assess(m,X,m.R)\n    origin[\'true_middle_focal\']=strict_contacts.price(np.zeros((13,SLOTS,3)));origin[\'geometry_deficit\']=max(origin[\'geometry_deficit\'],float(Q(origin[\'true_middle_focal\'][\'lower_max\']))-1)")
    exchange('price["log"]<origin["log"]+.048','price["log"]<origin["log"]+.012')
    exchange("held=97","held=len(t)")
    exchange('name="full-sparse-material-tensor-actual-97-phase-result"', 'name=OUTPUT')
    exchange("for alpha in (1.,.5,.25,.125,.0625,.03125):","for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125):")
    exchange("co,hs=m.parts(alpha*d)","co,hs=m.parts(alpha*d)\n            price['directed_endpoints']=budget.price(co)\n            price['true_middle_focal']=strict_contacts.price(co)\n            price['geometry_deficit']=max(price['geometry_deficit'],float(Q(price['true_middle_focal']['lower_max']))-1)")
    exchange('score=(price["geometry_deficit"],price["log"])','score=(price["geometry_deficit"],price["log"]+WEIGHT*price["distributed_rms"])')
    exchange('score=(price["log"],price["geometry_deficit"])','score=(price["log"]+WEIGHT*price["distributed_rms"],price["geometry_deficit"])')
    exchange('if good and KR<=','if good and price["directed_endpoints"]["certified"] and KR<=')
    scope=dict(common.__dict__,actual_input=lambda:(world,h,z,t),AffineJet=AffineJet,AffineRows=AffineRows,SLOTS=SLOTS,solve=solve,
               budget=budget,assess=assessed,strict_contacts=strict_contacts,Q=Q,OUTPUT=OUTPUT,WEIGHT=distributed.WEIGHT)
    exec(run_source,scope)
    scope["main"]()
    data=json.loads(Path(OUTPUT+".json").read_text())
    if not data["complete"] or data["held"]!=121 or not checks:raise ValueError("the physical shape problem did not finish")
    data.update(parent=48226087669,retained_stations=len(z),initial_affine_free=True,
                older_121_phase_steps=report["accepted_count"],reference_directed_endpoints=initial,
                exact_finite_endpoint_acceptance=True,spatial_control_count=NREG,
                world_affine_rows_per_knot=3,world_matrix_orientation="row world vector multiplied from the right",
                joint_rms_derivative_checks=checks,registered_focal_pencil_FD=strict_contacts.local_fd_error,whole_time_embedding_or_common_metric_certified=False)
    Path(OUTPUT+".json").write_text(json.dumps(data,indent=2))
    print("RESULT "+json.dumps(dict(ordinary_shape_variables=data["world_vars"],metric_variables=data["common_metric_vars"],
            old=data["origin"],actual=data["best"],parent_endpoints=initial,adjoint_checks=checks),separators=(",",":")),flush=True)


if __name__=="__main__":
    main()
