"use strict";
// Fixed-grid interval bounds use the same 26-decimal outward integer
// operations as the original four-label material witness.
const PARENT_SHA="54e992edb1a4e8e3415cdc33cf9c87ea5ac7e713b1995c720c45f7dfdfba79c5";

function kernel(source){
  const index=source.indexOf("function run(n=4096)");
  if(index<0)throw Error("Unexpected directed arithmetic source");
  return Function(source.slice(0,index)+"\nreturn {S,q,add,sub,times,over,sqrt,unit,sine,atanInv};")();
}

function run(n,K){
  if(!Number.isInteger(n)||n<512||n>65536)throw Error("Expected 512 through 65536 radial-angle panels");
  const {S,q,add,sub,times,over,sqrt,unit,sine,atanInv}=K;
  const zero=q(0),one=q(1),R=q(51,50);
  const div=(a,b)=>times(a,over(one,b));
  const abs=a=>a[0]>=0n?a:(a[1]<=0n?[-a[1],-a[0]]:[0n,(-a[0]>a[1]?-a[0]:a[1])]);
  const sq=a=>times(abs(a),abs(a));
  const hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
  const pi=sub(times(q(16),atanInv(5)),times(q(4),atanInv(239)));
  const sn=Array.from({length:n+1},(_,i)=>unit(sine(times(pi,q(i,2*n)))));
  const rows=[];
  let speeds=null,cosines=null;
  for(let i=0;i<n;i++){
    const s=[sn[i][0],sn[i+1][1]],c=[sn[n-i-1][0],sn[n-i][1]];
    // v=(3/10)sin(2xi)+(3/400)sin(6xi), using triple-angle identities.
    const v=times(s,sub(q(129,400),times(q(3,100),sq(s))));
    const d=times(c,add(q(93,200),times(q(9,50),sq(c))));
    const dd=times(s,add(q(-201,100),times(q(27,25),sq(s))));
    const ddd=times(c,sub(q(123,50),times(q(162,25),sq(c))));
    const h=[unit(sine([v[0],v[0]]))[0],unit(sine([v[1],v[1]]))[1]];
    const C=sqrt(sub(one,sq(h))),w=sqrt(add(sq(C),sq(d)));
    rows.push({v,d,dd,ddd,h,C,w,height:times(w,h)});
    speeds=speeds?hull(speeds,w):w;
    cosines=cosines?hull(cosines,C):C;
  }
  const total=rows.reduce((x,z)=>add(x,z.w),zero),half=over(total,q(2));
  const k=over(total,q(n)),lam=sqrt(sub(sq(k),one));
  let left=0,right=n,cum=zero;
  for(let i=0;i<n;i++){
    cum=add(cum,rows[i].w);
    if(cum[1]<half[0])left=i+1;
    if(cum[0]>=half[1]){right=i+1;break;}
  }
  const lower=rows.slice(right).reduce((x,z)=>add(x,z.height),zero)[0];
  const upper=rows.slice(left).reduce((x,z)=>add(x,z.height),zero)[1];
  const mat=times(times(q(51,100),pi),over([lower,upper],total));
  // The horizontal positions at opposite generating angles are antipodal.
  // Project the half-circuit derivative integral onto its starting radius.
  const rho=div(times(R,times([speeds[0],speeds[0]],[cosines[0],cosines[0]])),k);
  const zcap=times(times(R,over(pi,q(4))),[0n,q(123,400)[1]]);
  if(over(sq(rho),q(2))[0]<=sq(zcap)[1])throw Error("Horizontal singular values not separated");
  let cusp=S*100n,kflat=0n,kseam=0n,tilt=0n,maxSlide=0n,maxDisplacement=0n;
  for(const {d,dd,ddd,h,C,w} of rows){
    const U=add(times(add(sq(C),times(q(2),sq(d))),h),times(C,dd));
    const Up=add(add(times(times(C,d),add(sub(sq(C),times(q(2),sq(h))),times(q(2),sq(d)))),
                        times(q(3),times(times(h,d),dd))),times(C,ddd));
    const logw=div(times(d,sub(dd,times(C,h))),sq(w));
    const beta=div(times(times(q(-1),k),U),times(lam,times(sq(w),w)));
    const bp=div(times(times(q(-1),sq(div(k,w))),sub(Up,times(q(3),times(U,logw)))),times(sq(w),lam));
    const twist=add(one,sq(beta));
    const dr=sub(one,sq(R)),radicand=add(sq(R),times(twist,dr));
    if(radicand[0]<=0n)throw Error("Flat polar inverse radicand");
    const l=div(dr,add(R,sqrt(radicand)));
    // r in [1,R] implies l in [l(1),0]. Symmetry can flip beta_u.
    const den=add(R,times([l[0],0n],add(twist,abs(bp))));
    if(den[0]<=0n)throw Error("Singular ruling coordinate");
    if(den[0]<cusp)cusp=den[0];
    const slide=over(times(abs(l),abs(beta)),add(R,l));
    const displacement=times(abs(l),sqrt(twist));
    if(slide[1]>maxSlide)maxSlide=slide[1];
    if(displacement[1]>maxDisplacement)maxDisplacement=displacement[1];
    const seam=div(times(lam,twist),R),whole=div(times(lam,twist),den);
    if(seam[1]>kseam)kseam=seam[1];
    if(whole[1]>kflat)kflat=whole[1];
    if(abs(beta)[1]>tilt)tilt=abs(beta)[1];
  }
  const fmt=a=>a.map(String);
  if(mat[0]<q(207,1000)[1]||kflat>q(236,100)[0]||cusp<q(84,100)[1])
    throw Error("Insufficient full-panel bound");
  const slide=[0n,maxSlide],disp=[0n,maxDisplacement];
  if(maxSlide>=q(3,10)[0])throw Error("Material-angle root bracket");
  const C0=[cosines[0],cosines[0]],W1=[speeds[1],speeds[1]];
  const nz=div(times(C0,sub(C0,times(lam,q(129,200)))),times(k,W1));
  const det=sub(sub(times(times(sub(one,over(sq(slide),q(2))),C0),rho),
                    times(slide,times(R,over(pi,q(2))))),disp);
  if(nz[0]<=q(1,2)[1]||det[0]<=q(6,10)[1])throw Error("Horizontal projection regularity");
  return {scale:S.toString(),panels:n,tilt:"3/10 sin(2xi) + 3/400 sin(6xi)",
    inverse_panels:[left,right],mean_k:fmt(k),lambda:fmt(lam),material_witness:fmt(mat),
    horizontal_radius_lower:String(rho[0]),centered_height_upper:String(zcap[1]),
    ruling_denominator_lower:String(cusp),normal_z_lower:String(nz[0]),
    max_position_change_from_inlet:String(maxDisplacement),angle_change_upper:String(maxSlide),
    polar_tangent_determinant_lower:String(det[0]),principal_curvature_seam_upper:String(kseam),
    principal_curvature_full_flat_collar_upper:String(kflat),beta_abs_upper:String(tilt)};
}

if(typeof module!=="undefined")module.exports={run,kernel,PARENT_SHA};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const p=path.join(__dirname,"3f95_strong_waist_twofold_material_orbit.cjs");
  const bytes=fs.readFileSync(p);
  if(crypto.createHash("sha256").update(bytes).digest("hex")!==PARENT_SHA)throw Error("Changed directed parent");
  console.log(JSON.stringify(run(Number(process.argv[2]||4096),kernel(bytes.toString("utf8")))));
}
