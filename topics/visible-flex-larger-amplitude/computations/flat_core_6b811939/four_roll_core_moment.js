'use strict';
// Coefficient of t^3 in the literal, welded radial metric at the x-roll rim.
// t=(r-rho)/span. This is a floating-point endpoint diagnostic.
const fs=require('fs'),P=require('./four_roll_positive_port'),I=require('./four_roll_receiver'),B=require('./four_roll_bridge'),{input}=require('./four_roll_cold');
function moment(v,Q=160){
 const inp=input(v),cap=P.positiveCap('n',v.capJ,v.capNr,v.chart).cap,r=inp.rho,S=inp.span,old=I.oldPolar(inp),port=P.wrap(cap,r,48),kbase=v.x.slice(1+v.m*(v.j+1));
 function polar(u){let a=0,b=.32;for(let j=0;j<58;j++){let x=(a+b)/2;if(old(x).r<u)a=x;else b=x;}return old((a+b)/2);}
 const H=B.gauss(u=>{let y=polar(u);return y.sin/y.p;},0,r),o=polar(r),rows=[];
 for(let i=0;i<Q;i++){let q=(i+.5)*Math.PI/(2*Q),z=new Float64Array(6);
  for(let j=0;j<kbase.length;j++){let a=B.rollBasisJet(r,q,inp,'x',j,v.p.deg);for(let k=0;k<6;k++)z[k]+=kbase[j]*a[k];}
  let w=35*v.x[0];for(let k=0;k<v.m;k++)for(let j=0;j<=v.j;j++)w+=(k%2?-1:1)*v.x[1+k*(v.j+1)+j]*Math.cos(2*j*q);
  const a=2.5*S*o.sin/o.p+35*(port(q).z-H-z[0])+S*S*w,k=z[1],p=z[2]/r,u=z[5]/r,d=1-p*p;
  rows.push({k,u,d,B:d+k*u,a});
 }
 const f=E=>rows.reduce((s,w)=>s+w.B/w.d/Math.sqrt(E*w.d-w.k*w.k),0)/Q-1;let l=.9,h=1.1;if(!(f(l)>0&&f(h)<0))throw Error('reference bracket');
 for(let j=0;j<60;j++){let e=(l+h)/2;if(f(e)>0)l=e;else h=e;}let e=(l+h)/2,n=0,d=0;
 for(let w of rows){let t=(e*w.d-w.k*w.k)**-1.5;n+=t*(w.k+e*w.u)*w.a;d+=t*w.B;}
 const e3=8*n/(S*d);return {Q,radialBaseAtCore:e,z4min:Math.min(...rows.map(x=>x.a)),z4max:Math.max(...rows.map(x=>x.a)),E_t3:e3,K_t2:1.5*e3/(r*S)};
}
module.exports={moment};if(require.main===module)console.log(JSON.stringify(moment(JSON.parse(fs.readFileSync(process.argv[2])),+(process.argv[3]||160))));
