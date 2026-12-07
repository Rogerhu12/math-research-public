'use strict';
const {FFT}=require('./r389_receiver_core'),{assemble}=require('./quadfast');
function jets(z,q,e,dir){const co=Math.cos(3*q),si=Math.sin(3*q),c=Math.cos(6*q),s=Math.sin(6*q),b=e*e;
 return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([i,j])=>{
 const u=[z.r,z.p,-z.w*z.k][i],zz=[z.z,z.w,z.p*z.k][i],B=[z.B,z.bs,z.bss][i],f=[z.f,z.fs,z.fss][i],[A,D,h]=z.Q[i];
 const R=u-3*e*B*co+b*A*c,T=e*B*si+b*D*s,Z=zz+e*f*co+b*h*c;
 if(j===0)return [R,T,dir*Z];
 const dR=9*e*B*si-6*b*A*s,dT=3*e*B*co+6*b*D*c;
 if(j===1)return [dR-T,dT+R,dir*(-3*e*f*si-6*b*h*s)];
 return [27*e*B*co-36*b*A*c-2*dT-R,-9*e*B*si-36*b*D*s+2*dR-T,dir*(-9*e*f*co-36*b*h*c)];});}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function audit(w,e,Q,cloud=false){const fs=new FFT(Q),off=w.H/2,max=(...xs)=>Math.max(...xs),sq=Math.sqrt,m=[],seams=[],pts=[],bounds=[0,0],rad=[0,0],H=w.H;let maxC=0,G=0,ga=0,sup=1e10,RR=0;
 w.ps.forEach((rows,k)=>{let C=0,arc=0,gram=0,rowsMax=Array(3).fill(0),peak=[];
 rows.forEach((z,idx)=>{if(z.r<1e-10){C=max(C,Math.abs(z.k));return;}
 const I=[];let Em=0,Gm=0,R=0,Rs=0,aa=0;
 for(let i=0;i<Q;i++){
 const q=(2*Math.PI*i/Q)/3,[X,S,T,L,M,D]=jets(z,q,e,k===0?1:-1),E=dot(S,S),F=dot(S,T),g=dot(T,T),det=E*g-F*F,n=cross(S,T).map(x=>x/sq(det)),l=dot(n,L),mn=dot(n,M),nn=dot(n,D),h=(g*l-2*F*mn+E*nn)/(2*det),cc=Math.abs(h)+sq(max(0,h*h-(l*nn-mn*mn)/det)),a=det/g,speed=sq(g),dv=dot(T,M)/speed;
 X[2]+=(k?H:0);RR=max(RR,Math.hypot(X[0],X[1],X[2]-off));sup=Math.min(sup,(n[0]*X[0]+n[1]*X[1]+n[2]*(X[2]-off))*(k?1:-1));
 if(cloud&&idx%Math.max(1,Math.floor(w.N/24))===0)for(let j=0;j<3;j++){let a=q+j*2*Math.PI/3;pts.push([Math.cos(a)*X[0]-Math.sin(a)*X[1],Math.sin(a)*X[0]+Math.cos(a)*X[1],X[2]]);}
 if(cc>C){C=cc;peak=[idx,q];}Em+=E/Q;Gm+=g/Q;R+=speed/Q;Rs+=dv/Q;aa+=a*speed/Q;I.push({E,F,g,a,speed,dv});}
 aa/=R;const t=fs.op(I.map(x=>(x.dv/R-x.speed*Rs/(R*R))/3),-1);for(let i=0;i<Q;i++){const x=I[i],M=(x.F/(R*x.speed)-t[i]+t[0])*R/sq(aa),a=x.a/aa-1+M*M,gg=x.g/Gm-1,ee=x.E/Em-1,ff=x.F/sq(Em*Gm);arc=max(arc,Math.abs(a/2)+Math.hypot(a/2,M));gram=max(gram,Math.abs((ee+gg)/2)+Math.hypot((ee-gg)/2,ff));rowsMax=rowsMax.map((v,j)=>max(v,Math.abs([ee,ff,gg][j])));}});
 m.push({C,gram,arc,rowsMax,peak});maxC=max(maxC,C);G=max(G,gram);ga=max(ga,arc);});
 for(const [i,j]of [[0,-1],[2,0]]){const n=w.ps[i].at(-1),s=w.ps[1].at(j),er=Array(6).fill(0);for(let k=0;k<Q;k++){const q=2*Math.PI*k/Q,ns=jets(n,q,e,i? -1:1),ss=jets(s,q,e,-1);if(!i)ss[0][2]+=H;for(let l=0;l<6;l++){const sign=(!i&&(l===1||l===4))?-1:1;er[l]=max(er[l],Math.hypot(...ns[l].map((v,d)=>v-sign*ss[l][d])));}}seams.push(er);}
 const z=w.ps[0].at(-1),a=jets(z,0,e,1)[0],b=jets(z,Math.PI/3,e,1)[0],dist=Math.hypot(a[0]-b[0],a[2]-b[2]),mark=a[0]*b[0]>=(a[2]-b[2])**2/2&&Math.SQRT2*Math.abs((a[2]+b[2])/2)>2*dist?dist:Math.abs(a[0]-b[0]);if(cloud)pts.push([0,0,0],[0,0,H]);
 return {e,H,mark,C:maxC,G,arc:ga,centered2R:2*RR,sup,seams,m,...(cloud?{pts}:{})};}
module.exports={jets,audit};if(require.main===module){const o=JSON.parse(process.argv[2]||'{}'),w=assemble(o);console.log(JSON.stringify({etaN:w.etaN,etaS:w.etaS,det:w.det,results:(o.es||[.005,.01,.02,.04,.08,.15]).map(e=>audit(w,e,o.Q||128))}));}
