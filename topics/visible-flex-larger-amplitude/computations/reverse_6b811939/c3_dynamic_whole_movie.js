'use strict';
const B=require('./c3_dynamic_material'),P=require('./threefold_receiver_north'),C=require('./c3_cap_height_band'),D=require('./c3_active_cold'),S=require('./c3_polar_support'),A=require('./c3_dynamic_shoulder_case');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
function coefficients(t,mid,end,K,J){const dim=3+6*J,d=2+3*J,c=Math.cos(Math.PI*t),s=Math.sin(Math.PI*t),z=new Float64Array(K*dim);
 for(let i=0;i<K;i++)for(let j=0;j<dim;j++){const v=mid[i*dim+j];z[i*dim+j]=j<d?.5*(1-c)*end[i*d+j]+s*s*(v-.5*end[i*d+j]):s*v;}return z;}
function rate(t,mid,end,K,J){
 const d=2+3*J,n=3+6*J,c=Math.cos(Math.PI*t),s=Math.sin(Math.PI*t),z=new Float64Array(K*n);
 for(let i=0;i<K;i++)for(let j=0;j<n;j++){const v=mid[i*n+j];
 z[i*n+j]=j<d?1.5*s*end[i*d+j]+6*s*c*(v-.5*end[i*d+j]):3*c*v;}return z;}
function movie(get,read,o){
 const b=B.data(get,read,o,0),M=b.M,L=b.L,Q=o.Q,mid=get('mid-phase').z,end=get('end-phase').z,model=A.controls(L,A.options.k,A.options.j),a=b.angle.map(v=>model.angular(v)),po=C.input,cap=[],capNorm=[];
 let capC=0,capGram=0;for(const [p,cut,l,sg,H] of [[po.N,1.65,1,1,0],[po.S,.52,po.lambda,-1,po.H]]){
 const point=(x)=>[l*x[0],l*x[1],H+sg*l*x[2]],w=P.run({C:p[0],b0:p[1],S:cut,Q,steps:o.steps,cloud:true,meshRings:o.cloudRings});
 for(const r of w.cloud)for(const x of r)cap.push(point(x));capC=Math.max(capC,w.actualC/l);capGram=Math.max(capGram,w.actualGram);
 S.cap(p[0],p[1],cut,Q,o.steps,(x,n)=>{const nu=[n[0],n[1],sg*n[2]];capNorm.push([dot(point(x),nu),nu[2]]);});
 }
 const ids=new Set(Array.from({length:o.cloudRings+1},(_,i)=>M.rows.reduce((k,r,j)=>Math.abs(r.s-i*L/o.cloudRings)<Math.abs(M.rows[k].s-i*L/o.cloudRings)?j:k,0))),mark=get('true-chart').mark[0],rM=M.rows.reduce((k,r,j)=>Math.abs(r.s-mark)<Math.abs(M.rows[k].s-mark)?j:k,0);
 const mirrorShoulder=[0,0];for(let i=1;i<M.rows.length;i++){const a=M.rows[i-1],r=M.rows[i],ds=(r.s-a.s)/2;for(let j=0;j<2;j++){const k=j*Q/2;mirrorShoulder[j]+=ds*(Math.sqrt(a.e[k].I[0])+Math.sqrt(r.e[k].I[0]));}}
 const times=[];for(let l=0;l<=o.times;l++){const t=l/o.times,phi=Math.PI*t/3,z=coefficients(t,mid,end,A.options.k,A.options.j),vel=rate(t,mid,end,A.options.k,A.options.j),ca=Math.cos(phi),sa=Math.sin(phi);let shift=0;
 while(shift<Q&&Math.abs(3*shift/Q-t/2-Math.round(3*shift/Q-t/2))>1e-12)shift++;if(shift===Q)throw Error('increase angular grid for this full time mesh');
 const cc=Math.cos(shift*2*Math.PI/Q),ss=Math.sin(shift*2*Math.PI/Q),points=cap.map(u=>[ca*u[0]+sa*u[1],-sa*u[0]+ca*u[1],u[2]]),support=capNorm.slice();
 let strainRate=0,rateAt=null,gam=capGram,grms=0,Kerr=0,krms=0,Cmax=capC,volume=0,areaChange=0,at=[],last=null,mat=null;
 for(let i=0;i<M.rows.length;i++){const r=M.rows[i],rr=model.radial(r.s),P=[...Array(3)].map(()=>new Float64Array(model.d)),Dvel=[new Float64Array(model.d),new Float64Array(model.d)],cloud=ids.has(i),Xy=[];let vrow=0,arow=0;
 for(const [st,f,df,dd] of rr)for(let k=0;k<model.d;k++){P[0][k]+=f*z[st+k];P[1][k]+=df*z[st+k];P[2][k]+=dd*z[st+k];Dvel[0][k]+=f*vel[st+k];Dvel[1][k]+=df*vel[st+k];}
 for(let j=0;j<Q;j++){const k=(j+shift)%Q,ang=a[j],old=r.e[k].base,v=old.map(x=>x.slice()),off=[0,0,0],dsvel=[old[3][0]+old[0][1],old[3][1]-old[0][0],old[3][2]],dpvel=[old[4][0]+old[1][1],old[4][1]-old[1][0],old[4][2]];
 for(let h=0;h<model.d;h++){const b=ang[h],f=P[0][h],d=P[1][h],dd=P[2][h];for(let k=0;k<3;k++){
 dsvel[k]+=Dvel[1][h]*b[k];dpvel[k]+=Dvel[0][h]*b[k+3];off[k]+=f*b[k];v[0][k]+=d*b[k];v[1][k]+=f*b[3+k];v[2][k]+=dd*b[k];v[3][k]+=d*b[3+k];v[4][k]+=f*b[6+k];}}
 const cp=Math.cos(b.angle[j]),sp=Math.sin(b.angle[j]),u=r.y[k][0],pos=[cc*u[0]+ss*u[1]+cp*off[0]-sp*off[1],-ss*u[0]+cc*u[1]+sp*off[0]+cp*off[1],u[2]+off[2]];
 if(cloud)points.push(pos);if(i===rM&&(j===0||j===Q/2))Xy.push(pos);
 const [U,V,ss0,sq,qq]=v,c=cross(U,V),det=dot(c,c),sqrt=Math.sqrt(det),nu=c.map(x=>x/sqrt),E=dot(U,U),F=dot(U,V),G=dot(V,V),[e,p,g,det0]=r.e[j].I,K0=r.e[j].Kg;
 const de=E-e,df=F-p,dg=G-g,m=(de*g+dg*e-2*df*p)/(2*det0),del=Math.sqrt(Math.max(0,m*m-(de*dg-df*df)/det0)),err=Math.abs(m)+del,ell=dot(nu,ss0),mix=dot(nu,sq),hoop=dot(nu,qq),K=(ell*hoop-mix*mix)/det,H=(G*ell+E*hoop-2*F*mix)/(2*det),cv=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)),gg=(ell*hoop-mix*mix)/det0-K0;
 const et=2*dot(U,dsvel),gt=2*dot(V,dpvel),ft=dot(U,dpvel)+dot(V,dsvel),hm=(et*g+gt*e-2*ft*p)/(2*det0),rateNorm=Math.abs(hm)+Math.sqrt(Math.max(0,hm*hm-(et*gt-ft*ft)/det0));if(rateNorm>strainRate){strainRate=rateNorm;rateAt=[r.s,j,Q];}if(err>gam){gam=err;at=[r.s,j,Q];}Kerr=Math.max(Kerr,Math.abs(gg));grms+=2*(m*m+del*del)/Q;krms+=gg*gg/Q;Cmax=Math.max(Cmax,cv);
 const n=[cp*nu[0]-sp*nu[1],sp*nu[0]+cp*nu[1],nu[2]],h0=dot(pos,n);support.push([h0,n[2]]);vrow+=2*Math.PI*h0*sqrt/(3*Q);arow+=2*Math.PI*(sqrt-Math.sqrt(det0))/Q;
 }
 if(Xy.length)mat=Xy;if(last){const ds=(r.s-last[0])/2;volume+=ds*(vrow+last[1]);areaChange+=ds*(arow+last[2]);}last=[r.s,vrow,arow];}
 const box=D.diameter(points);times.push({t,shift,strainRate,rateAt,gram:gam,at,gramRms:Math.sqrt(grms/M.rows.length),gauss:Kerr,gaussRms:Math.sqrt(krms/M.rows.length),C:Cmax,D:box.D,CD:Cmax*box.D,material:mat,markStation:M.rows[rM].s,support:S.whole(support,Cmax,box.D),supportForD0:S.whole(support,Cmax,times[0]?.D||box.D),shoulderVolumeIntegral:volume,areaChange,cloud:points.length});
 }
 const D0=times[0].D,V0=times[0].shoulderVolumeIntegral;for(const a of times){a.volumeChange=a.shoulderVolumeIntegral-V0;a.CD0=a.C*D0;delete a.shoulderVolumeIntegral;}
 return {mirrorShoulder,mirrorTotal:mirrorShoulder.map(v=>v+1.65+.52*po.lambda),mirrorDifference:mirrorShoulder[0]-mirrorShoulder[1],grid:{Q,rings:M.rows.length,times:o.times+1,steps:o.steps},arcCheck:b.arcCheck,times};
}
module.exports={movie,coefficients};if(require.main===module){const fs=require('fs'),path=require('path'),dir=process.argv[2],o={...A.fine,cloudRings:80,times:8},get=n=>JSON.parse(fs.readFileSync(path.join(dir,n+'.json'),'utf8')),read=n=>fs.readFileSync(path.join(__dirname,n+'.js'),'utf8');console.log(JSON.stringify(movie(get,read,o)));}
