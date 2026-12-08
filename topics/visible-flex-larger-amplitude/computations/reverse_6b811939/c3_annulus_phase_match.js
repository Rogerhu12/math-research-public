'use strict';
// An independent finite-time Gauss/Codazzi receiver at fixed material A.
// One SO(3) path along the mirror meridian measures both true cap poses.
const Cap=require('./c3_cap_height_band'),P=require('./threefold_receiver_north'),G=require('./nonradial_c3_annulus'),Fact=require('./c3_frozen_arc_refine'),Chart=require('./c3_harmonic_437_case');
const plus=(a,b,f=1)=>a.map((x,k)=>x+f*b[k]),times=(a,f)=>a.map(x=>x*f),dot=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],rep=r=>[...r,...r,...r],apply=(m,v)=>m.map(r=>dot(r,v)),T=m=>m[0].map((_,j)=>m.map(r=>r[j])),mm=(a,b)=>T(b).map(col=>apply(a,col)),prod=(a,b)=>T(mm(a,b)),Id=[[1,0,0],[0,1,0],[0,0,1]];
function exp(v){const a=Math.hypot(...v),s=a<1e-7?1-a*a/6:Math.sin(a)/a,c=a<1e-7?.5-a*a/24:(1-Math.cos(a))/(a*a);return T(Id.map(u=>{const z=cross(v,u);return plus(plus(u,z,s),cross(v,z),c);}));}
function rim(w,i,h,steps=240){
 const left=i===0,sg=left?1:-1,flip=left?-1:1,l=left?Cap.input.lambda:1,z=left?Cap.input.H:0,bp=left?Cap.input.S:Cap.input.N,cut=left?.52:1.65;
 const north=P.run({C:bp[0],b0:bp[1],S:cut,Q:32,steps,phase:h,cloud:true,meshRings:1}),Y=north.rim[0],Y0=h===0?Y:P.run({C:bp[0],b0:bp[1],S:cut,Q:32,steps,cloud:true,meshRings:1}).rim[0],r=north.edge,real=(v)=>[v[0],v[1],flip*v[2]],pos=(v)=>plus(times(real(v),l),[0,0,z]),frame=y=>[real(y.slice(3,6)),real(y.slice(6,9)),real(y.slice(9,12))],O=prod(T(frame(Y)),frame(Y0)),H=[],Pp=[];for(let j=0;j<w.Q;j++){const p=w.material.p[i][j],a=w.material.St[i][j],c=w.material.Sq[i][j],d=w.material.Pt[i][j],f=w.material.Pq[i][j],ds=Math.sin(3*(p+h))-Math.sin(3*p),dc=Math.cos(3*(p+h))-Math.cos(3*p),ll=-r.a*r.g**2*dc/l,m=sg*r.r*r.g*r.a*ds,n=l*r.r**2*r.a*dc;H.push(-(r.g**2-1)*r.a*dc/(2*l));Pp.push([(ll*(a*a-c*c)+2*m*(a*d-c*f)+n*(d*d-f*f))/4,-(ll*a*c+m*(a*f+c*d)+n*d*f)/2]);}
 return {H,P:Pp,O,X:pos(Y.slice(0,3)),X0:pos(Y0.slice(0,3))};
}
function pose(w,L,R,H,P){
 const N=w.N,dt=w.T/N,inc=t=>{const u=w.meridian[t],a=w.A[t][0],[pr,pi]=P[t][0];return plus(times(u.Ft,-2*pi/a),u.Fq,-H[t][0]-2*pr/a);};
 let O=L.O,X=L.X,v=inc(0),f=apply(O,w.meridian[0].Ft);
 for(let i=1;i<=N;i++){const vv=inc(i),D=exp(times(plus(v,vv),dt/2));O=prod(O,D);const g=apply(O,w.meridian[i].Ft);X=plus(X,plus(f,g),dt/2);v=vv;f=g;}
 const rot=O.flat().map((v,j)=>v-R.O.flat()[j]),x=plus(X,R.X,-1);return {values:[...rot,...x],rotation:Math.max(...rot.map(Math.abs)),translation:Math.hypot(...x)};
}
function model(w,h,J=8,Hj=5,Rk=6,C=Infinity,shared=null){
 const Q=w.Q,n=w.N,S=n+1,modes=Array.from({length:2*J+1},(_,k)=>3*(k-J)),left=rim(w,0,h),right=rim(w,n,h),A=w.A.map(rep),At=w.At.map(rep),Aq=w.Aq.map(rep),
 base=w.t.map(x=>left.H.map((a,j)=>a+(right.H[j]-a)*(x/w.T)**2*(3-2*x/w.T))),functions=Array.from({length:Rk*(1+2*Hj)},(_,l)=>{const i=1+Math.floor(l/(1+2*Hj)),m=l%(1+2*Hj);return w.t.map(x=>Array.from({length:Q},(_,q)=>Math.sin(i*Math.PI*x/w.T)*(m?m%2?Math.cos(2*Math.PI*((m+1)/2)*q/Q):Math.sin(2*Math.PI*(m/2)*q/Q):1)));});
 const sample=x=>base.map((r,i)=>r.map((y,j)=>functions.reduce((v,f,k)=>v+x[k]*f[i][j],y)));
 function polar(H,first,last){const r=G.recover({t:w.t,A,At,Aq,H:H.map(rep),pNorth:rep(first),pSouth:rep(last)},modes),D=H.map((u,i)=>u.map((_,j)=>r.reduce((s,v)=>{const ang=2*Math.PI*j*v.k/(3*Q),c=Math.cos(ang),sn=Math.sin(ang),[rx,ix]=v.P[i];return [s[0]+c*rx-sn*ix,s[1]+c*ix+sn*rx];},[0,0])));return {D,rim:r.flatMap(v=>v.mismatch)};}
 const baseP=polar(base,left.P,right.P),zero=left.P.map(()=>[0,0]),cols=shared||functions.map(f=>polar(f,zero,zero));
 function evaluate(x,linear=false){const H=sample(x),D=baseP.D.map((r,i)=>r.map((v,j)=>v.map((v,a)=>cols.reduce((y,d,k)=>y+x[k]*d.D[i][j][a],v)))),p=pose(w,left,right,H,D),out=[],jac=linear?functions.map(()=>[]):null,dm=linear?functions.map(()=>0):null;
 let gs=0,rms=0,curv=0,mean=0,aw=0;for(let i=0;i<=n;i++)for(let j=0;j<Q;j++){const H0=w.H[i][j],p=w.P[i][j],e=D[i][j],a=w.A[i][j],h=H[i][j],eps=2*H0*h+h*h-4*(2*dot(p,e)+dot(e,e))/(a*a),c=Math.abs(H0+h)+2*Math.hypot(...plus(p,e))/a,ww=i===0||i===n?.5:1;gs=Math.max(gs,Math.abs(eps));rms+=eps*eps;curv=Math.max(curv,c);mean+=ww*a*h;aw+=ww*a;out.push(eps/Math.sqrt(S*Q),Math.max(0,c-C)*.7/Math.sqrt(S*Q));if(linear){const hyd=Math.sign(H0+h),p1=plus(p,e),pn=Math.hypot(...p1);for(let k=0;k<functions.length;k++){const vh=functions[k][i][j],vp=cols[k].D[i][j],dprod=dot(p1,vp);jac[k].push((2*(H0+h)*vh-8*dprod/(a*a))/Math.sqrt(S*Q),c>C?.7*(hyd*vh+(pn?2*dprod/(a*pn):0))/Math.sqrt(S*Q):0);dm[k]+=ww*a*vh;}}}
 const bounds=baseP.rim.map((v,i)=>cols.reduce((t,c,k)=>t+x[k]*c.rim[i],v));out.push(...bounds.map(x=>x*1.5),...p.values.map(x=>x*.6),2*mean/aw);if(!out.every(Number.isFinite))throw Error('nonfinite annular response');if(linear){const tiny=1e-6;for(let k=0;k<functions.length;k++){const u=H.map((r,i)=>[r[0]+tiny*functions[k][i][0]]),v=D.map((r,i)=>[plus(r[0],cols[k].D[i][0],tiny)]),pp=pose(w,left,right,u,v);jac[k].push(...cols[k].rim.map(v=>v*1.5),...pp.values.map((v,i)=>(v-p.values[i])*.6/tiny),2*dm[k]/aw);}}return {out,jac,loss:dot(out,out),summary:{gauss:gs,gaussRMS:Math.sqrt(rms/(S*Q)),largestRimMode:Math.max(...bounds.map(Math.abs)),shapeC:curv,mean:mean/aw,rotation:p.rotation,translation:p.translation}};}
 return {n:functions.length,evaluate,cols};
}
function fit(m,steps=8,x0){let x=x0||Array(m.n).fill(0),r=m.evaluate(x),mu=.00001;const initial=r.summary,logs=[];for(let it=0;it<steps;it++){const col=m.evaluate(x,true).jac,mat=col.map((u,i)=>col.map((v,j)=>j<=i?dot(u,v):0)),b=col.map(c=>-dot(c,r.out));let ok=false;
 for(let k=0;k<4&&!ok;k++){const u=Fact.factor(mat,m.n-1,mu)(b);for(let a of [1,.5,.25,.125,.0625]){const y=plus(x,u,a),v=m.evaluate(y);if(v.loss<r.loss*(1-1e-9)){x=y;r=v;ok=true;logs.push({it,step:a,loss:v.loss,...v.summary});break;}}if(ok)mu=Math.max(.000001,mu*.7);else mu*=10;}if(!ok)break;}return {x,initial,logs,final:r.summary};}
function shared(w,phases,J,Hj,Rk,C){
 let cols;const dim=1+2*Hj,entries=phases.map(u=>{const m=model(w,u*Math.PI/3,J,Hj,Rk,C,cols);cols=m.cols;const weight=Array.from({length:m.n},(_,k)=>k%dim===0||k%dim%2?1-Math.cos(u*Math.PI):Math.sin(u*Math.PI));return {u,m,weight};}),n=entries[0].m.n;
 function evaluate(x,linear=false){const out=[],jac=linear?Array.from({length:n},()=>[]):null,stats=[];for(const e of entries){const r=e.m.evaluate(x.map((a,j)=>a*e.weight[j]),linear);stats.push({u:e.u,...r.summary});out.push(...r.out.map(v=>v/Math.sqrt(entries.length)));if(linear)for(let j=0;j<n;j++)jac[j].push(...r.jac[j].map(v=>v*e.weight[j]/Math.sqrt(entries.length)));}return {out,jac,loss:dot(out,out),summary:{phases:stats}};}
 return {n,evaluate};
}
function run(get,read,o={N:32,Q:32},verify={N:64,Q:64}){
 const {D0}=require('./c3_fixed_initial_jets').initialDiameter(get,read),w=Chart.fit(get,read,o),m=shared(w,[.25,.5,.75,1],7,4,6,10/D0),r=fit(m,8),v=Chart.fit(get,read,verify),q=shared(v,Array.from({length:9},(_,i)=>i/8),7,4,6,10/D0);
 return {D0,coarse:Chart.brief(w),fine:Chart.brief(v),variables:m.n,logs:r.logs,fineResponse:q.evaluate(r.x).summary};
}
module.exports={exp,prod,rim,pose,model,shared,fit,run};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(run(get,read)));}

