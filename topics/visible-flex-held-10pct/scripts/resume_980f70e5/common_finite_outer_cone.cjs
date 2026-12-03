"use strict";
const {originalFrenet,polynomial,rangeTicks,dnorm,q}=require("./common_finite_collar_frenet.cjs");
function bounds(raw){
 const {R,W,tan,nn,X,v,EI,mu,kap,bb,M,ci,vel}=originalFrenet(raw);
 const O=q(1),Z=q(0),min=(a,b)=>a.cmp(b)<0?a:b,max=(a,b)=>a.cmp(b)>0?a:b;
 const add=(x,y)=>[x[0].add(y[0]),x[1].add(y[1])],neg=x=>[x[1].neg(),x[0].neg()],sub=(x,y)=>add(x,neg(y));
 const mul=(x,y)=>{const v=[x[0].mul(y[0]),x[0].mul(y[1]),x[1].mul(y[0]),x[1].mul(y[1])];return [v.reduce(min),v.reduce(max)];},mag=x=>max(x[0].abs(),x[1].abs());
 function sq(x){if(x.n<0n)throw Error("Negative radicand");const den=1n<<160n,a=(x.n*den*den+x.d-1n)/x.d;let y=1n<<BigInt(Math.ceil(a.toString(2).length/2));for(;;){const z=(y+a/y)/2n;if(z>=y)break;y=z;}return q(y*y<a?y+1n:y,den);}
 const E=O.add(W.pow(2)),sqrtE=sq(E),A=v.map(u=>u.mul(EI)),b=M.mul(ci).mul(EI).scale(R.neg()),B=dnorm(b,0),Bd=dnorm(b,1).mul(dnorm(vel,0)),rm=q(31,50),amp=O.sub(R.div(rm).div(sq(O.add(B.pow(2))))),J=O.sub(sqrtE.mul(Bd).mul(amp)),cd=O.sub(B.pow(2).div(q(2))),sdelta=[B.neg(),B],cosD=[cd,O];
 if(B.cmp(O)>=0||J.cmp(Z)<=0)throw Error("Nonpositive global angular change");
 const cc=polynomial([1],[O],false),ss=polynomial([1],[O],true);
 const rotate=w=>[w[0].mul(cc).add(w[1].mul(ss)),w[1].mul(cc).sub(w[0].mul(ss)),w[2]].map(rangeTicks);
 const dot=(a,z)=>a.map((v,k)=>v.mul(z[k])).reduce((x,y)=>x.add(y));
 const d=v.map((u,k)=>u.add(b.mul(tan[k]).mul(EI).scale(E))),xr=rotate(X),tr=rotate(tan),ar=rotate(A),ray=rotate(d),T=[Z,rm.sub(R)];
 const Y=xr.map((u,k)=>add(u,mul(T,ray[k]))),tloc=tr.map((u,k)=>sub(mul(cosD,u),mul(sdelta,ar[k]))),angle=sub(mul(Y[0],tloc[1]),mul(Y[1],tloc[0]));
 const nz=rangeTicks(nn[2])[0],support=rangeTicks(dot(X,nn))[0],rad=sq(Y.map(x=>mag(x).pow(2)).reduce((a,z)=>a.add(z))),nr=dnorm(mu.mul(kap).mul(bb).mul(EI),0),K=nr.mul(O.add(B.pow(2))).div(R.mul(J).mul(cd));
 if(Y[0][0].cmp(Z)<=0||angle[0].cmp(Z)<=0||nz.cmp(Z)<=0||support.cmp(Z)<=0)throw Error("Global embedding failed on a physical ray");
 const bnd={max_radius_considered:rm,shear:B,shear_theta:Bd,angular_jacobian_lower:J,normal_z_lower:nz,rotating_radius_lower:Y[0][0],positive_polar_numerator_lower:angle[0],support_lower:support,origin_radius_upper:rad,principal_curvature_upper:K,absolute_normalized_angular_form:nr};
 return {rational:Object.fromEntries(Object.entries(bnd).map(([k,z])=>[k,z.toString()])),display:Object.fromEntries(Object.entries(bnd).map(([k,z])=>[k,z.num()]))};
}

/* The pointwise values below use Fourier centers. The accompanying rational bound is uniform. */
function boundaryFrame(raw){
 const f=originalFrenet(raw),R=f.R.num(),E=1+f.W.num()**2,H=Math.sqrt(E);
 const b=f.M.mul(f.ci).mul(f.EI).scale(f.R.neg());
 function val(z,x,d=0){
  const h=(z.re.length-1)/2;let sum=0,corr=0;
  for(let k=-h;k<=h;k++){const re=Number(z.re[h+k])/2**150,im=Number(z.im[h+k])/2**150;
   const add=d?k*(-re*Math.sin(k*x)-im*Math.cos(k*x)):re*Math.cos(k*x)-im*Math.sin(k*x);
   const y=add-corr,t=sum+y;corr=(t-sum)-y;sum=t;
  }return sum;
 }
 return function point(r,angle,rs=1,rss=0){
  if(!(r>=R&&r<=.62&&angle>=0&&angle<=2*Math.PI))throw Error("Outside the certified parameter rectangle");
  function chart(p){const B=val(b,p),theta=p+val(f.phase,p),delta=Math.atan(B)-Math.asin((R/r)*B/Math.hypot(1,B));
   return {B,theta,delta,phi:theta+H*delta};}
  let lo=0,hi=2*Math.PI;for(let k=0;k<57;k++){const t=(lo+hi)/2;if(chart(t).phi<angle)lo=t;else hi=t;}
  const p=(lo+hi)/2,{B,theta,delta}=chart(p),bt=val(b,p,1)*val(f.vel,p),d=r*r-R*R;
  const t=d/(R+Math.sqrt(R*R+(1+B*B)*d)),J=1+H*bt*(1-R/r/Math.sqrt(1+(1-(R/r)**2)*B*B))/(1+B*B);
  const C=1/val(f.ci,p),cs=Math.cos(delta),sn=Math.sin(delta),T=f.tan.map(z=>val(z,p)),A=f.v.map(z=>val(z,p)/H),N=f.nn.map(z=>val(z,p));
  const X=f.X.map((z,k)=>val(z,p)+t*H*(A[k]+B*T[k])),Vr=A.map((a,k)=>H*(cs*a+sn*T[k])),Vp=T.map((a,k)=>r*(cs*a-sn*A[k]));
  const cc=C*r*(cs+B*sn)/(R*J),mc=C*H*(sn-B*cs)/(R*J),ac=mc*mc/cc;
  const RR=N.map(n=>ac*n),RP=N.map((n,k)=>Vp[k]/r+mc*n),PP=N.map((n,k)=>-r/E*Vr[k]+cc*n);
  return {parameter:r,angle,raw_angle:p,rim_angle:theta,angular_jacobian:J,unit_normal:N,
    physical:[X,Vr,Vp,RR,RP,PP],shoulder:[X,Vr.map(x=>rs*x),Vp,RR.map((x,k)=>rs*rs*x+rss*Vr[k]),RP.map(x=>rs*x),PP]};
 };
}

/* The older fixed-profile enclosure for its meridian length is widened outwards in decimal. */
function fixedSection(raw){
 const {sd,q}=require("./common_finite_collar_frenet.cjs");
 const R=sd(raw.R_hex),W=sd(raw.W_hex),E=q(1).add(W.pow(2));
 const cut=sd("0x1.984e289359ef9p+0"),den=1n<<180n,n=(E.n*den*den+E.d-1n)/E.d;
 let root=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const step=(root+n/root)/2n;if(step>=root)break;root=step;}
 const upper=q(root*root<n?root+1n:root,den),lower=E.div(upper);
 const meridianLo=q(19162102857354484n,10000000000000000n),meridianHi=q(19162102857354492n,10000000000000000n);
 const rLo=R.add(meridianLo.sub(cut).div(upper)),rHi=R.add(meridianHi.sub(cut).div(lower));
 return {r:[rLo.toString(),rHi.toString()],minus_r_s:[q(1).div(upper).toString(),q(1).div(lower).toString()],r_ss:"0/1"};
}

if(require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const read=p=>JSON.parse(fs.readFileSync(p)),hash=s=>crypto.createHash("sha256").update(s).digest("hex");
 const [base,control,out,...rest]=process.argv.slice(2);
 if(!base||!control||!out||![0,1,3].includes(rest.length))throw Error("Use base.json cap-control.json out.json [r [r_s r_ss]]");
 const ctrl=read(control),signed=path.resolve(path.dirname(control),ctrl.shared_definition.file);
 const expected=new Map([["988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278","d50c4f20a83f4becd083486ebcafd9d4051b4281d613a12cbb58a1e865a7f463"],["0d6f634586fcc67777d2277371e5fffca0adbe9cb09ea60e72871e180087e8f4","c163ed17c084f4bf2b379a0ccfb19d009ca27e6d5393e2c66e4f30c55093fd1a"]]);
 if(!expected.has(ctrl.complete_cartesian_words_sha256)||hash(fs.readFileSync(base))!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||hash(fs.readFileSync(signed))!==expected.get(ctrl.complete_cartesian_words_sha256))throw Error("Wrong input definition");
 const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),raw=install(read(base),ctrl,read(signed)),id=hash(JSON.stringify(canonical(raw))+"\n");
 if(id!==ctrl.complete_cartesian_words_sha256)throw Error("Wrong shared curve");
 const r=rest.length?Number(rest[0]):.6156127417091892,rs=rest.length===3?Number(rest[1]):-.9979613885149055,rss=rest.length===3?Number(rest[2]):0;
 const point=boundaryFrame(raw),data={canonical_curve:id,full:bounds(raw),exact_fixed_section:fixedSection(raw),sample_qualification:"Floating centers of the analytic formulas. Default r and r_s reproduce the original shoulder profile quadrature.",sample:[0,Math.PI/4,Math.PI/2].map(a=>point(r,a,rs,rss))};
 fs.writeFileSync(out,JSON.stringify(data)+"\n");
}
module.exports={bounds,boundaryFrame,fixedSection};
