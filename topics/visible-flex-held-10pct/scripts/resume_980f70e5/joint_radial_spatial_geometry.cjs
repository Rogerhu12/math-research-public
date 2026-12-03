"use strict";
const g=require("./joint_positive_annulus_guard.cjs"),{hex}=require("./raw100_inward_height.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const {q,Q,fl,dec,SCALE}=g;
function geometry(w,raw,geo,refined=false){
 const fine=refined?"cca2eedd0b9fb53a7df4981121497ea516e5945e3df9f3aed52bc45cb2447566":"c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4";if(hash(words(w.jets.flat(2)))!==fine)throw Error("Different marked spatial field");
 const ground=require("./joint_988d_positive_annulus.cjs").ids;if(w.canonical!==ground.canonical||w.geometry!==ground.geo)throw Error("Different original metric or actual rim");
 const R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(x=>fl(hex(x))),m=w.jets[0][0].length-1,a=q(9,500),b=q(1283,5000),one=q(1),zero=q(0);
 const C=(n,k)=>{let v=1;for(let j=1;j<=k;j++)v=v*(n+1-j)/j;return v;};
 const mx=(u,v)=>u.h>=v.h?u:v;
 function bern(c){let peak=zero;for(let i=0;i<c.length;i++){let u=zero;for(let j=0;j<=i;j++)u=u.add(c[j].mul(q(C(i,j),C(c.length-1,j))));peak=mx(peak,u.abs());}return peak;}
 const deriv=p=>p.slice(1).map((c,i)=>c.mul(q(i+1)));
 function vector(a,b,s=1){return Array.from({length:Math.max(a.length,b.length)},(_,j)=>(a[j]||zero).add((b[j]||zero).mul(q(s))));}
 function rp(p,a,h){return vector(p.map(x=>x.mul(a)),[zero,...p.map(x=>x.mul(h))]);}
 let hMax=zero,grad=zero,where=0;const components=[zero,zero,zero];
 for(let i=0;i<w.radial.length-1;i++){
  const l=q(...w.radial[i]),hi=q(...w.radial[i+1]),h=hi.sub(l),rr=Q.box(l.l,hi.h),mf=(w.radial[i][0]/w.radial[i][1]+w.radial[i+1][0]/w.radial[i+1][1])/2;
  const [rad,E,p]=g.metricRange(rr,R,W,co,mf),conn=p.div(rad.mul(E)),invE=one.div(E),h2=h.pow(2),sums=[zero,zero,zero],grows=[zero,zero];
  for(let k=0;k<=m;k++){const L=w.jets[i].map(f=>fl(f[k])),H=w.jets[i+1].map(f=>fl(f[k])),z=L[0],v=L[1].mul(h),c=L[2].mul(h2).div(q(2)),d=H[0].sub(z).sub(v).sub(c),dv=H[1].mul(h).sub(v).sub(c.mul(q(2))),d2=H[2].mul(h2).sub(c.mul(q(2)));
   const pp=[z,v,c,d.mul(q(10)).sub(dv.mul(q(4))).add(d2.div(q(2))),d.mul(q(-15)).add(dv.mul(q(7))).sub(d2),d.mul(q(6)).sub(dv.mul(q(3))).add(d2.div(q(2)))];
   const pr=deriv(pp).map(z=>z.div(h)),prr=deriv(pr).map(z=>z.div(h)),rpr=rp(pr,l,h),freq=q(2*k);
   grows[0]=grows[0].add(bern(pr));grows[1]=grows[1].add(bern(pp).mul(freq).div(l));
   sums[0]=sums[0].add(bern(vector(prr,pr.map(z=>z.mul(conn)),-1)).mul(invE));
   sums[1]=sums[1].add(bern(vector(rpr,pp,-1)).mul(freq).div(l.pow(2).mul(E.sqrt())));
   sums[2]=sums[2].add(bern(vector(rpr.map(z=>z.mul(invE)),pp.map(z=>z.mul(freq.pow(2))),-1)).div(l.pow(2)));
  }
  const near=mx(sums[0],sums[2]).add(sums[1]);if(near.h>hMax.h){hMax=near;where=i;}
  for(let d=0;d<3;d++)components[d]=mx(components[d],sums[d]);grad=mx(grad,grows[0].pow(2).div(E).add(grows[1].pow(2)).sqrt());
 }
 if(grad.h>=dec('.083').l)throw Error("Angular gradient budget");
 const F=dec(refined?'.0000000002504112':'.000000001199469'),vmax=dec(refined?'.000000000001688168':'.00000000000511947'),x=dec(refined?'.0000000000004176342':'.000000000000850542'),metricError=dec(refined?'.000000000001252903':'.00000000000255163'),se=dec('1.003'),gradB=dec('.083'),D=one.sub(gradB.pow(2));
 const vt=dec('1.011').mul(q(400)).mul(F).mul(b.pow(2).sub(a.pow(2))).div(q(2));
 const mix=vmax.mul(se).add(x).div(a),ang=vmax.add(se.mul(vt)).add(q(20).mul(vmax)).div(a);
 const K=hMax.div(D.sqrt()).add(mix).add(ang).div(one.sub(metricError));
 const eta=grad.div(one.sub(metricError).sqrt()),nz=one.sub(eta.pow(2)).sqrt(),z0=fl(w.base).add(fl(w.jets[0][0][0])),tail=w.jets[0][0].slice(1).reduce((u,c)=>u.add(fl(c).abs()),zero);
 const vertical=tail.add(se.mul(grad).mul(b.sub(a))),zlo=z0.sub(vertical),zhi=z0.add(vertical),rho=b.mul(dec('1.02703'));
 const support=zlo.mul(nz).sub(rho.mul(eta)),radius=rho.pow(2).add(zhi.pow(2)).sqrt();
 const show=x=>[Number(x.l)/Number(SCALE),Number(x.h)/Number(SCALE)];
 return {jet:fine,canonical:w.canonical,hessian_rows:components.map(q=>show(q)[1]),hessian_spectral_upper:show(hMax)[1],maximum_cell:where,gradient:show(grad)[1],phase_derivative_uncertainty:show(vt)[1],mixed_vector_error:show(mix)[1],angular_vector_error:show(ang)[1],curvature:show(K)[1],normal_vertical:show(nz)[0],support:show(support)[0],radius:show(radius)[1],vertical_range:[show(zlo)[0],show(zhi)[1]]};
}
module.exports={geometry};
if(require.main===module){
 const fs=require("node:fs"),[wi,ri,gi,oi]=process.argv.slice(2),ids=require("./joint_988d_positive_annulus.cjs").ids,read=(p,id)=>{const b=fs.readFileSync(p);if(id&&hash(b)!==id)throw Error("Physical inputs");return JSON.parse(b);};
 const ret=geometry(read(wi),read(ri,ids.raw),read(gi,ids.geo));fs.writeFileSync(oi,JSON.stringify(ret)+"\n");console.log(JSON.stringify(ret));
}
