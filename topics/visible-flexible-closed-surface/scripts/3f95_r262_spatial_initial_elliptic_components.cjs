"use strict";
function ellipticComparison(create){
 const xs=Array.from({length:41},(_,i)=>.111+.309*(i+.473)/41),ys=Array.from({length:329},(_,i)=>.0776*(i+.491)/329-.0388),ts=[0,Math.PI],api=create({ys,phases:ts,ng:4,held:false});
 const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const geom=it=>{const [P,V,U,A,B,C]=it,n=cross(V,U),ar=Math.hypot(...n),E=dot(V,V),F=dot(V,U),G=dot(U,U),aa=dot(A,n)/ar,bb=dot(B,n)/ar,cc=dot(C,n)/ar;
  return [(aa*cc-bb*bb)/ar**2,cc/G,(aa*G+cc*E-2*bb*F)/(2*ar**2),E,F,G,aa,bb,cc];};
 const samples=[],mask=[],best={op:null,opEll:null,same:null},act=[0,0,0,0];
 for(const x of xs){const r=api.ring(x),one=[];for(let j=0;j<ys.length;j++){const a=geom(r.jets[0][j]),b=geom(r.jets[1][j]),op=a[1]*b[1]<0,ell=a[0]>.0001;
 one.push([a[0],a[1],b[0],b[1],a[2],b[2]]);function good(k,v){if(!best[k]||best[k].score<v)best[k]={score:v,x,y:ys[j],initial:a,terminal:b,jets:r.jets.map(z=>z[j])};}
 if(ell){act[0]++;if(op){act[1]++;good("op",a[0]*Math.min(Math.abs(a[1]),Math.abs(b[1])));if(b[0]>.0001){act[2]++;good("opEll",Math.min(a[0],b[0])*Math.min(Math.abs(a[1]),Math.abs(b[1])));}}else{act[3]++;good("same",a[0]*Math.min(Math.abs(a[1]),Math.abs(b[1])));}}
 }samples.push(one);}
 return {xs,ys,act,best,samples};}
function run(){return ellipticComparison(require("./3f95_r262_spatial_wing_jet_table.cjs").create);}
if(typeof module!=="undefined")module.exports={ellipticComparison,run};
if(typeof require!=="undefined"&&require.main===module){const v=run();console.log(JSON.stringify({grid:[v.xs.length,v.ys.length],counts:v.act,witnesses:v.best}));}
