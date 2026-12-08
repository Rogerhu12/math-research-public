'use strict';
const F=require('./c2_polarized_cubic_fit'),B=require('./c2_polarized_cubic_radial'),L=require('./c2_polarized_full_kernel'),V=require('./c2_polarized_continuation'),A=require('./c2_polarized_signed_axis'),P=require('./c2_polarized_poles');
const dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],comb=(a,s,b)=>a.map((z,i)=>z+s*b[i]),pi=Math.PI;
function physical(z,x,withRow=false){
 const j=z.jets.map(v=>v.slice());for(let k=0;k<z.ids.length;k++){const y=x[z.ids[k]];for(let i=1;i<6;i++)for(let d=0;d<3;d++)j[i][d]+=y*z.basis[k][i][d];}
 const [,U,V,L,M,N]=j,E=dot(U,U),G=dot(V,V),F=dot(U,V),n=cross(U,V),D=dot(n,n);if(!(D>0))throw Error('degenerate witness');
 const nr=n.map(y=>y/Math.sqrt(D)),l=dot(nr,L),m=dot(nr,M),b=dot(nr,N),ie=1/Math.sqrt(E),ig=Math.sqrt(E/D),off=F/E,
 aa=l/E,bb=(m-off*l)/Math.sqrt(D),cc=(b-2*off*m+off*off*l)*E/D,th=.5*Math.atan2(2*bb,aa-cc),H=(aa+cc)/2,delta=Math.hypot((aa-cc)/2,bb),v=H>=0?H+delta:H-delta;
 if(!withRow)return Math.abs(v);
 const a=Math.cos(th+(H<0?pi/2:0)),c=Math.sin(th+(H<0?pi/2:0)),s=a*ie-c*ig*off,q=c*ig,
 dd=L.map((z,i)=>s*s*z+2*s*q*M[i]+q*q*N[i]),fs=U.map((z,i)=>s*z+q*V[i]),d1=dot(U,dd),d2=dot(V,dd),xs=(G*d1-F*d2)/D,xq=(E*d2-F*d1)/D;
 const row=z.basis.map(([,u,t,l,m,n])=>Math.sign(v)*(dot(nr,l)*s*s+2*dot(nr,m)*s*q+dot(nr,n)*q*q-xs*dot(nr,u)-xq*dot(nr,t)-2*v*(s*dot(fs,u)+q*dot(fs,t))));
 return {v:Math.abs(v),row};
}
function poles(w,n,j,u){const g=F.frozen(w,w.b,240),src=B.modes(n,j,u===0),rate=pi/g.L,out=[];
 for(let h=0;h<2;h++){const d=h?-1:1,sc=h?g.w.scale:1,mul=h?g.w.mu:1,a=d/sc,b=d*3*u*w.b*mul/(4*sc),z=[0,0,0],
  jets=[z,[1,0,0],[0,1,0],[0,0,a+b],z,[0,0,a-b]],r=B.radial(n,pi*h,src),ids=[],basis=[];
  r.ids.forEach((id,k)=>{let {l,m,k:t}=src[id];if(t===0&&Math.abs(m)===1){const dd=d*rate*r.yp[k];ids.push(id);basis.push([z,[dd,0,0],[0,m*dd,0],z,z,z]);}
  if(t===1&&(m===0||m===2)){const dd=rate*rate*r.ypp[k];ids.push(id);basis.push([z,z,z,[0,0,dd],z,[0,0,(m===0?1:-1)*dd]]);}});
  out.push({s:h*g.L,q:0,jets,ids,basis});}return out;
}
function collect(w,n,j,u,x,nr,nq){const ps=poles(w,n,j,u),bins=new Map(),len=F.frozen(w,w.b,nr).L;
 F.data(w,w.b,n,j,nr,nq,u,u===0,false,(p,e)=>{const z={s:p.s,q:p.q,jets:[e.x,e.U,e.V,e.L,e.T,e.Q],ids:p.ids,basis:e.basis},v=physical(z,x),id=Math.min(17,Math.floor(18*p.s/len))*4+Math.min(3,Math.floor(8*Math.min(p.q,pi-p.q)/pi));
 const old=bins.get(id);if(!old||v>old.v)bins.set(id,{v,z});});
 return ps.concat(Array.from(bins.values()).sort((a,b)=>b.v-a.v).slice(0,40).map(a=>a.z));
}
function fit(w,n,j,u,seed,steps=8,nr=60,nq=26,guarded=true){
 const d=F.data(w,w.b,n,j,nr,nq,u,u===0,true),c=d.axis,N=d.N,cap=3.531,alpha=.08,area=d.samples.reduce((s,p)=>s+p.wt,0);
 let x=seed||Array(N).fill(0),hist=[],mu=.0005,ps=[];
 function obj(y,der=false){const v=F.evaluate(d.samples,y,der);let t=v.rms*v.rms*area,peak=0;for(let z of ps){const r=physical(z,y,der),k=der?r.v:r;peak=Math.max(peak,k);if(k<=cap)continue;const e=k-cap;t+=alpha*e*e;
 if(der)for(let i=0;i<z.ids.length;i++){const id=z.ids[i],g=alpha*r.row[i];v.g[id]+=g*e;for(let k=0;k<=i;k++)v.H[id][z.ids[k]]+=g*r.row[k];}}
 return {...v,t,peak};}
 for(let i=0;i<steps;i++){if(guarded&&(i%3===0))ps=collect(w,n,j,u,x,40,18);const v=obj(x,true);hist.push([v.rms,v.max,v.peak]);
 let next;for(let rep=0;rep<4&&!next;rep++){let H=v.H.map((t,k)=>{const y=t.slice();y[k]+=mu*(y[k]+1e-7);return y;}),solve=L.chol(H),step=solve(v.g).map(a=>-a),r=solve(c),corr=u===0?0:(dot(c,x)+dot(c,step))/dot(c,r);
 for(let f of [1,.5,.25,.125,.0625,.03125]){const y=x.map((a,k)=>a+f*(step[k]-r[k]*corr));if(obj(y).t<v.t*(1-1e-9)){next=y;break;}}mu=next?Math.max(1e-8,mu*.65):mu*7;
 }if(!next)break;x=next;}
 return {x,hist};
}
module.exports={physical,poles,collect,fit};