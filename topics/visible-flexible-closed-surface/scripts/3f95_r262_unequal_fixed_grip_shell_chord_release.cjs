"use strict";
// Eliminate the original .005 material grip-to-shell chord for every phase on the original 48-metric inner strip.
function exactProof(q) {
  const O=q(1),T=q(203,5000),R=q(673,1000),W=q(97,10000),Y=q(1,200),A=q(1,200),J=q(1,2500);
  const T2=T.times(T),T3=T2.times(T),T4=T2.times(T2);
  const Bmin=q(347,1000),co=O.minus(T2.over(q(2))),s2=O.plus(R.times(R)).over(q(4)),n0=T2.times(s2).over(q(2)).over(co);
  const b=n0.over(Bmin),f=O.plus(b),mis=T4.times(s2).times(O.plus(n0)).over(q(24)).over(co);
  const w=q(7,6),v=O.plus(A.times(w)).plus(J),cos=O.minus(T2.times(v.times(v)).over(q(2)));
  const errZ=T2.times(q(1,2).plus(q(3).times(v.times(v).times(v)))).over(q(6));
  // All expressions for the vertical equation have been divided by T*integral(f p).
  const dXi=w.times(O.minus(cos)).over(cos),variance=R.times(R).minus(q(1,12));
  const nonlin=T2.times(v.times(v).times(v)).over(q(6)).times(q(3)).times(w.plus(dXi));
  const down=O.minus(A).times(variance).minus(q(3).times(v).times(dXi)).minus(nonlin);
  const hSlope=T2.times(down).over(q(4)),hErr=mis.plus(f.times(T2).times(q(3)).times(v).times(J).over(q(4)));
  const Kh=v.times(T).over(q(119,250).times(q(197,200)).times(W));
  // At j=32, c0=-1/2 and sin t=sqrt(3)/2>0.866.
  const M1=q(131,250),j32=q(866,1000).times(O.minus(R)).plus(R.over(q(2))).minus(q(1,4));
  const nativeError=W.times(q(4)).times(b.times(T).plus(f.times(T3).over(q(6))));
  const Z32=W.times(T).times(M1).times(j32).minus(nativeError);
  const dy=Y.times(b.plus(f.times(T2).over(q(2))));
  if(!(errZ.less(q(3).times(J))&&q(0).less(down)&&hErr.less(A.times(hSlope))&&Kh.less(q(9))&&q(7,100000).less(Z32)&&dy.times(dy).less(Z32.times(Z32).over(q(48)))))throw Error("uniform scalar, curvature or chord proof");
  return Object.fromEntries(Object.entries({shift_radius:J,stretch_radius:A,vertical_mismatch:errZ,dXi,hSlope,hErr,curvature:Kh,native_j32_height_lower:Z32,own_y_drift:dy,guaranteed_squared_path_advantage:Z32.times(Z32).over(q(48)).minus(dy.times(dy))}).map(([k,x])=>[k,x.number()]));
}
function make(original,panels=32) {
  const {q,T,W,R,pulse,quadrature,cosines,nativeB}=Function("module","require",original+"\nreturn {q,T,W,R,pulse,quadrature,cosines,nativeB};")({},undefined);
  const v=quadrature(panels),b=Array.from({length:48},(_,j)=>nativeB(v,cosines(j*Math.PI/48,0)));
  const f=z=>Math.sqrt(b.reduce((a,x)=>a+(1+x*z)**2,0)/48),m=v.reduce((a,[p,z,w])=>a+w*f(z)*p,0);
  // The short interval from 1/2 to 50/97 lies wholly in p=1, f=1.
  const k=.5-3/(194*m),a=Math.sqrt((R*R-k*k/3)/6),A=[a-k/3,a-k/3,-2*a-k/3],bn=Math.sqrt((1+R*R)/2),B=[bn,-bn,0];
  function solve(t) {
    const e=Math.cos(t),s=Math.sin(t),mean=-k*e/3;
    const w=A.map((z,j)=>z*e+B[j]*s-mean),angle=(1-e)/100,ca=Math.cos(angle),sa=Math.sin(angle)/Math.sqrt(3);
    const d=w.map((z,j)=>mean+ca*z+sa*(w[(j+2)%3]-w[(j+1)%3]));
    const rows=v.map(([p,z,w])=>[p,w*f(z),w]);
    const zcut=3/194,reach=rows.reduce((a,[p,w])=>a+w*Math.sin(T*e*p),0)/2-zcut*Math.sin(T*e);
    function inner(sigma){
      const c=d.map(x=>mean+sigma*(x-mean));let xi=0;
      for(let iter=0;iter<5;iter++){
        let h=reach,der=0;for(const [p,w] of rows)for(const z of c){h+=w*Math.sin(T*(z+xi)*p);der+=w*T*p*Math.cos(T*(z+xi)*p);}
        xi-=h/der;
      }
      let h=0,z=reach;const coeff=[e,...c.map(a=>a+xi)];
      for(const [p,w,weight] of rows){for(const val of coeff)h+=(w-weight)/4-w*Math.sin(T*val*p/2)**2/2;for(const val of coeff.slice(1))z+=w*Math.sin(T*val*p);}
      return {h,z,xi,sigma,coeff};
    }
    let l=.995,r=1.005;if(inner(l).h<0||inner(r).h>0)throw Error("observed bracket");
    for(let j=0;j<44;j++){const v=(l+r)/2;if(inner(v).h>0)l=v;else r=v;}
    return inner((l+r)/2);
  }
  function jets(t,x,y){
    if(Math.abs(x)>.111||Math.abs(y)>4*W)throw Error("central strip only");
    const coeff=solve(t).coeff,absY=Math.abs(y)/W,index=Math.min(Math.floor(absY),3),v=absY-index;
    const cuts=[0,.476*.015,.476*(1-.015),.476,.524,1-.476*(1-.015),1-.476*.015,1];
    function integrate(j,upto){
      let dy=0,dz=0;
      for(let i=1;i<cuts.length;i++){
        const lo=cuts[i-1],hi=Math.min(upto,cuts[i]);if(hi<=lo)continue;
        const h=(hi-lo)/panels;
        for(let k=0;k<=panels;k++){const p=pulse(lo+h*k),w=h*f(4*p*(1-p))*(k===0||k===panels?1:k%2?4:2)/3;
          dy+=w*Math.cos(T*coeff[j]*p);dz+=w*Math.sin(T*coeff[j]*p);}
      }return [W*dy,W*dz];
    }
    let Y=0,Z=0;for(let j=0;j<4;j++)Z-=integrate(j,1)[1];
    for(let j=0;j<=index;j++){const q=integrate(j,j===index?v:1);Y+=q[0];Z+=q[1];}
    const p=pulse(v),a=Math.sign(y)*T*coeff[index]*p,L=f(4*p*(1-p));
    return {P:[x,Math.sign(y)*Y,Z],V:[1,0,0],U:[0,L*Math.cos(a),L*Math.sin(a)]};
  }
  return {bounds:exactProof(q),solve,jets};
}
function main(text){
  const model=make(text),rr=Array.from({length:25},(_,k)=>model.solve(k*Math.PI/24)),v=model.solve(Math.acos(-33/65));
  const range=n=>[Math.min(...rr.map(x=>x[n])),Math.max(...rr.map(x=>x[n]))];
  return {proof:model.bounds,observed_sigma:range("sigma"),observed_xi:range("xi"),largest_xy_residual:Math.max(...rr.map(x=>Math.max(Math.abs(x.z),Math.abs(x.h)))),old_witness_phase:v,grip_at_witness:model.jets(Math.acos(-33/65),.110999,.005).P,ends:[rr[0].coeff,rr[rr.length-1].coeff]};
}
if(typeof module!=="undefined")module.exports={exactProof,make,main};
if(typeof require!=="undefined"&&require.main===module){
  const fs=require("fs"),path=require("path"),crypto=require("crypto"),s=fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_grip_preserved_strip.cjs"),"utf8");
  if(crypto.createHash("sha256").update(s).digest("hex")!=="8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5")throw Error("native grip input");
  console.log(JSON.stringify(main(s)));
}
