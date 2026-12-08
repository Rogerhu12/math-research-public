'use strict';
const Solver=require('./c3_harmonic_shoulder_chart'),I=require('./c3_inherit_time'),D=require('./c3_dynamic_shoulder_case');
const mod=(k,n)=>(k%n+n)%n,period=2*Math.PI/3,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function surface(data){const Q=data.angle.length,rows=data.M.rows,fac=Array.from({length:Q},(_,j)=>{let k=0;while(k<Q&&3*k%Q!==j)k++;if(k===Q)throw Error('wrong angular orbit');return k;});
 const A=rows.map(r=>fac.map(j=>{const [u,v,ss,sq,qq]=r.e[j].base,c=cross(u,v),d=dot(c,c);if(!(d>1e-14&&Number.isFinite(d)))throw Error('degenerate initial frame');
 const ni=c.map(x=>x/Math.sqrt(d)),z=[dot(u,u),dot(u,v),dot(v,v),dot(ni,ss),dot(ni,sq),dot(ni,qq)];const q=data.angle[j],cs=Math.cos(q),sn=Math.sin(q),X=r.y[j][0];z.push(cs*X[0]+sn*X[1],-sn*X[0]+cs*X[1],X[2],...u,...v);
 if(z.some(x=>!Number.isFinite(x)))throw Error('nonfinite initial two-jet');return z;
 }));
 const rs=rows.map(r=>r.s);
 return function at(s,p){let i=0,hi=rs.length-1;while(hi-i>1){const k=(hi+i)>>1;if(rs[k]<=s)i=k;else hi=k;}
  const t=Math.min(1,Math.max(0,(s-rs[i])/(rs[i+1]-rs[i]))),q=p*Q/period,j=Math.floor(q),u=q-j;
  const w=[-u*(u-1)*(u-2)/6,(u+1)*(u-1)*(u-2)/2,-(u+1)*u*(u-2)/2,(u+1)*u*(u-1)/6];
  return Array.from({length:15},(_,k)=>w.reduce((a,b,d)=>{const l=mod(j+d-1,Q);return a+b*(A[i][l][k]+t*(A[i+1][l][k]-A[i][l][k]));},0));
 };
}
function fit(get,read,o={N:80,Q:128},grid=D.fine){const original=I.compile(read).data(get,read,grid,0),f=surface(original),w=Solver.chart(f,original.L,o.N,o.Q);
 // Scalar alternatives in the same true conformal chart and the same ambient center.
 w.center=2.4;w.scalar=w.t.map((_,i)=>w.material.s[i].map((s,j)=>{const p=w.material.p[i][j],r=f(s,p),x=r.slice(6,9),u=r.slice(9,12),v=r.slice(12,15),n=cross(u,v);x[2]-=w.center;return {w:dot(x,x)/2,sigma:dot(x,n)/Math.sqrt(dot(n,n))};}));
 w.meridian=w.t.map((_,i)=>{const r=f(w.material.s[i][0],0),u=r.slice(9,12),v=r.slice(12,15),mt=w.material;return {X:r.slice(6,9),s:mt.s[i][0],p:mt.p[i][0],Ft:u.map((x,j)=>x*mt.St[i][0]+v[j]*mt.Pt[i][0]),Fq:u.map((x,j)=>x*mt.Sq[i][0]+v[j]*mt.Pq[i][0])};});return w;}
function brief(v){return {N:v.N,Q:v.Q,conformalLength:v.T,minA:Math.min(...v.A.map(r=>Math.min(...r))),maxA:Math.max(...v.A.map(r=>Math.max(...r))),diagnostic:v.diagnostic};}
module.exports={surface,fit,brief};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8'),v=fit(get,read,{N:+(process.argv[3]||80),Q:+(process.argv[4]||128)});
 if(process.argv[5])fs.writeFileSync(process.argv[5],JSON.stringify(v)+'\n');console.log(JSON.stringify(brief(v)));
}
