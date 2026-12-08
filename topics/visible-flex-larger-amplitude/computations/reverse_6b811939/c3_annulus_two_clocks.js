'use strict';
// Fixed-g first-order comparison with independent true cap angular velocities.
// South/north speeds may later be reparameterized in time to reach chosen endpoints.
const H=require('./c3_annulus_deformation_case'),Fact=require('./c3_frozen_arc_refine');
const dot=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0),add=(a,b,w)=>a.map((v,j)=>v+w*b[j]),norm=a=>Math.sqrt(dot(a,a));
function direction(w,J=8,K=8,JH=5,freePose=false){
 const n=K*JH,fields=Array.from({length:n},(_,k)=>w.t.map(t=>Array.from({length:w.Q},(_,j)=>Math.sin((Math.floor(k/JH)+1)*Math.PI*t/w.T)*Math.sin(2*Math.PI*(k%JH+1)*j/w.Q))));
 function mod(s,n){const m=H.moduleOf(w,J,1,null,(w,i,o)=>{const v=H.cap(w,i,o),a=i===0?s:n;return {...v,H:v.H.map(x=>a*x),P:v.P.map(t=>t.map(x=>a*x)),omega:v.omega.map(x=>a*x),x1:v.x1.map(x=>a*x)};});return m;}
 function evaluate(m,x){const r=m.residual(m.base.map((row,i)=>row.map((v,j)=>fields.reduce((v,f,k)=>v+f[i][j]*x[k],v)))),p=r.summary.pose;
 if(freePose){const y=w.meridian.at(-1).X,az=[0,0,1,-y[1],y[0],0],a=dot(p,az)/dot(az,az),b=p[5];r.summary.pose=add(p,az,-a);r.summary.pose[5]=0;r.summary.relativePose=[a,b];r.vec.splice(r.vec.length-7,6,...r.summary.pose.map(v=>v*.60));}
 return r;}
 const z=Array(n).fill(0),m=mod(0,0),cols=fields.map((_,k)=>{const x=z.slice();x[k]=1;return evaluate(m,x).vec;}),mat=cols.map((u,i)=>cols.map((v,j)=>j<=i?dot(u,v):0)),solve=Fact.factor(mat,n-1,1e-8);
 function one(s,n){const m=mod(s,n),a=evaluate(m,z),x=Array.from(solve(cols.map(c=>-dot(c,a.vec)))),r=evaluate(m,x);return {x,r};}
 const a=one(1,0),b=one(0,1),c=dot(a.r.vec,b.r.vec),aa=dot(a.r.vec,a.r.vec),bb=dot(b.r.vec,b.r.vec),sd=-c/aa,D=Math.sqrt((aa-bb)**2+4*c*c),small=(aa+bb-D)/2,large=(aa+bb+D)/2;
 function report(u,v){const m=mod(u,v),x=a.x.map((p,j)=>u*p+v*b.x[j]),r=evaluate(m,x);return {speeds:[u,v],cost:dot(r.vec,r.vec),...r.summary};}
 return {N:w.N,Q:w.Q,finiteHColumns:n,freePose,normalMatrix:[aa,c,bb],singular:[Math.sqrt(Math.max(0,small)),Math.sqrt(large)],southOptimalAtNorthOne:sd,individual:[report(1,0),report(0,1)],same:report(1,1),best:report(sd,1)};
}
module.exports={direction};if(require.main===module){const C=require('./c3_harmonic_437_case'),fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),w=C.fit(get,read,{N:parseInt(process.argv[3]||'72'),Q:64});for(const free of [false,true])console.log(JSON.stringify(direction(w,8,8,5,free)));}
