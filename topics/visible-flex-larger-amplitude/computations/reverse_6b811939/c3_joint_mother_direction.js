'use strict';
const I=require('./c3_inherit_time'),J=require('./c3_harmonic_437_case'),D=require('./c3_dynamic_shoulder_case'),H=require('./c3_annulus_hopf_rows'),U=require('./c3_dual_annulus_case'),F=require('./c3_active_cold'),P=require('./threefold_receiver_north'),Cap=require('./c3_cap_height_band');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],add=(a,b,v=1)=>a.map((x,j)=>x+v*b[j]),scale=(a,b)=>a.map(v=>v*b),rot=(v,p)=>[Math.cos(p)*v[0]-Math.sin(p)*v[1],Math.sin(p)*v[0]+Math.cos(p)*v[1],v[2]];
function seed(get,read){
 const opt=D.fine,raw=I.compile(read).data(get,read,opt,0),m={exports:{}},a=read('c3_harmonic_437_case'),src=a.replace('...u,...v);','...u,...v,...ss,...sq,...qq);').replace('length:15','length:24');if(src===a||!src.includes('length:24'))throw Error('surface signature');new Function('module','require','process',src)(m,require,{argv:[]});const g=m.exports.surface(raw),marks=get('true-chart').mark,cap=[],st=raw.M.rows.map(v=>v.s);
 let capC=0;for(const [p,cut,l,sg,z] of [[Cap.input.N,1.65,1,1,0],[Cap.input.S,.52,Cap.input.lambda,-1,Cap.input.H]]){const v=P.run({C:p[0],b0:p[1],S:cut,Q:128,steps:290,meshRings:83,cloud:true});capC=Math.max(capC,v.actualC/l);for(const r of v.cloud)for(const x of r)cap.push([l*x[0],l*x[1],z+sg*l*x[2]]);}
 return {g,L:raw.L,mark:marks[0],seven:marks[1],cap,capC,st};
}
function perturbed(b,x){
 const {L,mark}=b;
 return function f(s,p){const raw=b.g(s,p),v=Array.from({length:6},(_,j)=>raw.slice(6+3*j,9+3*j)),o=s<mark?0:4,w=o?L-mark:mark,u=Math.max(0,Math.min(1,(s-(o?mark:0))/w)),t=u*(1-u),z=1-2*u,f=64*t*t*t,fs=192*t*t*z/w,fss=(384*t*z*z-384*t*t)/(w*w);
 for(let k=0;k<4;k++){const a=x[o+k];if(!a)continue;const m=k%2?3:0,h=Math.cos(m*p),hq=-m*Math.sin(m*p),hqq=-m*m*h,dir=k<2?[0,0,1]:[1,0,0],dp=k<2?[0,0,0]:[0,1,0],dpp=k<2?[0,0,0]:[-1,0,0],g=scale(dir,h),gp=add(scale(dir,hq),dp,h),gpp=add(add(scale(dir,hqq),dp,2*hq),dpp,h),y=[g,g,gp,g,gp,gpp],ss=[f,fs,f,fss,fs,f];for(let j=0;j<6;j++)for(let h=0;h<3;h++)v[j][h]+=a*ss[j]*y[j][h];}
 const [X,d,e,A,B,C]=v,c=cross(d,e),det=dot(c,c),n=scale(c,1/Math.sqrt(det)),g=[dot(d,d),dot(d,e),dot(e,e),dot(n,A),dot(n,B),dot(n,C)],K=(g[3]*g[5]-g[4]*g[4])/det,mean=(g[2]*g[3]+g[0]*g[5]-2*g[1]*g[4])/(2*det),curv=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-K));if(!(det>0)||!Number.isFinite(curv))throw Error('bad mother');return [...g,...X,...d,...e,curv,dot(n,add(X,[0,0,2.4],-1))];};
}
function assess(b,x,o={}){
 const f=perturbed(b,x),N=o.N||28,Q=o.Q||32,full=!!o.full,st=full?b.st:Array.from({length:65},(_,i)=>b.L*i/64),Qgeom=full?128:64,cloud=b.cap.slice(),ids=new Set(Array.from({length:84},(_,i)=>st.reduce((k,s,j)=>Math.abs(s-b.L*i/83)<Math.abs(st[k]-b.L*i/83)?j:k,0)));let C=b.capC,sigma=Infinity,where=null;
 for(let i=0;i<st.length;i++)for(let j=0;j<Qgeom;j++){const p=2*Math.PI*j/Qgeom,v=f(st[i],p);if(v[15]>C){C=v[15];where=[st[i],p];}sigma=Math.min(sigma,v[16]);if(ids.has(i))cloud.push(rot(v.slice(6,9),p));}
 const box=F.diameter(cloud),w=U.chart({g:f,L:b.L},N,Q),a=H.solve(w,{J:o.J||5,Jh:o.Jh||4,prior:.001,cw:5,poseW:2}),r=a.result.integratedCheck;return {x:x.slice(),N,Q,C,where,D:box.D,CD:C*box.D,sevenAtReference:b.seven,referenceRatio:b.seven/box.D,sampledShoulderSupport:sigma,chart:[w.diagnostic.orth,w.diagnostic.conformal],cost:r.bulkRMS**2+2*r.largestRimMode**2+dot(r.pose,r.pose),gauss:r.bulk,rms:r.bulkRMS,rim:r.largestRimMode,pose:r.pose,hMax:a.result.maxH};
}
function run(get,read){
 const b=seed(get,read),zero=Array(8).fill(0),base=assess(b,zero),sides=[];
 for(let i=0;i<8;i++){const pair=[];for(const a of [-.012,.012]){const x=zero.slice();x[i]=a;pair.push(assess(b,x));}sides.push(pair);}
 const d=sides.map(([a,b])=>(b.cost-a.cost)/.024),curv=sides.map(([a,b])=>(b.CD-a.CD)/.024),n=dot(curv,curv),p=Math.max(0,-dot(d,curv)/n),steps=[.014,.028,.045],v=d.map((u,i)=>-u-p*curv[i]),amp=Math.max(...v.map(Math.abs)),tests=steps.map(t=>assess(b,v.map(a=>a*t/amp)));
 const valid=[base,...sides.flat(),...tests].filter(x=>x.CD<9.995&&x.referenceRatio>.2&&x.sampledShoulderSupport>.5).sort((a,b)=>a.cost-b.cost),best=valid[0]||base;
 return {base,sides,tests,verification:[assess(b,zero,{N:72,Q:64,J:7,Jh:6,full:true}),assess(b,best.x,{N:72,Q:64,J:7,Jh:6,full:true})]};
}
module.exports={seed,perturbed,assess,run};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(run(get,read)));}
