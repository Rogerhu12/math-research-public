'use strict';
const Z=require('./c3_signed_area_calibration'),K=require('./c3_area_modulus_response'),T=require('./c3_coherent_transport_movie'),F=require('./c3_marked_cartesian_collocation'),E=require('./c3_boundary_energy'),LS=require('./c3_frozen_arc_refine');
const P=2*Math.PI/3,dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),sp=v=>[-v[1],v[0],0];
function modes(mark){const out=[];for(const w of [.72,1.08,1.42,mark-.018])for(const [axis,j] of [['scale',0],['scale',1],['radial',0],['radial',1],['height',0],['height',1],['azimuth',1]])out.push({w,axis,j});return out;}
function variation(Y,s,p,m){const {w,axis,j}=m,r=Z.collar(s,w);if(r.every(z=>z===0))return null;
 const k=3*j,odd=axis==='azimuth',f=odd?Math.sin(k*p):Math.cos(k*p),g=k*(odd?Math.cos(k*p):-Math.sin(k*p)),h=-k*k*f,a=[r[0]*f,r[1]*f,r[0]*g,r[2]*f,r[1]*g,r[0]*h];let V;
 if(axis==='scale'){V=Y.map(q=>q.slice());V[0][2]-=2.4;}else{const d=axis==='height'?[0,0,1]:axis==='radial'?[1,0,0]:[0,1,0],z=[0,0,0];V=[d,z,sp(d),z,z,sp(sp(d))];}
 return V.map((v,i)=>v.map((z,k)=>z*a[0]+(i===0?0:V[0][k]*a[i])+(i===3?2*V[1][k]*a[1]:i===4?V[1][k]*a[2]+V[2][k]*a[1]:i===5?2*V[2][k]*a[2]:0)));}
function prepare(d){const ms=modes(d.a.b.mark);return {...d,ms,points:d.rows.map(({s,Y},i)=>({s,Y,cc:ms.map((m,k)=>[k,variation(Y,s,P*(i%d.Q)/d.Q,m)]).filter(z=>z[1])}))};}
function evaluate(m,x,linear=false){
 const {a,Q,st,points}=m,L=a.b.L,D0=a.actual.D0,n=x.length,R=Array.from({length:n},(_,i)=>Float64Array.from({length:n},(_,j)=>+(i===j))),M=[new Float64Array(n),new Float64Array(n)];
 const rows=[],slope=[],md=[];let C=a.b.capC,support=Math.min(...a.capSupport),at=null;
 for(const [id,pt] of points.entries()){const Y=pt.Y.map(v=>v.slice());for(const [i,c] of pt.cc){const z=x[i];if(z)for(let k=0;k<6;k++)for(let j=0;j<3;j++)Y[k][j]+=z*c[k][j];}
 const [E,Fm,G]=T.form(Y),obs=F.obs(Y,[E,Fm,G]),D=Math.sqrt(obs.D)*P;if(obs.C>C){C=obs.C;at=[pt.s,P*(id%Q)/Q];}support=Math.min(support,dot(obs.N,[Y[0][0],Y[0][1],Y[0][2]-2.4]));
 md.push([E,P*Fm,P*P*G,D]);rows.push({x:pt.s/L,y:id%Q/Q,time:0,g:[L*L*E,L*P*Fm,P*P*G]});if(!linear)continue;
 const df=F.directions(Y,obs,[E,Fm,G]),u=pt.cc.map(([i,c])=>[i,2*dot(Y[1],c[1]),P*(dot(Y[2],c[1])+dot(Y[1],c[2])),2*P*P*dot(Y[2],c[2]),D0*df(c)[3]]);slope.push(u);
 const weight=(.02+Math.min(5000,1/Math.max(.007,10-D0*obs.C)**2))/points.length;
 for(const [i,,, ,cc] of u)for(const [j,,,,dd] of u)if(j<=i)R[i][j]+=weight*cc*dd;
 }
 const S=E.assemble({b:a.b,o:{Q},rows},0),fixed=new Float64Array(S.ng);for(let i=0;i<S.N;i++)fixed[i]=rows[i].x;const pcg=E.cg(S,S.apply(fixed).map(v=>-v),i=>i>=Q&&i<S.N-Q,550),v=pcg.x;for(let i=0;i<S.N;i++)v[i]+=fixed[i];const cap=dot(v,S.apply(v));
 if(linear)for(let i=0;i<st.length-1;i++){const ds=st[i+1]-st[i],A=ds/(2*Q);
 for(let j=0;j<Q;j++){const s=i*Q+j,t=i*Q+(j+1)%Q,ss=s+Q,tt=t+Q;
 const tri=(ids,us,uy)=>{for(const id of ids){const [e,f,g,d]=md[id],a=(g*us-f*uy)/(d*d),b=(e*uy-f*us)/(d*d),en=d*(a*us+b*uy);
 for(const [k,E,F,G] of slope[id]){const tr=(g*E-2*f*F+e*G)/(d*d);M[0][k]+=A*d*tr/2;M[1][k]+=A/3*(tr*en/2-d*(a*a*E+2*a*b*F+b*b*G));}}};
 tri([s,ss,tt],(v[ss]-v[s])/ds,(v[tt]-v[ss])*Q);tri([s,tt,t],(v[tt]-v[t])/ds,(v[t]-v[s])*Q);}}
 return {area:S.area,cap,C,CD0:C*D0,support,at,M,R};
}
function solve(m,ref,steps=10,initial=null){
 const n=m.ms.length;let x=initial?.slice()||Array(n).fill(0),history=[];for(let it=0;it<steps;it++){
 const v=evaluate(m,x,true),a=v.area/ref.area-1,b=v.cap/ref.cap-1,loss=Math.hypot(a,b);history.push([a,b,v.CD0]);if(loss<3e-11)break;
 const [u,w]=v.M.map((q,i)=>q.map(t=>t/(i?ref.cap:ref.area))),f=LS.factor(v.R,n-1,1e-5),du=f(u),dv=f(w),aa=dot(u,du),ab=dot(w,du),bb=dot(w,dv),det=aa*bb-ab*ab;if(!(det>1e-17))break;
 const l=(ab*b-bb*a)/det,k=(ab*a-aa*b)/det,d=du.map((t,i)=>t*l+dv[i]*k);let ok=false;
 for(let r=1;r>=1/128;r/=2){const y=x.map((v,i)=>v+r*d[i]);if(Math.max(...y.map(Math.abs))>.065)continue;const z=evaluate(m,y);
 if(z.CD0<=Math.max(9.985,v.CD0+.00001)&&Math.hypot(z.area/ref.area-1,z.cap/ref.cap-1)<loss){x=y;ok=true;break;}}if(!ok)break;}
 const z=evaluate(m,x);return {x,history,relativeArea:z.area/ref.area-1,relativeUnitCapacity:z.cap/ref.cap-1,CD0:z.CD0,support:z.support,at:z.at};}
module.exports={prepare,evaluate,variation,modes,solve};
