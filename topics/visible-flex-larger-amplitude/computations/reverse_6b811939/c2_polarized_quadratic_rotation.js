'use strict';
const V=require('./c2_polarized_continuation'),R=require('./c2_polarized_radius'),A=require('./c2_polarized_signed_axis');
const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],labels=['X','U','W','A','M','N'];
function diff(xs,y,i){const start=Math.max(0,Math.min(xs.length-5,i-2)),x=xs[i];let d=0,e=0;for(let k=0;k<5;k++){const a=xs[start+k];let v=1,vp=0,vpp=0;for(let m=0;m<5;m++)if(m!==k){const nm=a-xs[start+m],t=(x-xs[start+m])/nm;vpp=vpp*t+2*vp/nm;vp=vp*t+v/nm;v*=t;}d+=vp*(y[start+k]-y[i]);e+=vpp*(y[start+k]-y[i]);}return [d,e];}
function solve(w,nr){const m=V.frozen(w,w.b,nr),g=m.s,z=g.map(y=>y.dir*y.z+(y.dir>0?0:m.w.H)),ss=g.map(y=>y.s),N=g.length,diag=Array(N).fill(1),lo=Array(N).fill(0),hi=Array(N).fill(0),rhs=Array(N).fill(0),a=Array(N).fill(0),f=Array(N).fill(0),r=Array(N).fill(0),r2=[];
 let minPivot=1e20;for(let i=1;i<N-1;i++){const y=g[i],p=y.dir*y.p/y.w,t=y.dir*y.T,F=y.dir*y.f,v=-y.K/(y.r*y.w**3),left=z[i]-z[i-1],right=z[i+1]-z[i];if(!(left>0&&right>0))throw Error('folded meridian height');
 lo[i]=2/(left*(left+right));hi[i]=2/(right*(left+right));diag[i]=15*v-lo[i]-hi[i];rhs[i]=4*v*F*t;a[i]=(9*y.B*y.B+4*F*F)/(4*y.r);f[i]=t*(3*y.B+2*p*F);r[i]=p;}
 for(let i=1;i<N;i++){let l=lo[i]/diag[i-1];diag[i]-=l*hi[i-1];rhs[i]-=l*rhs[i-1];minPivot=Math.min(minPivot,Math.abs(diag[i]));}
 const Q=Array(N).fill(0),P=Array(N).fill(0),W=Array(N).fill(0);for(let i=N-1;i>=0;i--)Q[i]=(rhs[i]-(i+1<N?hi[i]*Q[i+1]:0))/diag[i];
 for(let i=1;i<N-1;i++){const qp=diff(z,Q,i)[0];P[i]=a[i]-4*Q[i];W[i]=(g[i].r*qp-f[i]+15*r[i]*Q[i]-4*r[i]*a[i])/4;}
 const sol=[P,Q,W].map(t=>t.map((x,i)=>{const [d,e]=i===0||i===N-1?[0,0]:diff(ss,t,i);return [x,d,e];}));
 return {m,g,N,z,sol,minPivot,max:sol.map(a=>Math.max(...a.map(x=>Math.abs(x[0]))))};
}
function profile(m,i,q,phi){
 const px=m.sol[0][i],t=m.sol[1][i],w=m.sol[2][i],co=Math.cos(4*q-2*phi)-Math.cos(4*q),sn=Math.sin(4*q-2*phi)-Math.sin(4*q),
 h=k=>[px[k]*co,t[k]*sn,w[k]*co],a=k=>[-(4*px[k]+t[k])*sn,(px[k]+4*t[k])*co,-4*w[k]*sn];
 return [h(0),h(1),a(0),h(2),a(1),[-(17*px[0]+8*t[0])*co,-(17*t[0]+8*px[0])*sn,-16*w[0]*co]];
}
function audit(w,data,b,Q,T){
 const mod=data.m,D0=A.scan(mod.w,b,48,true,Math.max(2,Math.round((data.N-1)/240))).D;
 let Gmax=0,cd=0,minD=Infinity,minSupport=Infinity,at=[],ct=[],second=0,cm=0,avg=0,vol=0;
 for(let i=1;i<data.N-1;i++){const z=data.g[i],pill={...z,zbias:z.dir>0?0:mod.w.H};
 for(let j=0;j<Q;j++){const q=pi*j/Q,ref=R.geom(pill,b,q,1),base=R.geom(pill,0,q,1),E=dot(ref.U,ref.U),F=dot(ref.U,ref.W),gg=dot(ref.W,ref.W),D=E*gg-F*F;
 for(let k=1;k<T;k++){const ph=pi*k/T,u=R.geom(pill,b,q-ph/2,1),y=profile(data,i,q,ph),J=labels.map((v,l)=>u[v].map((x,n)=>x+b*b*y[l][n])),[X,U,V,SS,SQ,QQ]=J,e=dot(U,U),f=dot(U,V),g=dot(V,V),a=e-E,bb=f-F,c=g-gg,hh=(gg*a+E*c-2*F*bb)/(2*D),er=Math.abs(hh)+Math.sqrt(Math.max(0,hh*hh-(a*c-bb*bb)/D)),
 cc=cross(U,V),di=dot(cc,cc),N=cc.map(t=>-t/Math.sqrt(di)),l=dot(N,SS),m=dot(N,SQ),n=dot(N,QQ),H=(e*n+g*l-2*f*m)/(2*di),K=(l*n-m*m)/di,C=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));
 if(!Number.isFinite(er+C))throw Error('invalid polarized phase');if(er>Gmax){Gmax=er;at=[z.s,q,k];}if(C>cm){cm=C;ct=[z.s,q,k];}minD=Math.min(minD,di/D);minSupport=Math.min(minSupport,dot(X,N));
 const t0=[ref.U,ref.W],tu=[u.U,u.W],ds=[base.U,base.W],v=[y[1],y[2]],ii=[];for(let h=0;h<2;h++)for(let t=h;t<2;t++)ii.push((dot(tu[h],tu[t])-dot(t0[h],t0[t]))/(b*b)+dot(ds[h],v[t])+dot(ds[t],v[h]));second=Math.max(second,Math.abs(ii[0]),Math.abs(ii[1])/z.r,Math.abs(ii[2])/(z.r*z.r));}
 }}
 const poles=Math.max(Math.abs(1+.75*b),Math.abs(1-.75*b),Math.abs((1+.75*b*mod.w.mu)/mod.w.scale),Math.abs((1-.75*b*mod.w.mu)/mod.w.scale));
 return {nr:(data.N-1)/4,Q,T,b,D0,Gmax,C:Math.max(cm,poles),CD:Math.max(cm,poles)*D0,minD,minSupport,at,ct,second,maxProfiles:data.max,minPivot:data.minPivot};
}
module.exports={solve,profile,audit};if(require.main===module){for(let n of [60,120,240]){const d=solve(V.word,n);for(const t of [.25,.5,1])console.log(JSON.stringify(audit(V.word,d,t*V.word.b,40,16)));}}