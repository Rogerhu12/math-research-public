'use strict';
const {FFT}=require('./r389_receiver_core'),T=require('./c3_travel_family'),K=require('./c3_common_source_shape'),I=require('./c3_inherit_time'),W=require('./c3_travel_world_audit'),D=require('./c3_dynamic_shoulder_case'),S=require('./c3_frozen_arc_design');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function split(z){const k=K.options.k,j=K.options.j,d=2+3*j;if(z.length!==2*k*d)throw Error('initial/travel block length');
 return [0,1].map(b=>z.filter((_,i)=>Math.floor(i/d)%2===b));}
function rebase(b,x){const m=S.controls(b.L,K.options.k,K.options.j),f=m.apply(x),Q=b.angle.length,ft=new FFT(Q);
 for(const r of b.M.rows){f(r.s,b.L,b.angle,r.y);
  const d=[0,1,2].map(i=>ft.op(r.y.map(v=>v[0][i]),1)),dd=d.map(v=>ft.op(v,1)),ds=[0,1,2].map(i=>ft.op(r.y.map(v=>v[1][i]),1));
  r.e=r.y.map((y,i)=>{const p=b.angle[i],c=Math.cos(p),s=Math.sin(p),u=y[1],v=d.map(z=>z[i]),ss=y[2],sq=ds.map(z=>z[i]),qq=dd.map(z=>z[i]),n=cross(u,v),D=dot(n,n),base=[u,v,ss,sq,qq].map(z=>[c*z[0]+s*z[1],-s*z[0]+c*z[1],z[2]]);
   return {base,I:[dot(u,u),dot(u,v),dot(v,v),D],Kg:(dot(n,ss)*dot(n,qq)-dot(n,sq)**2)/D**2,w:1/Q,ds:0,dq:1};});
 }return b;
}
function bundle(L,k,j){const a=D.controls(L,k,j),b=D.controls(L,K.options.k,j);return {...a,radial(s){return [...a.radial(s),...b.radial(s).map(([i,...v])=>[a.n+i,...v])];}};}
function stack(t,z,extra,derivative){
 const u=W.coefficients(t,z,T.o.k,T.o.j,derivative),v=W.coefficients(t,extra,K.options.k,K.options.j,derivative),J0=T.o.j,J1=K.options.j,k=K.options.k,d0=3+6*J0,d1=3+6*J1,p0=2+3*J0,p1=2+3*J1,out=new Float64Array(u.length+k*d0);out.set(u);
 for(let i=0;i<k;i++)for(let j=0;j<d1;j++){const a=j<p1?j:p0+j-p1;out[u.length+i*d0+a]=v[i*d1+j];}return out;
}
function run(get,read,grid){const [x,b]=split(get('coupled').z),clip=I.compile(read),model={data:(g,r,o,t)=>{if(t!==0)throw Error('expected base');return rebase(clip.data(g,r,o,0),x);}},tmp={exports:{}};
 const tag="mid=get('mid-phase').z,end=get('end-phase').z",src=read('c3_dynamic_whole_movie');if(!src.includes(tag))throw Error('audit source changed');
 const code=src.replace(tag,"mid=get('travel').z,end=extra").replace('z=coefficients(t,mid,end,A.options.k,A.options.j)','z=combine(t,mid,end,false)').replace('vel=rate(t,mid,end,A.options.k,A.options.j)','vel=combine(t,mid,end,true)');
 new Function('module','require','process','combine','extra',code)(tmp,n=>n.endsWith('c3_dynamic_material')?model:n.endsWith('c3_dynamic_shoulder_case')?{controls:bundle,options:T.o}:require(n),{argv:[]},stack,b);
 return tmp.exports.movie(get,read,grid);
}
module.exports={split,rebase,bundle,stack,run};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(run(get,read,{...D.fine,cloudRings:83,times:16})));}
