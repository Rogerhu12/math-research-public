// Exact binary inputs, rational inequalities and directed dyadic square-root endpoints.
function gcd(a,b) { a=a<0n?-a:a; b=b<0n?-b:b; while(b) [a,b]=[b,a%b]; return a; }
function rat(a,b=1n) { if (!b) throw Error('zero denominator'); if(b<0n){a=-a;b=-b;}const d=gcd(a,b);return [a/d,b/d]; }
function fraction(s) {const p=s.split('/');return rat(BigInt(p[0]),BigInt(p[1]||'1'));}
function d(a,b=1) {return rat(BigInt(a),BigInt(b));}
const plus=(a,b)=>rat(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const minus=(a,b)=>rat(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const mul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]), div=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
const sq=a=>mul(a,a), abs=a=>rat(a[0]<0n?-a[0]:a[0],a[1]);
const le=(a,b)=>a[0]*b[1]<=b[0]*a[1], min=(a,b)=>le(a,b)?a:b, max=(a,b)=>le(a,b)?b:a;
function binary(x) {
    if (!Number.isFinite(x)) throw Error('nonfinite field');
    const v=new DataView(new ArrayBuffer(8)); v.setFloat64(0,x);
    const h=v.getUint32(0), f=(BigInt(h&0xfffff)<<32n)+BigInt(v.getUint32(4));
    const exp=(h>>>20)&2047;
    const m=(exp?1n<<52n:0n)+f, e=(exp||1)-1075, sign=h>>>31?-1n:1n;
    return e>=0?rat(sign*(m<<BigInt(e))):rat(sign*m,1n<<BigInt(-e));
}
function isqrt(n) {
    if(n<0n)throw Error('negative radicand');
    if(n<2n)return n;
    let x=1n<<BigInt((n.toString(2).length+1)>>1);
    for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}
}
function root(a,upper) {
    const D=1n<<52n, n=a[0]*D*D, y=isqrt(n/a[1]);
    return rat(upper && y*y*a[1]<n?y+1n:y,D);
}
function show(a) {
    const scaled=a[0]*(10n**18n)/a[1]; const display=Number(scaled)/1e18;
    return {exact:a[1]===1n?String(a[0]):String(a[0])+'/'+String(a[1]),display};
}
function requireV(ok,message){if(!ok)throw Error(message);}
function collarNormal(collars,z0,z1,e,B,tailOsc,K,scale,eta) {
    if(!collars?.length)return null;
    let best=null;
    for(const row of collars) {
        const width=fraction(row.exact_s_width), lo=fraction(row.old_collar_z_min.exact), hi=fraction(row.old_collar_z_max.exact);
        const osc=max(tailOsc,max(plus(minus(hi,lo),mul(d(2),e)),plus(B,plus(max(minus(z1,lo),minus(hi,z0)),mul(d(2),e)))));
        // Material-distance lower bound of the actual annulus. Any path crossing
        // both rims has |int dσ| at least this width in the common coordinates.
        const avail=mul(mul(scale,minus(d(1),eta)),width);
        for(let ck=100;ck<=990;ck++) {
            const c=d(ck,1000);
            if(best && le(c,best.c))continue;
            const sinTheta=root(minus(d(1),sq(c)),false);
            let win=null;
            for(let j=300;j<=1500;j+=15) {
                const x=min(mul(K,avail),d(j,1000)), x2=sq(x);
                const sLow=mul(x,plus(d(1),mul(x2,plus(d(-1,6),mul(x2,plus(d(1,120),mul(x2,d(-1,5040))))))));
                const cLow=plus(d(1),mul(x2,plus(d(-1,2),mul(x2,plus(d(1,24),mul(x2,d(-1,720)))))));
                if(!le(c,cLow))continue;
                const dz=div(mul(d(2),minus(mul(sinTheta,sLow),mul(c,minus(d(1),cLow)))),K);
                if(!le(dz,osc)) {win={c,width,osc,safe_time:div(x,K),strict_oscillation_lower:dz,row:row.first_original_span};break;}
                if(le(mul(K,avail),d(j,1000)))break;
            }
            if(!win)break;
            best=win;
        }
    }
    if(!best)return null;
    return best;
}
function analyze(identity,native,metric,trace) {
    const hash='e8d758d74170402e3a3f9a0031a30fd47cc7bed3fc6e67c0fa848c306bf6f315';
    requireV(identity.complete_geometry && native.tensor_sha256===hash && metric.accepted && metric.tensor_data_sha256===hash,'tensor');
    requireV(trace.checkpoint_sha256===metric.source_checkpoint_sha256 && trace.modes.length===24 &&
        trace.modes.every((v,j)=>v===2*j+2),'full physical trace');
    const Z=d(0),I=d(1),half=d(1,2),rc=binary(metric.physical_target_cut.rCut);
    let hs=Z,hp=Z;
    for(let i=0;i<trace.modes.length;i++) {
        hp=plus(hp,mul(d(trace.modes[i]),abs(binary(trace.H[i]))));hs=plus(hs,abs(binary(trace.Hs[i])));
    }
    const cut=native.cut, R=binary(identity.interval.bounds.radius_upper),
        W=binary(identity.interval.bounds.witness_lower), P=max(binary(identity.interval.bounds.planar_radial_projection_lower),fraction(cut.radial_projection_min.exact)),
        z0=fraction(cut.z_min.exact), z1=fraction(cut.z_max.exact), dzMean=abs(fraction(cut.shared_mean_z_s_ss[1].exact));
    hp=plus(hp,mul(d(48),fraction(cut.signed_trace_comparison.H.absolute_l1_difference.exact)));
    hs=plus(hs,fraction(cut.signed_trace_comparison.Hs.absolute_l1_difference.exact));
    const scale=binary(metric.physical_reference.true_coordinate_derivative_range[0]);
    const eta=fraction(metric.exact_full_metric_upper.join('/'));
    const gradSquared=div(plus(sq(div(plus(dzMean,hs),scale)),sq(div(hp,rc))),minus(I,eta));
    requireV(le(gradSquared,I),'cut gradient');
    const nAbs=root(minus(I,gradSquared),false);
    const qH=fraction(native.exact_background_height.upper_exact), norm=fraction(native.exact_positive_background_normalization.lower_exact);
    requireV(norm[0]>0n,'q20 exact radial normalization');
    const factor=mul(plus(I,d(1,1000000)),plus(I,sq(d(12,1000))));
    const len2=mul(factor,min(mul(sq(rc),plus(I,sq(d(41,100)))),sq(plus(rc,mul(d(205,1000),qH)))));
    const L=root(len2,true);
    // If the upper normal at the R11 cut pointed down then X.n <= |X_xy|-
    // z0*nAbs. Use |X_xy|^2 <= R^2-z0^2 and the certified support lower bound.
    const rpCut=root(minus(sq(R),sq(z0)),true);
    const negativeSupport=minus(rpCut,mul(z0,nAbs));
    requireV(le(negativeSupport,Z),'positive original cut n_z');
    const rows=[];
    for (const [id,e,D] of [['R115',d(1,400),d(3023,1000)],['wide',d(21,2000),d(3039,1000)]]) {
        const qR=minus(P,e), varZ=root(minus(len2,sq(qR)),true), osc=plus(varZ,plus(mul(half,minus(z1,z0)),e));
        const zlo=minus(minus(z0,e),varZ), zhi=plus(plus(z1,e),varZ);
        const radius2=plus(len2,sq(zhi)), Pmax=plus(R,e), reach=mul(d(3,100),D), K=div(I,reach);
        requireV(le(radius2,sq(Pmax)) && le(mul(d(2),Pmax),D) && le(d(1,10),div(minus(W,mul(d(2),e)),D)),'closed size and witness');
        const b=id==='R115'?d(95,100):d(99,100), c=minus(b,mul(half,mul(K,osc)));
        requireV(le(Z,c) && le(c,I),'slab too wide for normal transport');
        const sigma=minus(mul(zlo,c),mul(L,root(minus(I,sq(c)),true)));
        requireV(le(minus(W,mul(d(2),e)),zlo) && le(div(D,d(5)),mul(d(2),zlo)),'closed witness and fixed poles');
        const coll=collarNormal(native.upper_prefix_collars,z0,z1,e,varZ,osc,K,scale,d(1,1000000));
        let collarResult=null;
        if(coll) {
            const s=minus(mul(zlo,coll.c),mul(L,root(minus(I,sq(coll.c)),true)));
            collarResult={cut_normal_input_required:false,old_prefix_outer_span:coll.row,
                collar_width:show(coll.width),height_oscillation_upper:show(coll.osc),
                geodesic_length_each_way:show(coll.safe_time),contradicting_oscillation_lower:show(coll.strict_oscillation_lower),
                inferred_normal_z_lower:show(coll.c),inferred_support_lower:show(s),sufficient_for_reach_support_threshold:le(reach,s)};
        }
        let splitResult=null;
        if(id==='wide' && coll) {
            // Propagate the sharp height budget of a shorter meridian part on
            // the outer annulus. Its complement still reaches the same axial pole.
            const split=d(1,5), mEta=d(1,1000000), lim=root(factor,true);
            const innerRadius=mul(lim,plus(split,mul(d(205,1000),qH)));
            const innerSupport=minus(mul(zlo,coll.c),mul(innerRadius,root(minus(I,sq(coll.c)),true)));
            const row=native.upper_prefix_collars.find(v=>v.first_original_span===1566);
            requireV(row,'actual original collar at span 1566');
            const width=fraction(row.exact_s_width), travel=mul(width,mul(scale,minus(I,mEta)));
            const rmin=minus(split,div(travel,minus(I,mEta)));
            requireV(le(Z,rmin) && le(rmin,rc),'tail radial range of both geodesics');
            const U=min(L,mul(lim,plus(minus(rc,rmin),mul(d(205,1000),qH))));
            const excess=minus(L,qR);
            const cutExc=root(minus(sq(U),sq(max(Z,minus(U,excess)))),true);
            const lo=fraction(row.old_collar_z_min.exact),hi=fraction(row.old_collar_z_max.exact);
            const localOsc=max(osc,max(plus(minus(hi,lo),mul(d(2),e)),plus(cutExc,plus(max(minus(z1,lo),minus(hi,z0)),mul(d(2),e)))));
            const outerC=d(35,100),x=mul(K,travel),x2=sq(x);
            const sinLow=mul(x,plus(I,mul(x2,plus(d(-1,6),mul(x2,plus(d(1,120),mul(x2,d(-1,5040))))))));
            const cosLow=plus(I,mul(x2,plus(d(-1,2),mul(x2,plus(d(1,24),mul(x2,d(-1,720)))))));
            requireV(le(x,d(3,2))&&le(outerC,cosLow),'directed Taylor angle range');
            const forcing=div(mul(d(2),minus(mul(root(minus(I,sq(outerC)),false),sinLow),mul(outerC,minus(I,cosLow)))),K);
            requireV(!le(forcing,localOsc),'outer annulus slab contradiction');
            const outerSupport=minus(mul(zlo,outerC),mul(L,root(minus(I,sq(outerC)),true)));
            const all=min(innerSupport,outerSupport);
            requireV(!le(all,reach),'full two-annulus support');
            splitResult={additional_cut_normal_input_required:false,material_radius_split:show(split),
                inner_normal_z_lower:show(coll.c),inner_horizontal_radius_upper:show(innerRadius),inner_support_lower:show(innerSupport),
                outer_collar_span:row.first_original_span,each_geodesic_length:show(travel),tail_r_guard:show(rmin),
                cut_to_interior_length_upper:show(U),total_meridian_length_excess_upper:show(excess),
                cut_to_visited_tail_height_difference_upper:show(cutExc),extended_visited_height_oscillation_upper:show(localOsc),
                contradicting_oscillation_lower:show(forcing),outer_annulus_normal_z_lower:show(outerC),
                outer_support_lower:show(outerSupport),whole_tail_support_lower:show(all)};
        }
        rows.push({id,radially_split_collar_alternative:splitResult,short_prefix_collar_alternative:collarResult,e:show(e),diameter_upper:show(D),meridian_length_upper:show(L),cut_radius_lower:show(qR),
            tail_height_excursion_upper:show(varZ),one_disk_height_oscillation_upper:show(osc),
            absolute_tail_height_lower:show(zlo),absolute_tail_height_upper:show(zhi),tail_origin_radius_upper:show(root(radius2,true)),
            prefix_radius_upper:show(Pmax),held_ratio_lower:show(div(minus(W,mul(d(2),e)),D)),
            cut_normal_method_sufficient_for_reach_support_threshold:le(reach,sigma),required_actual_cut_normal_z:show(b),inferred_whole_tail_normal_z_lower:show(c),
            inferred_whole_tail_support_lower:show(sigma),required_global_reach:show(reach),allowed_global_curvature:show(K)});
    }
    return {scope:'Exact cut and q20 background. Closed rows require the stated actual full field, metric and principal curvature; boundary normal is an input only for the separate direct cut-normal alternative.',
      tensor_sha256:hash,weighted_angular_height_l1_upper:show(hp),radial_oscillatory_height_l1_upper:show(hs),
      cut_gradient_squared_upper:show(gradSquared),original_cut_normal_z_lower:show(nAbs),positive_orientation_test_upper:show(negativeSupport),
      physical_background_height_upper:show(qH),conditional_rows:rows};
}

export {analyze};
import fs from 'node:fs';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
    const [ident,dist,met,trace,out]=process.argv.slice(2);
    if(!out)throw Error('identity.json distance.json metric.json q20-H.json output.json');
    const bytes=[ident,dist,met,trace].map(f=>fs.readFileSync(f));
    const sha=s=>createHash('sha256').update(s).digest('hex');
    requireV(sha(bytes[3])==='ea0b6c1f98184b6f3d6b24bc0471b3fa92e7ff356659fc37e01347888d8f05fc','trace bytes');
    const result=analyze(...bytes.map(x=>JSON.parse(x)));
    result.input_sha256=bytes.map(sha);fs.writeFileSync(out,JSON.stringify(result,null,2)+'\n');
    console.log(JSON.stringify(result));
}
