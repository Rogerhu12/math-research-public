'use strict';
const {FFT}=require('../r389_receiver_core');
const T=2*Math.PI, dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const septic=(v,d,u,w,i,j,h)=>{const a=v[i],b=h*d[i],c=h*h*u[i]/2,l=h**3*w[i]/6,A=v[j]-a-b-c-l,B=h*d[j]-b-2*c-3*l,C=h*h*u[j]-2*c-6*l,D=h**3*w[j]-6*l;return [a,b,c,l,35*A-15*B+2.5*C-D/6,-84*A+39*B-7*C+D/2,70*A-34*B+6.5*C-D/2,-20*A+10*B-2*C+D/6];};
function rim(pre,trace){
 const rows=trace(pre).rows,Q=rows.length,fft=new FFT(Q),qstep=T/Q;
 const base=rows.map((z,i)=>{const {N,t,b,X,Btt:a,Btb:k,Bbb:c}=z,phi=(Math.atan2(N[1],N[0])+T)%T,th=Math.acos(N[2]),si=Math.sin(th),co=N[2],ct=Math.cos(phi),st=Math.sin(phi),E=[co*ct,co*st,-si],P=[-st,ct,0],y=dot(E,t),w=dot(E,b),yp=dot(P,t),wp=dot(P,b);const g2=(u,v,x,z)=>a*u*x+k*(u*z+v*x)+c*v*z;
 const B11=g2(y,w,y,w),B12=g2(y,w,yp,wp),B22=g2(yp,wp,yp,wp),zeta=Math.hypot(pre.field.m[i],pre.field.n[i]),phiQ=pre.tip.r*zeta*yp/si,thP=si*y/yp;
 return {phi,th,thP,phiQ,h:z.h,hr:dot(X,E),hp:dot(X,P),hrr:B11-z.h,B12,B22,Bbb:c,tu:-zeta*w/pre.tip.K};});
 for(let i=1;i<Q;i++)while(base[i].phi-base[i-1].phi< -1e-11)base[i].phi+=T;
 const deriv=ar=>{const x=fft.op(ar,1);return x.map((v,j)=>v/base[j].phiQ);};
 const specs=['th','h','hr','hrr','Bbb','tu'],sets={};for(const k of specs){const val=base.map(x=>x[k]);let d=deriv(val);
 if(k==='th')d=base.map(x=>x.thP);if(k==='h')d=base.map(x=>x.hr*x.thP+Math.sin(x.th)*x.hp);
 if(k==='hr')d=base.map(x=>x.hrr*x.thP+Math.sin(x.th)*x.B12+Math.cos(x.th)*x.hp);
 let dd=deriv(d);if(k==='h'){const ddth=deriv(base.map(x=>x.thP));dd=base.map((x,i)=>x.hrr*x.thP**2+2*x.thP*Math.sin(x.th)*x.B12+Math.sin(x.th)**2*(x.B22-x.h)+x.hr*(ddth[i]-Math.sin(x.th)*Math.cos(x.th))+2*x.thP*Math.cos(x.th)*x.hp);}
 sets[k]=[val,d,dd,deriv(dd)];}
 function at(i,fraction=0){const j=(i+1)%Q,dist=(j?base[j].phi:base[0].phi+T)-base[i].phi,t=fraction,res={};
 for(const k of specs){const co=septic(...sets[k],i,j,dist);let y=0,p=0,s=0;for(let m=7;m>=0;m--){s=s*t+2*p;p=p*t+y;y=y*t+co[m];}res[k]=[y,0,p/dist,0,0,s/(dist*dist)];}
 res.phi=base[i].phi+t*dist;return res;}return {Q,at};}
const j=x=>Array.isArray(x)?x:[x,0,0,0,0,0],ad=(x,y)=>j(x).map((a,i)=>a+j(y)[i]),sc=(x,l)=>j(x).map(a=>a*l);
function mu(x,y){x=j(x);y=j(y);return [x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+x[0]*y[2],x[3]*y[0]+2*x[1]*y[1]+x[0]*y[3],x[4]*y[0]+x[1]*y[2]+x[2]*y[1]+x[0]*y[4],x[5]*y[0]+2*x[2]*y[2]+x[0]*y[5]];}
function fn(x,f,d,dd){x=j(x);const a=f(x[0]),b=d(x[0]),c=dd(x[0]);return [a,b*x[1],b*x[2],b*x[3]+c*x[1]**2,b*x[4]+c*x[1]*x[2],b*x[5]+c*x[2]**2];}
const sub=(x,y)=>ad(x,sc(y,-1)),inv=x=>fn(x,y=>1/y,y=>-1/(y*y),y=>2/y**3),exp=x=>fn(x,Math.exp,Math.exp,Math.exp),cos=x=>fn(x,Math.cos,y=>-Math.sin(y),y=>-Math.cos(y)),sin=x=>fn(x,Math.sin,Math.cos,y=>-Math.sin(y));
const H0=x=>mu(mu(mu(x,x),mu(x,x)),ad(35,mu(x,ad(-84,mu(x,ad(70,sc(x,-20))))))), H1=x=>mu(mu(mu(x,x),mu(x,x)),ad(-15,mu(x,ad(39,mu(x,ad(-34,sc(x,10)))))));
function evaluate(e,theta,options={}){const R=options.radius??.9,Z=options.pole??1.28,core=options.core??.24,length=options.length??1.62,layer=options.layer??.030,A=[theta,1,0,0,0,0],base=j(ad(R,sc(cos(A),Z-R))),tb=sc(A,options.polarRadius||R),B=e.th;
 if(e.seed)return seedField(e,theta,options,A,tb);if(theta<=core)return {h:base,t:tb};
 const d=ad(B,-core),x=mu(ad(A,-core),inv(d)),x2=mu(x,x),x3=mu(x2,x),l0=H0(x),l1=H1(x);
 const de=mu(layer,inv(ad(1,e.Bbb))),at=e.hrr,bc=ad(R,sc(cos(B),Z-R)),bd=sc(sin(B),R-Z),bdd=sc(cos(B),R-Z),amp=sub(at,bdd);
 const ex=exp(mu(sub(A,B),inv(de))),de2=mu(de,de),e0=sub(sub(e.h,bc),mu(de2,amp)),e1=sub(sub(e.hr,bd),mu(de,amp));
 const h=ad(base,ad(mu(l0,ad(e0,mu(ex,mu(de2,amp)))),mu(l1,mu(d,e1))));
 const slope=sub(e.tu,R),tv=mu(de,slope),t=ad(tb,mu(l0,ad(sub(sub(length,sc(B,R)),tv),mu(tv,ex))));
 return {h,t};}
function seedField(e,theta,o,A,tb){const length=o.length??1.63,R=o.polarRadius||o.radius||.62,base=e.seed(theta,e.phi),width=o.strip??.30,B=e.th,delta=mu(o.layer??.01,inv(ad(1,e.Bbb))),x=ad(1,sc(sub(A,B),1/width));
 // The polar clock has a smooth round core and receives both prescribed rim initial values.
 const from=o.core??.14,sp=ad(B,-from),xt=mu(ad(A,-from),inv(sp));let t=tb;
 if(theta>from){const xt2=mu(xt,xt),l=H0(xt),vel=sub(e.tu,R),v=mu(vel,delta),ex=exp(mu(sub(A,B),inv(delta)));t=ad(tb,mu(l,ad(sub(sub(length,sc(B,R)),v),mu(v,ex))));}
 if(x[0]<=0)return {h:base,t};
 const l0=H0(x),ex=exp(mu(sub(A,B),inv(delta)));
 if(o.derivativeLayer){const width2=o.derivativeLayer;
   const scale2=mu(mu(delta,delta),mu(sub(e.c2,sc(e.c1,1/width2)),inv(sub(1,sc(delta,1/width2)))));
   const scale1=sc(sub(e.c1,mu(scale2,inv(delta))),width2),ex1=exp(sc(sub(A,B),1/width2));
   return {h:ad(base,mu(l0,ad(e.c0,ad(mu(scale2,ad(ex,-1)),mu(scale1,ad(ex1,-1)))))),t};}
 const l1=H1(x),amp=mu(mu(delta,delta),e.c2),slope=sub(e.c1,mu(delta,e.c2));
 return {h:ad(base,ad(mu(l0,ad(e.c0,mu(amp,ad(ex,-1)))),mu(l1,sc(slope,width)))),t};}
function obs(e,theta,o){const {h,t}=evaluate(e,theta,o),sn=Math.sin(theta),cs=Math.cos(theta),a=h[0]+h[3],b=(h[4]-cs*h[2]/sn)/sn,c=h[0]+h[5]/(sn*sn)+cs*h[1]/sn,D=a*c-b*b,rmin=(a+c)/2-Math.hypot((a-c)/2,b),p=t[1],u=t[2]/sn;return {rmin,D,B:[a,b,c],K:1/D,eik:Math.hypot(c*p-b*u,-b*p+a*u)/Math.abs(D)-1,t:t[0],td:p,h:h[0],rad:Math.hypot(h[0],h[1],h[2]/sn),X:[h[0]*sn+h[1]*cs,h[2]/sn,h[0]*cs-h[1]*sn]};}
function audit(ring,o={},nr=72,nq=64,offset=0){let minR=[Infinity],maxC=0,minT=Infinity,maxT=0,maxE=0,minH=Infinity,R=0,neg=0,count=0,maxD=0,matched=Array.from({length:29},()=>[Infinity,-Infinity]);for(let j=0;j<nq;j++){const v=(j+offset)*ring.Q/nq,i=Math.floor(v)%ring.Q,e=ring.at(i,v-Math.floor(v)),B=e.th[0],de=(o.layer??.03)/(1+e.Bbb[0]);let prev=null;const sc=[...Array.from({length:nr+1},(_,k)=>B*(k+.001)/(nr+.001)),...[.05,.2,.5,1,2,4,8,16,32].map(s=>B-s*de)].sort((a,b)=>a-b);for(const theta of sc){const z=obs(e,theta,o);if(z.rmin<minR[0])minR=[z.rmin,theta,e.phi];if(z.rmin<=0)neg++;else maxC=Math.max(maxC,1/z.rmin);count++;minT=Math.min(minT,z.td);maxT=Math.max(maxT,z.td);minH=Math.min(minH,z.h);maxE=Math.max(maxE,Math.abs(z.eik));R=Math.max(R,z.rad);
 if(prev&&prev.t<z.t)for(let k=1;k<28;k++){const tt=(o.length??1.62)*k/28;if(prev.t<tt&&tt<=z.t){const y=(tt-prev.t)/(z.t-prev.t),K=(1-y)*prev.K+y*z.K;matched[k][0]=Math.min(matched[k][0],K);matched[k][1]=Math.max(matched[k][1],K);}}prev=z;}}
 for(let k=1;k<28;k++)if(matched[k][0]<Infinity)maxD=Math.max(maxD,matched[k][1]-matched[k][0]);return {minR,maxC,minT,maxT,eikSup:maxE,support:minH,twiceRadius:2*R,negative:neg,total:count,clockKSpread:maxD};}
module.exports={rim,evaluate,obs,audit};
function axisMeters(ring,o,N=512){const z=[];for(const j of [0,ring.Q/4]){const e=ring.at(j),B=e.th[0],h0=obs(e,.0001,o),end=obs(e,B,o),n=Math.ceil(N/2)*2;let S=0;for(let i=0;i<=n;i++){const th=B*i/n;S+=(i===0||i===n?1:i%2?4:2)*evaluate(e,th,o).h[0];}const d0=evaluate(e,0,o).h[1],d1=evaluate(e,B,o).h[1];z.push({theta:B,phi:e.phi,length:d1-d0+S*B/(3*n),Kbound:end.K,eikAtRim:end.eik,tipH:h0.h});}return z;}
module.exports.axisMeters=axisMeters;

function profiles(ring,o,N=256,count=16){
 const axes=[];for(const index of [0,ring.Q/4]){const e=ring.at(index),end=e.th[0],w=q=>evaluate(e,q,o), h=q=>w(q).h[0];const quad=(a,b,f0=h(a),fm=h((a+b)/2),f1=h(b),level=0)=>{const c=(a+b)/2,d=(a+c)/2,e=(c+b)/2,fd=h(d),fe=h(e),one=(b-a)*(f0+4*fm+f1)/6,two=(b-a)*(f0+4*fd+2*fm+4*fe+f1)/12;if(level>=18||Math.abs(two-one)<2e-13*(b-a))return two+(two-one)/15;return quad(a,c,f0,fd,fm,level+1)+quad(c,b,fm,fe,f1,level+1);};
 const theta=Array.from({length:N+1},(_,j)=>j*end/N),cum=[0],t=[0],d0=w(0).h[1];for(let i=0;i<N;i++){cum.push(cum[i]+quad(theta[i],theta[i+1]));t.push(cum[i+1]+w(theta[i+1]).h[1]-d0);}
 const length=t.at(-1),levels=[];for(let k=1;k<count;k++){const s=length*k/count;let i=0;while(i<N-1&&t[i+1]<s)i++;let a=theta[i],b=theta[i+1];for(let j=0;j<38;j++){const c=(a+b)/2,v=cum[i]+quad(theta[i],c)+w(c).h[1]-d0;if(v<s)a=c;else b=c;}const z=obs(e,(a+b)/2,o);levels.push([k/count,(a+b)/2,z.K,z.rmin]);}axes.push({length,levels,monotone:t.slice(1).every((v,i)=>v>t[i])});}return axes;
}
module.exports.profiles=profiles;

function weighted(ring,o,nr=104,nq=168,offset=.245,emit=null){
 const q1=[.73291,1.86392,.40317];let lo=[Infinity],p=[Infinity],R=0,total=0,minRadius=Infinity;
 for(let j=0;j<nq;j++){const q=(j+offset)*ring.Q/nq,i=Math.floor(q)%ring.Q,e=ring.at(i,q-Math.floor(q)),b=e.th[0],de=(o.layer??.03)/(1+e.Bbb[0]),c=Math.cos(e.phi),s=Math.sin(e.phi),grid=[...Array.from({length:nr+1},(_,k)=>b*(k+.0001)/(nr+.0001)),...[.05,.2,.5,1,2,4,8,16,32,64,128,256,512,1024].map(u=>b-u*de)].filter(u=>u>0);
 for(const u of grid){const z=obs(e,u,o),n=[Math.sin(u)*c,Math.sin(u)*s,Math.cos(u)],X=[z.X[0]*c-z.X[1]*s,z.X[0]*s+z.X[1]*c,z.X[2]],D=n.map((v,i)=>v*v),Z=n.map((v,i)=>v*X[i]),ratio=q1.reduce((v,a,i)=>v+a*Z[i],0)/q1.reduce((v,a,i)=>v+a*D[i],0);if(ratio<lo[0])lo=[ratio,u,e.phi];if(z.h<p[0])p=[z.h,u,e.phi];R=Math.max(R,z.rad);minRadius=Math.min(minRadius,z.rmin);if(emit)emit(D,Z);total++;}}
 return {total,priorWeighted:lo,minH:p,minRadius,twiceRadius:2*R};}
module.exports.weighted=weighted;
