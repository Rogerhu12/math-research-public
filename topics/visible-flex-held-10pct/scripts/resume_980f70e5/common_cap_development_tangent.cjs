/* Differentiate the actual Cartesian development, including phase and integrated position. */
"use strict";
function prepare(r,E,d,target,axisAnchor,axisY,edge,port,srr,lattice,N=4096){
 const h=2*Math.PI/N,nq=N/4,H=edge[0],S=edge[1],gap=port.signed,jo=[];
 const sum=a=>{let s=0,c=0;for(const x of a){const y=x-c,t=s+y;c=(t-s)-y;s=t;}return s;};
 for(let j=0;j<N;j++){
  const a=h*j;let z=0,zt=0,ztt=0,s=0,st=0,s2=0;
  for(let k=0;k<Math.max(H.length,S.length,gap.length,srr.length);k++){
   const f=2*k,c=Math.cos(f*a),sn=Math.sin(f*a),v=H[k]||0,w=(S[k]||0)+(gap[k]||0);z+=v*c;zt-=f*v*sn;ztt-=f*f*v*c;s+=w*c;st-=f*w*sn;s2+=(srr[k]||0)*c;
  }
  const tau=zt/r,qt=ztt/r,ed=E*(1-tau*tau)-s*s,L=Math.sqrt(ed),omega=(s*s+E*tau*tau-(E-1))/(L*(1+L))+s*qt/((1-tau*tau)*L);
  jo.push([z,zt,ztt,s,st,s2,tau,L,omega]);
 }
 const mean=sum(jo.map(q=>q[8]))/N,prim=lattice(N).antiderivative(Float64Array.from(jo,q=>q[8]-mean));
 const F=[],RR=[],aux=[];
 for(let j=0;j<=nq;j++){
  const [z,zt,ztt,s,st,s2,tau,L]=jo[j],th=j*h,phi=(1+mean)*th+prim[j],e=[Math.cos(phi),Math.sin(phi)],t=[-e[1],e[0]],h0=Math.sqrt(1-tau*tau),D=L*L/E;
  const Yr=e.map((v,k)=>(L*v-s*tau*t[k])/h0),Yt=t.map(v=>r*h0*v),Xr=[...Yr,s],Xt=[...Yt,zt];
  const B=[...Yr.map((v,k)=>-(s*v/E+zt*Yt[k]/(r*r))/D),1],aa=s2-d/E*s,bb=st-zt/r,cc=ztt+r*s/E;
  const Rr=Xr.map((v,k)=>d*v/E+aa*B[k]),Rt=Xt.map((v,k)=>v/r+bb*B[k]),Tt=Xr.map((v,k)=>-r*v/E+cc*B[k]);
  F.push([[0,0,z],Xr,Xt,Rr,Rt,Tt]);RR.push(target(th));aux.push({phi,e,t,h0,D,Yr,Yt,B,aa,bb,cc});
 }
 function integrate(q,start){const X=[start,0];q[0][0][0]=start;for(let j=0;j<nq;j+=2)for(let k=0;k<2;k++){const a=q[j][2][k],b=q[j+1][2][k],c=q[j+2][2][k];q[j+1][0][k]=X[k]+h*(5*a+8*b-c)/12;X[k]+=h*(a+4*b+c)/3;q[j+2][0][k]=X[k];}return X;}
 const endpoint=integrate(F,axisAnchor),residual=F.map((row,j)=>row.map((v,k)=>v.map((x,l)=>x-RR[j][k][l]))),max=Array(6).fill(0),where=Array(6).fill(0);
 for(let j=0;j<=nq;j++)for(let k=0;k<6;k++){const v=Math.sqrt(residual[j][k].reduce((s,x)=>s+x*x,0));if(v>max[k]){max[k]=v;where[k]=j*h;}}
 const baseline={max,where,turn:mean,quarterAngleError:mean*Math.PI/2+prim[nq],quarterEndX:endpoint[0],quarterEndYminusAxis:endpoint[1]-axisY};
 function direction(dH,dS,dsrr,daxisAnchor,daxisY,dtarget,stride=4){
  if(nq%stride)throw Error("Direction sample stride does not divide the actual quarter grid");
  const dj=[],omega=new Float64Array(N);
  for(let j=0;j<N;j++){
   const a=h*j;let dz=0,dzt=0,dztt=0,ds=0,dst=0,ds2=0;
   for(let k=0;k<Math.max(dH.length,dS.length,dsrr.length);k++){
    const f=2*k,c=Math.cos(f*a),sn=Math.sin(f*a),v=dH[k]||0,w=dS[k]||0;dz+=v*c;dzt-=f*v*sn;dztt-=f*f*v*c;ds+=w*c;dst-=f*w*sn;ds2+=(dsrr[k]||0)*c;
   }
   const [z,zt,ztt,s,st,s2,tau,L]=jo[j],dtau=dzt/r,p=ztt/r,dp=dztt/r,D=1-tau*tau,T=1+s*p/D;
   omega[j]=(ds*p+s*dp)/(D*L)+2*s*p*tau*dtau/(D*D*L)+T*(E*tau*dtau+s*ds)/(L**3);
   dj.push([dz,dzt,dztt,ds,dst,ds2,dtau,-(E*tau*dtau+s*ds)/L]);
  }
  const dmean=sum(omega)/N,dprim=lattice(N).antiderivative(omega.map(x=>x-dmean)),DF=[];
  for(let j=0;j<=nq;j++){
   const [z,zt,ztt,s,st,s2,tau,L]=jo[j],[dz,dzt,dztt,ds,dst,ds2,dtau,dL]=dj[j],{e,t,h0,D,Yr,Yt,B,aa,bb,cc}=aux[j],dphi=dmean*j*h+dprim[j],dh0=-tau*dtau/h0,dD=2*L*dL/E;
   const de=t.map(x=>x*dphi),dt=e.map(x=>-x*dphi);
   const dYr=e.map((v,k)=>(dL*v+L*de[k]-(ds*tau+s*dtau)*t[k]-s*tau*dt[k])/h0-Yr[k]*dh0/h0),dYt=t.map((v,k)=>r*(dh0*v+h0*dt[k]));
   const dXr=[...dYr,ds],dXt=[...dYt,dzt],dB=[...Yr.map((v,k)=>-((ds*v+s*dYr[k])/E+(dzt*Yt[k]+zt*dYt[k])/(r*r))/D-B[k]*dD/D),0];
   const daa=ds2-d/E*ds,dbb=dst-dzt/r,dcc=dztt+r*ds/E;
   DF.push([[0,0,dz],dXr,dXt,dXr.map((v,k)=>d*v/E+daa*B[k]+aa*dB[k]),dXt.map((v,k)=>v/r+dbb*B[k]+bb*dB[k]),dXr.map((v,k)=>-r*v/E+dcc*B[k]+cc*dB[k])]);
  }
  const end=integrate(DF,daxisAnchor),rows=[],angles=[],dmax=Array(6).fill(0);
  for(let j=0;j<=nq;j++){
   const ref=dtarget(j*h),row=DF[j].map((v,k)=>v.map((x,l)=>x-ref[k][l]));
   for(let k=0;k<6;k++)dmax[k]=Math.max(dmax[k],Math.hypot(...row[k]));
   if(j%stride===0){angles.push(j*h);rows.push(row);}
  }
  return {theta:angles,rows,max:dmax,quarterAngle:dmean*Math.PI/2+dprim[nq],quarterEndX:end[0],quarterEndYminusAxis:end[1]-daxisY};
 }
 return {baseline,residual,reference:RR,actual:F,direction};
}
module.exports={prepare};
