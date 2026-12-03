"use strict";
const G=require("./joint_positive_annulus_guard.cjs"),{q,fl,dec,SCALE}=G;
const zero=q(0),one=q(1);
const absMx=(x,y)=>x.h>y.h?x:y,high=x=>Number(x.h)/Number(SCALE),low=x=>Number(x.l)/Number(SCALE);
const up=x=>fl(x).mul(dec("1.000000000001")).add(dec(".000000000000000000000000000000001"));
function kernels(){
 const polys=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5]].map(p=>p.map(fl));
 const bin=(n,k)=>{let v=1;for(let i=1;i<=k;i++)v=v*(n+1-i)/i;return v;};
 function peak(c){let sup=zero;const n=c.length-1;
  for(let l=0;l<32;l++){const h=q(1,32),a=q(l,32),cc=c.map((_,j)=>c.slice(j).reduce((s,v,k)=>s.add(v.mul(q(bin(k+j,j))).mul(a.pow(k)).mul(h.pow(j))),zero));
   for(let k=0;k<=n;k++){let t=zero;for(let j=0;j<=k;j++)t=t.add(cc[j].mul(q(bin(k,j),bin(n,j))));sup=absMx(sup,t.abs());}}
  return sup;}
 return polys.map(p=>{let x=p,z=[];for(let d=0;d<3;d++){z.push(peak(x));x=x.slice(1).map((c,k)=>c.mul(q(k+1)));}return z;});
}
function bridge(ports){
 const inner=ports.outer_R==="9/500",b=inner?q(9,500):q(1283,5000),maxW=inner?q(1,80):q(7,250),baseK=dec(inner?".493499":".632252"),baseEta=dec(inner?".000019433":".00309153"),baseSpec=dec(inner?".000000000000000000023":".000000000000189538"),baseNZ=dec(inner?".9998":".99539120"),baseSup=dec(inner?"1.230":"1.18239504"),baseRad=dec(inner?"1.232":"1.25650208"),baseDet=dec(inner?".0054":".25566806"),normalRate=dec(inner?".5":".64");
 const C=kernels(),n1=up(ports.frame_normal_theta),n2=up(ports.frame_normal_theta_theta),all=[],id=ports.canonical;
 if(id!=="988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278")throw Error("Different physical rim");
 for(const row of ports.records)for(const type of ["normal","tangent"]){const j=row.radial_derivative,n=type==="normal",A=up(row[type]),At=up(row[type+"_theta"]),Att=up(row[type+"_theta_theta"]);let best=null;
  for(let k=0;k<=23;k++){const width=maxW.div(q(2**k)),rad=inner?b.sub(width):b,[f,fr,frr]=C[j].map((p,d)=>p.mul(width.pow(j-d)));
   const dr=fr.mul(A),dt=f.mul(At.add(n?A.mul(n1):zero)),dz=dr.pow(2).add(dt.div(rad).pow(2)).sqrt();
   const normalD=n?dr.pow(2).add(f.mul(At).div(rad).pow(2)).sqrt():zero;
   const tanD=n?f.mul(A).mul(n1).div(rad):dz;
   const rr=frr.mul(A),rt=fr.mul(At.add(n?A.mul(n1):zero)),tt=f.mul(Att.add(n?At.mul(n1).mul(q(2)).add(A.mul(n2)):zero));
   const hess=absMx(rr,tt.div(rad.pow(2)).add(dr.div(rad))).add(rt.div(rad)).add(dt.div(rad.pow(2)));
   if(hess.h>=dec(".2").l)continue;
   const first=dec("2.000000000001").mul(tanD.add(normalRate.mul(width).mul(normalD)));
   const score=first.add(dz.pow(2).mul(q(6)));
   if(!best||score.h<best.score.h)best={type,j,k,width,first,score,dz,position:f.mul(A),hess};
  }if(!best)throw Error("No width retains second-derivative budget for "+type+" "+j);all.push(best);
 }
 const sum=k=>all.reduce((s,a)=>s.add(a[k]),zero),p=sum("position"),d=sum("dz"),h=sum("hess");
 const spectral=baseSpec.add(sum("first")).add(d.pow(2)),sig=one.sub(baseEta).sub(d),K=baseK.add(h).div(sig.pow(2));
 const normChange=q(2).mul(d).div(sig),nz=baseNZ.sub(normChange),rad=baseRad.add(p),support=baseSup.sub(rad.mul(normChange)).sub(p);
 const det=baseDet.sub(p.mul(one.add(baseEta))).sub(rad.mul(d));
 if(sig.l<=0n||det.l<=0n||nz.l<=0n)throw Error("Geometry domain");
 return {canonical:id,crossed_source:inner?"actual core to R261, polar marks outside the support":"actual R261 to R260 inner, R263 outside the disjoint support",widths:all.map(a=>({d:a.j,type:a.type,width:inner?[1,80*2**a.k]:[7,250*2**a.k],score:high(a.score),hessian:high(a.hess)})),kernel_bounds:C.map(a=>a.map(high)),position:high(p),differential:high(d),hessian:high(h),metric_spectral:high(spectral),horizontal_differential_lower:low(sig),curvature:high(K),normal_vertical:low(nz),support:low(support),radius:high(rad),star_determinant:low(det)};
}
module.exports={bridge,kernels};
if(require.main===module){const fs=require("node:fs"),[p,o]=process.argv.slice(2),result=bridge(JSON.parse(fs.readFileSync(p)));fs.writeFileSync(o,JSON.stringify(result)+"\n");console.log(JSON.stringify(result));}
