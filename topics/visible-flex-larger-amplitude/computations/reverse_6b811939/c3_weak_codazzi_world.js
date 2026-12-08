'use strict';
const {FFT}=require('./r389_receiver_core');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
// Cartesian II in the fixed arclength material chart, divided by the designed g.
function setup(M,J=3,blocks=4){
 const L=M.rows.at(-1).s,Q=M.rows[0].e.length,d=M.model.d,n=M.model.n,ft=new FFT(Q),ang=Array.from({length:Q},(_,i)=>M.model.angular(2*Math.PI*i/Q));
 const modes=M.rows.map(row=>{const I=ft.op(row.e.map(x=>Q*x.w-1),-1);return row.e.map((v,i)=>{const p=2*Math.PI*i/Q+I[i]-I[0];return Array.from({length:J+1},(_,k)=>[(k?2:1)*v.w*Math.cos(3*k*p),k?2*v.w*Math.sin(3*k*p):0]);});});
 const ids=Array.from({length:blocks+1},(_,k)=>M.rows.reduce((i,r,j)=>Math.abs(r.s-k*L/blocks)<Math.abs(M.rows[i].s-k*L/blocks)?j:i,0));
 function rowValues(row,jj,z,jac){
 const ps=row.rad,local=row.idx,K=local.length,g=row.g0;
 let la=0,lb=0,bp=g.b1;for(const [st,b,db] of ps){la+=b*z[st+d-2];lb+=b*z[st+d-1];bp+=db*z[st+d-1];}
 const h=Math.sqrt(g.A)*Math.exp(la/2),r=Math.sqrt(g.B)*Math.exp(lb/2),rp=r*bp/2,spec=Array.from({length:J+1},()=>[0,0,0]),grad=jac?Array.from({length:J+1},()=>Array.from({length:3},()=>new Float64Array(K))):null;
 for(let j=0;j<Q;j++){
  const e=row.e[j],a=ang[j],v=e.base.map(x=>x.slice()),[u,q,ss,sq,qq]=v;
  for(const [st,f,df,dd] of ps)for(let i=0;i<d-2;i++){const b=z[st+i],w=a[i];for(let l=0;l<3;l++){u[l]+=b*df*w[l];q[l]+=b*f*w[l+3];ss[l]+=b*dd*w[l];sq[l]+=b*df*w[l+3];qq[l]+=b*f*w[l+6];}}
  const E=dot(u,u),F=dot(u,q),G=dot(q,q),N=cross(u,q),det=dot(N,N);for(let i=0;i<3;i++)N[i]/=Math.sqrt(det);
  const x=e.ds,y=e.dq,steps=[[1/h**2,-2*x/h**2,(x/h)**2],[0,y/(h*r),-x*y/(h*r)],[0,0,(y/r)**2]],tr=[];
  for(let k=0;k<3;k++){const [aa,bb,cc]=steps[k],v=ss.map((t,l)=>aa*t+bb*sq[l]+cc*qq[l]),du=dot(v,u),dv=dot(v,q);tr.push({val:dot(v,N),gu:(G*du-F*dv)/det,gv:(E*dv-F*du)/det});}
  for(let t=0;t<=J;t++)for(let k=0;k<3;k++)spec[t][k]+=modes[jj][j][t][k===1?1:0]*tr[k].val;
  if(!jac)continue;let it=0;
  for(const [st,f,df,dd] of ps)for(let i=0;i<d;i++,it++){const w=a[i],v0=N[0]*w[0]+N[1]*w[1]+N[2]*w[2],v1=N[0]*w[3]+N[1]*w[4]+N[2]*w[5],v2=N[0]*w[6]+N[1]*w[7]+N[2]*w[8];
   for(let k=0;k<3;k++){const t=tr[k],[aa,bb,cc]=steps[k],z=i===d-2?-(2-k)*.5*f*t.val:i===d-1?-k*.5*f*t.val:(aa*dd-t.gu*df)*v0+(bb*df-t.gv*f)*v1+cc*f*v2;
    for(let j0=0;j0<=J;j0++)grad[j0][k][it]+=modes[jj][j][j0][k===1?1:0]*z;}
  }
 }
 const out=spec.map(([ell,m,nn],j)=>{const k=3*j,v=[r*nn,r*r*m,k*h*m+rp*ell,-k*h*r*ell],ds=jac?Array.from({length:4},()=>new Float64Array(K)):null;
 if(jac){const [de,dm,dn]=grad[j];let at=0;for(const [st,f,df] of ps)for(let i=0;i<d;i++,at++){
 const dh=i===d-2?h*f/2:0,dr=i===d-1?r*f/2:0,dpr=i===d-1?(rp*f+r*df)/2:0;ds[0][at]=r*dn[at]+dr*nn;ds[1][at]=r*r*dm[at]+2*r*dr*m;ds[2][at]=k*(dh*m+h*dm[at])+dpr*ell+rp*de[at];ds[3][at]=-k*((dh*r+h*dr)*ell+h*r*de[at]);}}
 return {v,ds};});return {out,local};
 }
 function evaluate(z,jac=false){
 const all=M.rows.map((r,i)=>rowValues(r,i,z,jac)),terms=[];
 for(let t=1;t<ids.length;t++){const lo=ids[t-1],hi=ids[t],width=M.rows[hi].s-M.rows[lo].s;
 for(let j=0;j<=J;j++)for(let k=0;k<(j?2:1);k++){
 let value=0;const a=jac?new Float64Array(n):undefined;
 for(let i=lo;i<=hi;i++){const s0=M.rows[Math.max(lo,i-1)].s,s1=M.rows[Math.min(hi,i+1)].s,ds=-(s1-s0)/2,bnd=(i===hi?1:0)-(i===lo?1:0),m=all[i],b=m.out[j];
 value+=bnd*b.v[k]+ds*b.v[k+2];if(jac)for(let z=0;z<m.local.length;z++)a[m.local[z]]+=bnd*b.ds[k][z]+ds*b.ds[k+2][z];}
 const scale=1/Math.sqrt(width*(1+3*j));terms.push({block:t,j:3*j,field:k?'mixed':'hoop',value,a,scale});}}
 return {terms,max:Math.max(...terms.map(t=>Math.abs(t.value))),sq:terms.reduce((x,t)=>x+(t.value*t.scale)**2,0),cuts:ids.map(i=>M.rows[i].s)};
 }return {evaluate};
}module.exports={setup};