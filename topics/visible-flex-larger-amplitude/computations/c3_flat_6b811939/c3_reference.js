'use strict';
// All inputs are dimensionless material arclength; b is differentiated at b0=0.
function northLine(C=-.65,S=3,N=2000){
    const k=3, step=S/N;
    function rate(y){
        const [r,p,theta,beta,dtheta]=y, g=1/Math.sqrt(1-C*r*r);
        return [p,-(g**4)*r,g**3,r===0?0:beta*(3*g-p*(g*g+2))/r,g*g*r*beta,-Math.sin(theta)*dtheta,Math.cos(theta)*dtheta];
    }
    let y=[0,1,0,1,0,0,0];
    for(let i=0;i<N;i++){let a=rate(y),b=rate(y.map((x,j)=>x+step*a[j]/2)),c=rate(y.map((x,j)=>x+step*b[j]/2)),d=rate(y.map((x,j)=>x+step*c[j])); y=y.map((x,j)=>x+step*(a[j]+2*b[j]+2*c[j]+d[j])/6);}
    const [r,p,theta,beta,angle,radial,height]=y,sin=Math.sin(theta),u=-p*radial-sin*height,t=-radial/(k*r);
    return {r,pNorth:p,thetaNorth:theta,beta,dThetaNorth:angle,dRadius:radial,dHeightNorth:height,south:[u,t],southHeight:[-height,-angle],recovered:[(u-p*k*r*t)/sin,k*(-p*t+k*u/r)/sin]};
}

'use strict';
function smoothTail(options={}){
 const A=.0681,rA=.12,eps=options.eps??.001,ga=options.gamma??1,coef=options.coef??1,ye=options.yedge??Math.log1p(.025/(.12-A)),D=(rA-A)*Math.expm1(ye/ga);
 const yy=r=>ga*Math.log1p(D/(r-A));
 function geometry(y){const e=Math.exp(-y/ga),z=1-e,r=A+D*e/z,ry=-(D/ga)*e/(z*z),logW=Math.log(eps)-coef*y*y*(2+Math.sin(y)),logY=-coef*(2*y*(2+Math.sin(y))+y*y*Math.cos(y));return {r,ry,logW,logY};}
 function peak(j,n){let a=2*Math.PI*n+Math.PI,b=a+Math.PI;for(let i=0;i<60;i++){const x=(a+b)/2,g=geometry(x);if((2*j*j-1)*g.ry/g.r+g.logY>0)a=x;else b=x;}return (a+b)/2;}
 function transfer(j,a,b,start,t=1,h=.0002){const n=Math.max(1,Math.ceil(Math.abs(b-a)/h)),d=(b-a)/n;let v=start.slice(),logNorm=0;function mat(y){const g=geometry(y),u=g.ry/g.r;return [j*j*u,j*(1-j*j)*u,j*u,(1-j*j)*u-g.logY];}function mv(M,x,y){return [M[0]*x+M[1]*y,M[2]*x+M[3]*y];}
  let M=mat(a);for(let i=0;i<n;i++){const x=a+i*d,N=mat(x+d/2),P=mat(x+d),k1=mv(M,...v),k2=mv(N,v[0]+d*k1[0]/2,v[1]+d*k1[1]/2),k3=mv(N,v[0]+d*k2[0]/2,v[1]+d*k2[1]/2),k4=mv(P,v[0]+d*k3[0],v[1]+d*k3[1]);let u=v[0]+d*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6,w=v[1]+d*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6,l=Math.hypot(u,w);if(!Number.isFinite(l)||l===0)throw Error('tail projective overflow');v=[u/l,w/l];logNorm+=Math.log(l);M=P;}return {state:v,logNorm};}
 function model(j=3,n=5,size=900,h=.00025){
   const z=peak(j,n),rows=[],d=(ye-z)/size;let v=[1,0],log=0;for(let i=0;i<=size;i++){let y=z+i*d;if(i){const t=transfer(j,y-d,y,v,1,h);v=t.state;log+=t.logNorm;}rows.push([geometry(y),...v,log]);}
   let sens=0,curv=0,peakF=0;for(const [g,F,D,l] of rows){const amp=Math.exp(l-log),w=Math.exp(g.logW),p=1/Math.hypot(1,w),de=24*D*g.logY/g.ry*p/g.r,dn=-24*D/(p*g.r**2),dm=24*(3*D-F)/g.r**2;
     sens=Math.max(sens,amp*Math.max(Math.abs(de),Math.abs(dm),Math.abs(dn)));peakF=Math.max(peakF,amp*Math.max(Math.abs(F),3*Math.abs(w*D)));curv=Math.max(curv,Math.abs(w*g.logY/g.ry*p**3),Math.abs(w*p/g.r));}
   return {left:v,sens,polePeak:peakF,curv};}
 return {A,D,yy,geometry,peak,transfer,model};
}

'use strict';
function lerpStep(t){if(t<=0)return [0,0];if(t>=1)return [1,0];return [t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2];}
function integrate(f,a,b,ns,v,seen){const n=Math.max(2,ns),h=(b-a)/n;for(let j=0;j<n;j++){const x=a+j*h,A=f(x,v),B=f(x+h*.5,v.map((c,i)=>c+h*.5*A[i])),C=f(x+h*.5,v.map((c,i)=>c+h*.5*B[i])),D=f(x+h,v.map((c,i)=>c+h*C[i]));if(seen)seen(x,v);v=v.map((c,i)=>c+h*(A[i]+2*B[i]+2*C[i]+D[i])/6);}if(seen)seen(b,v);return v;}
function response(A,north,left,X,ns=24,trajectory=false){
 const k=3,d=24,L=-8,scale=X[0],ra=.12*scale,S=X[1],W=X.slice(2,6),th=[Math.atan(W[3]),X[6],X[7],Math.acos(-north.pNorth)];
 const le=(1+.65*north.r**2)**-1.5,dt=[0,(th[2]-th[0])*1.5,(th[3]-th[1])*1.5,le*S];
 function arc(t){let j=Math.max(0,Math.min(2,Math.floor(3*t))),u=3*t-j,h=u*u*(3-2*u),v=1-u,theta=(1-h)*th[j]+h*th[j+1]+(u*v*v*dt[j]-u*u*v*dt[j+1])/3,ell=(18*u*v*(th[j+1]-th[j])+v*(1-3*u)*dt[j]+u*(3*u-2)*dt[j+1])/S;return [theta,ell];}
 const dx=integrate((t,y)=>[S*Math.cos(arc(t)[0])],0,1,3*ns,[0])[0],rc=north.r-dx;
 if(!(ra>.06&&rc>ra+.16&&rc<1.95&&S>.4&&S<3.25&&Math.min(...W)>.0001&&Math.max(...W)<3&&Math.min(...th)>.04&&Math.max(...th)<3.03))return null;
 // Geometry only, differentiated and integrated on the same material s.
 let CC=0,nsens=0,esens=0,msens=0,fpeak=0,zmax=0,rmax=0,snap=[],path=[];
 function obs(r,p,b,ell,n,f,B,z,t){
    CC=Math.max(CC,Math.abs(n),Math.abs(ell)); rmax=Math.max(rmax,r);fpeak=Math.max(fpeak,Math.abs(f),3*Math.abs(B));
    const dn=-d*B/(r*r*b), de=d*ell*B/(r*b*b), dm=d*(k*p*B/b-f)/(r*r);nsens=Math.max(nsens,Math.abs(dn));esens=Math.max(esens,Math.abs(de));msens=Math.max(msens,Math.abs(dm));zmax=Math.max(zmax,z);path.push({r,z,p,b,ell,n,f,B,dn,de,dm,t,s:arguments[9]});
 }
 const rp=[ra,ra+.30*(rc-ra),ra+.57*(rc-ra),ra+.79*(rc-ra),rc],wstart=A.geometry(A.yy(.12)),whead=Math.exp(wstart.logW);
 function w(r,j){const h=rp[j+1]-rp[j],t=(r-rp[j])/h,[b,db]=lerpStep(t);let v=j?W[j-1]:whead,dv=0;if(j===0){const g=A.geometry(A.yy(r/scale));v=Math.exp(g.logW);dv=v*g.logY/(g.ry*scale);}return [(1-b)*v+b*W[j],(1-b)*dv+(W[j]-v)*db/h];}
 let c=[...left,0,0];for(let j=0;j<4;j++){
    const fw=(r,y)=>{const [v,vp]=w(r,j);return [(9*y[0]-24*y[1])/r,3*y[0]/r+(-8/r-vp/v)*y[1],v,Math.hypot(1,v)];};
    c=integrate(fw,rp[j],rp[j+1],ns,c,(r,y)=>{const [v,vp]=w(r,j),p=1/Math.hypot(1,v);obs(r,p,v*p,vp*p**3,v*p/r,y[0],y[1]*v,y[2],r,y[3]);});}
 let t=[rc,c[0],c[1]*W[3],c[2],c[3]];
 const arate=(x,y)=>{const [th,ell]=arc(x),p=Math.cos(th),b=Math.sin(th),Bs=(L*p*y[2]+k*b*y[1])/y[0];return [S*p,S*k*p*Bs/b,S*Bs,S*b,S];};
 for(let j=0;j<3;j++)t=integrate(arate,j/3,(j+1)/3,ns,t,(x,y)=>{const [th,ell]=arc(x),p=Math.cos(th),b=Math.sin(th);obs(y[0],p,b,ell,b/y[0],y[1],y[2],y[3],x,y[4]);});
 const f=t[1],B=t[2],F=-north.dHeightNorth,V=-north.dRadius/k,det=(f*V-B*F)/(Math.hypot(f,B)*Math.hypot(F,V));
 const fac=(f*F+B*V)/(f*f+B*B),match=Math.abs(det),sens=Math.max(nsens,esens,msens)*Math.abs(fac),peak=fpeak*Math.abs(fac),height=t[3]+2.22837504404552,Dmin=Math.max(height,2*rmax),score=Math.log1p(sens/12)+Math.log1p(peak/5)+8*Math.abs(det)+5*Math.max(0,CC-2.46)+5*Math.max(0,Dmin-3.95);
 let Cpert=[0,0,0],ab=[.025,.05,.1],rBound=0;for(const y of path){for(let i=0;i<3;i++){const h=ab[i]*fac;for(let j=0;j<=4;j++){const u=(j-2)*.5,l=y.ell+h*y.de*u,n=y.n+h*y.dn*u,m=h*y.dm*Math.sqrt(1-u*u),cost=Math.abs((l+n)/2)+Math.hypot((l-n)/2,m);Cpert[i]=Math.max(Cpert[i],cost);}}rBound=Math.max(rBound,1.73205*(y.r+.3*Math.abs(fac*y.B)));}
 return {score,det,Cpert,rBound,sens,nsens:nsens*Math.abs(fac),esens:esens*Math.abs(fac),msens:msens*Math.abs(fac),peak,fac,CC,Dmin,rc,height,rmax,fin:[f,B],...(trajectory?{path}:{})};
}

'use strict';
function fullReference(A,north,E,X,J,count,ns=400){
 const k=3,scale=X[0],ye=A.yy(.12),yp=A.peak(k,5),a=scale*A.A,raw=[];let y=yp,v=[1,0],log=0;
 for(let i=0;i<=count;i++){const q=yp+(ye-yp)*i/count,gr=A.geometry(q),w=Math.exp(gr.logW),r=scale*gr.r,cr=1/Math.hypot(1,w),b=w*cr;if(i){const d=A.transfer(k,y,q,v,1,.00012);log+=d.logNorm;v=d.state;y=q;}
 raw.push({r,w,ell:w*gr.logY/(gr.ry*scale)*cr**3,n:b/r,p:cr,b,v:v.slice(),log,ly:gr.logY/(gr.ry*scale)});}
 const line=raw[raw.length-1],response=E(A,north,line.v,X,ns,true),fac=response.fac;
 let s=0,z=0,rr=a,wp=0;const path=[{r:a,s:0,z:0,p:1,b:0,n:0,ell:0,f:0,B:0,dn:0,dm:0,de:0,angle:0}];
 for(const y of raw){const amp=fac*Math.exp(y.log-line.log),F=amp*y.v[0],D=amp*y.v[1],B=y.w*D,r=y.r;const dr=r-rr;s+=dr*(Math.hypot(1,wp)+Math.hypot(1,y.w))/2;z+=dr*(wp+y.w)/2;const dn=-24*D/(r*r*y.p),de=24*D*y.ly*y.p/r,dm=24*(3*D-F)/r**2,angle=3*(-8*D+3*F)/r;path.push({s,z,r,p:y.p,b:y.b,n:y.n,ell:y.ell,f:F,B,dn,de,dm,angle});rr=r;wp=y.w;}
 let tailC=Math.max(...path.map(y=>Math.max(Math.abs(y.ell),Math.abs(y.n)))),tailSens=Math.max(...path.map(y=>Math.max(Math.abs(y.dn),Math.abs(y.dm),Math.abs(y.de))));
 for(const y of response.path){const F=y.f*fac,B=y.B*fac;path.push({...y,s:s+y.s,z:z+y.z,f:F,B,dn:y.dn*fac,de:y.de*fac,dm:y.dm*fac,angle:3*(-8*y.p*B/y.b+3*F)/y.r});}
 let last=-1,pos=[];for(const y of path)if(y.s>last+Math.max(2e-14,1e-13*y.s)){pos.push(y);last=y.s;}
 const end=pos[pos.length-1],R=3*J+2;
 function state(y){const q=Array(R+7).fill(0),l=q.slice();q[0]=(y.ell+y.n)/2;q[J+1]=y.n;q.splice(R,7,y.r,y.p,Math.atan2(y.b,y.p),Math.atan2(y.b,y.p),y.r,y.r,0);
 l[1]=(y.de+y.dn)/2;l[J+2]=y.dn;l[2*J+2]=y.dm;l.splice(R,7,0,0,y.angle,-y.angle,-k*y.B,k*y.B,2*y.f);return [q,l];}
 const b=pos.map(state);
 return {geometry:{score:response.score,det:response.det,X,tailC,tailSens,peak:response.peak,sens:response.sens,end:[end.f,end.B,end.angle],fac},doc:{states:b.map(z=>z[0]),jacobi:b.map(z=>z[1]),station:pos.map(z=>z.s/end.s),J,nr:b.length-1,S:end.s,shape:[0,0],R:a,ax:.87,ay:.87,poleCore:0,poleCoreB:0,n:[1/Math.sqrt(1+.65*north.r**2),0],m:[0],ell:[(1+.65*north.r**2)**-1.5,0],axis:{theta:[north.thetaNorth,north.thetaNorth],height:[2.22837504404552,2.22837504404552],radius:[north.r,north.r]},params:[-.65,0,3],fundamental:3}};
}

'use strict';
const fs=require('fs');
const X=[0.578647478613675,1.4065741628059638,0.057031941308854965,0.005185070005689928,0.5347533483016603,1.1035653416275062,1.3671349040788874,2.2863462171353497], w={"gamma":8,"coef":0.08,"yedge":3.5,"eps":0.003};
const J=Number(process.argv[3]||6),tailStations=Number(process.argv[4]||1200),exteriorStations=Number(process.argv[5]||720);
const A=smoothTail(w),N=northLine(-.65,3,2400),z=fullReference(A,N,response,X,J,tailStations,exteriorStations);
fs.writeFileSync(process.argv[2],JSON.stringify(z.doc));console.log(JSON.stringify(z.geometry));
