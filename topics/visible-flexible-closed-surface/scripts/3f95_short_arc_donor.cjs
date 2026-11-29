/* Whole periodic R341-type donor reconstruction. The arc input defines
 * material curvature, not an interpolated projected terminal ring. Radial
 * frame transport and its physical angular primitives share every slice.
 */
"use strict";
const U=Math.PI/3,k=.63,A=.9029504732703;
function S(x){return x<=0?0:x>=1?1:x**3*(10+x*(-15+6*x))}
function gridMoment(fn,cuts){
 const node=[.09501250983763744,.2816035507792589,.4580167776572274,.6178762444026438,.755404408355003,.8656312023878318,.9445750230732326,.9894009349916499];
 const weight=[.1894506104550685,.1826034150449236,.16915651939500254,.14959598881657673,.12462897125553387,.09515851168249278,.06225352393864789,.027152459411754095];
 let z=0,w=0;for(let i=1;i<cuts.length;i++){let mid=(cuts[i-1]+cuts[i])/2,h=(cuts[i]-cuts[i-1])/2;
  for(let j=0;j<8;j++)for(let sign of [-1,1]){let v=mid+h*sign*node[j],b=h*weight[j]*fn(v);z+=b;w+=b*(Math.sin(v)+Math.cos(v)/Math.tan(U))}}
 return [z,w]
}
function source(name){
 const arc=name==="arc",wide=name==="wide"||arc;
 if(!wide&&name!=="old")throw Error("use old or wide");
 const v=wide?.562:.585,w=wide?.055:.008,be=wide?.035:.015,
   hi=wide?.790:.765,cl=wide?.880:.900,cw=wide?.080:.030;
 const cuts=[0,v,v+w,v+w+be,.75,hi,cl,cl+cw,U],
   root=t=>.16+(1/k-.16)*(1-S((t-v)/w)),
   B=t=>S((t-v-w)/be)*(1-S((t-.75)/(hi-.75))),C=t=>S((t-cl)/cw);
 const b0=gridMoment(root,cuts),bp=gridMoment(B,cuts),cp=gridMoment(C,cuts),det=bp[0]*cp[1]-bp[1]*cp[0];
 const x=U-b0[0],y=A-b0[1],b=(x*cp[1]-y*cp[0])/det,c=(y*bp[0]-x*bp[1])/det;
 function rad(t){return root(t)+b*B(t)+c*C(t)}
 const eps=arc?.0001:(wide?.0004:.01),a=.4,h=wide?.018:.006,e=.781,
   f0=1+eps*a**4,p0=4*eps*a**3,s0=12*eps*a*a,j=(1.44-s0)/h,
   f1=f0+p0*h+s0*h*h/2+j*h**3/6,p1=p0+s0*h+j*h*h/2,mu=Math.sqrt(1.44/f1);
 function profile(s){if(s<=a){let f=1+eps*s**4;return [f,4*eps*s**3/f,12*eps*s*s/f]}
   let t=s-a;if(t<=h){let f=f0+p0*t+s0*t*t/2+j*t**3/6;return [f,(p0+s0*t+j*t*t/2)/f,(s0+j*t)/f]}
   t=mu*(t-h);let f=f1*Math.cosh(t)+p1*Math.sinh(t)/mu;
   return [f,(f1*mu*Math.sinh(t)+p1*Math.cosh(t))/f,mu*mu]}
 if(arc){
   const u0=.89;
   function C4(t){return t<=0?0:t>=1?1:t**5*(126+t*(-420+t*(540+t*(-315+70*t))))}
   function anti(x,w){let t=(x-u0)/w;return t<=0?0:t>=1?x-u0-w/2:w*t**6*(21+t*(-60+t*(67.5+t*(-35+7*t))))}
   const amp=w=>(1-k)*U/anti(U,w);
   function wt(w){const cc=amp(w);return gridMoment(u=>Math.cos(U-(k*u+cc*anti(u,w)))/Math.sin(U),[0,u0,u0+w,U])[0]}
   let L=.03,R=.09,fL=wt(L)-A;
   if(fL*(wt(R)-A)>=0)throw Error("arc moment bracket");
   for(let i=0;i<50;i++){let m=(L+R)/2;if((wt(m)-A)*fL>0)L=m;else R=m}
   const aw=(L+R)/2,ap=amp(aw),alpha=u=>k*u+ap*anti(u,aw),kappa=u=>k+ap*C4((u-u0)/aw);
   return {arc,u0,aw,ap,alpha,kappa,eps,h,end:e,profile,b:aw,c:ap}
 }
 return {v,w,b,c,det,eps,h,end:e,rad,profile,cuts}
}
function fft(x,y,inverse){
 const n=x.length;
 for(let i=1,j=0;i<n;i++){let k=n>>1;while(j&k){j^=k;k>>=1}j^=k;
 if(i<j){[x[i],x[j]]=[x[j],x[i]];[y[i],y[j]]=[y[j],y[i]]}}
 for(let s=2;s<=n;s*=2){const w=(inverse?2:-2)*Math.PI/s,co=Math.cos(w),si=Math.sin(w);
  for(let i=0;i<n;i+=s){let c=1,d=0;for(let j=i;j<i+s/2;j++){const m=j+s/2,
   a=c*x[m]-d*y[m],b=c*y[m]+d*x[m],c1=c*co-d*si;
   x[m]=x[j]-a;y[m]=y[j]-b;x[j]+=a;y[j]+=b;d=c*si+d*co;c=c1}}}
 if(inverse)for(let i=0;i<n;i++){x[i]/=n;y[i]/=n}
}
function inlet(src,n){
 if(src.arc){
   const out=new Float64Array(n*8),du=2*U/n;let x=A,y=0;
   for(let j=0;j<=n/2;j++){const u=j*du,v=src.alpha(u);
    if(j){x-=gridMoment(z=>Math.sin(src.alpha(z)),[u-du,u])[0];
          y+=gridMoment(z=>Math.cos(src.alpha(z)),[u-du,u])[0]}
    for(let sg of j===0||j===n/2?[1]:[1,-1]){let i=sg>0?j:n-j,co=Math.cos(u),si=Math.sin(u);
      out.set([1/src.kappa(u),Math.cos(v-u),sg*Math.sin(v-u),x*co+y*si,sg*(-x*si+y*co),0,sg*u,sg*v],8*i)}
   }
   return out;
 }
 const dense=131072,dv=U/dense,L=new Float64Array(dense+1),X=L.slice(),Y=L.slice();
 for(let j=0;j<dense;j++){const v=j*dv,z=(j+.5)*dv,e=(j+1)*dv,a=src.rad(v),b=src.rad(z),c=src.rad(e);
  L[j+1]=L[j]+dv*(a+4*b+c)/6;
  X[j+1]=X[j]+dv*(a*Math.sin(v)+4*b*Math.sin(z)+c*Math.sin(e))/6;
  Y[j+1]=Y[j]+dv*(a*Math.cos(v)+4*b*Math.cos(z)+c*Math.cos(e))/6}
 const rows=new Float64Array(n*8);let cell=0;
 for(let j=0;j<=n/2;j++){let u=2*U*j/n;
  while(cell+1<dense&&L[cell+1]<u)cell++;
  let frac=(u-L[cell])/(L[cell+1]-L[cell]),v=(cell+frac)*dv;
  // Cubic Hermite interpolation of each integrated primitive in normal angle.
  const h0=1-frac*frac*(3-2*frac),h1=1-h0,a=frac*(1-frac)**2,b=frac*frac*(frac-1);
  const vd=cell*dv,ve=(cell+1)*dv,rs=src.rad(vd),re=src.rad(ve),rv=src.rad(v);
  let xx=A-h0*X[cell]-h1*X[cell+1]-dv*(a*rs*Math.sin(vd)+b*re*Math.sin(ve)),
       yy=h0*Y[cell]+h1*Y[cell+1]+dv*(a*rs*Math.cos(vd)+b*re*Math.cos(ve));
  for(let sign of j===0||j===n/2?[1]:[1,-1]){let i=sign>0?j:n-j;
   // Store initial normal in the rotating material frame. The derivatives of
   // the initial position are exactly tangent and -(1/r)*normal.
   const c=Math.cos(sign*v-sign*u),s=Math.sin(sign*v-sign*u),cu=Math.cos(u),su=Math.sin(u);
   rows.set([rv,c,s,xx*cu+yy*su,sign*(-xx*su+yy*cu),0,sign*u,sign*v],8*i)}}
 return rows
}
function ring(src,s,n,initial,state,mode,dt,primitive){
 const du=2*U/n,[f,pf,mu2]=src.profile(s),p=pf*f;
 const output=Array.from({length:3},()=>Array.from({length:3},()=>new Float64Array(n)));
 const ref=new Float64Array(3*n);
 for(let i=0;i<n;i++){
   const c=initial[i*8+1],si=initial[i*8+2],b=state[i],q=state[n+i],ell=b*b/q-mu2*q;
   for(let r=0;r<3;r++){
    // P correction relative to true gamma+s ez, V correction relative to ez.
    let ix=r===0?2:r===1?5:11,fac=r===2?ell:1;
    const xx=fac*state[(ix+0)*n+i],yy=fac*state[(ix+1)*n+i],zz=fac*state[(ix+2)*n+i];
    output[r][0][i]=c*xx-si*yy;
    output[r][1][i]=si*xx+c*yy;
    output[r][2][i]=zz-(r===0?s:r===1?1:0);
   }
   ref[i]=-si;ref[n+i]=c;
 }
 if(primitive){
  const target=Array.from({length:3},()=>Array.from({length:3},()=>new Float64Array(n)));
  for(let i=0;i<n;i++){
    let b=state[i],q=state[n+i],m=b/q,l=b*b/q-mu2*q,ms=(dt[i]-m*dt[n+i])/q;
    const c=initial[i*8+1],si=initial[i*8+2];

    for(let j=0;j<3;j++){
       let v1=state[(5+j)*n+i],v2=state[(8+j)*n+i],nn=state[(11+j)*n+i];
       const P=f*v2, V=p*v2+f*m*nn, A=f*(mu2-m*m)*v2-f*m*l*v1+(2*p*m+f*ms)*nn;
       for(const [a,val] of [[0,P],[1,V],[2,A]]){
          if(j===0){target[a][0][i]+=c*val;target[a][1][i]+=si*val}
          if(j===1){target[a][0][i]-=si*val;target[a][1][i]+=c*val}
          if(j===2)target[a][2][i]+=val
       }
    }
    // Remove gamma_u for the displacement primitive at a=0.
    target[0][0][i]+=si; target[0][1][i]-=c
  }
  for(let a=0;a<3;a++){
     const [xc,yc,zc]=target[a],zI=new Float64Array(n);
     fft(xc,yc,false);fft(zc,zI,false);
     const oldMean=output[a][2].reduce((v,w)=>v+w,0);
     for(let i=0;i<n;i++){
        let j=i<n/2?i:i-n,k=3*j+1,p=3*j,t=xc[i],w=zc[i];
        xc[i]=yc[i]/k;yc[i]=-t/k;
        if(!p){zc[i]=oldMean;zI[i]=0}
        else{zc[i]=zI[i]/p;zI[i]=-w/p}
     }
     fft(xc,yc,true);fft(zc,zI,true);output[a]=[xc,yc,zc];
  }
 }
 const coeff=output.map(v=>v.map(x=>{let a=x.slice(),z=new Float64Array(n);fft(a,z,false);return [a,z]}));
 function angular(r,j,order){
    let [xs,ys]=coeff[r][j],x=xs.slice(),y=ys.slice();
    for(let i=0;i<n;i++){const z=i<n/2?i:i-n;
      if(Math.abs(z)>mode){x[i]=0;y[i]=0;continue}
      if(order===1){const a=x[i];x[i]=-3*z*y[i];y[i]=3*z*a}}
    fft(x,y,true);return x
 }
 const P=output[0].map((v,j)=>angular(0,j,0)),dP=output[0].map((v,j)=>angular(0,j,1)),
  V=output[1].map((v,j)=>angular(1,j,0)),A=output[2].map((v,j)=>angular(2,j,0));
 let gram=0,En=0,Fn=0,Gn=0;
 for(let i=0;i<n;i++){const u1=dP[0][i]-P[1][i]+ref[i],u2=dP[1][i]+P[0][i]+ref[n+i],u3=dP[2][i];
   const v1=V[0][i],v2=V[1][i],v3=V[2][i]+1;
   const E=v1*v1+v2*v2+v3*v3-1,F=(u1*v1+u2*v2+u3*v3)/f,G=(u1*u1+u2*u2+u3*u3)/(f*f)-1;
   const op=Math.abs(E+G)/2+Math.hypot((E-G)/2,F);gram=Math.max(op,gram);En=Math.max(En,Math.abs(E));Fn=Math.max(Fn,Math.abs(F));Gn=Math.max(Gn,Math.abs(G))}
 return {s,gram,En,Fn,Gn,coeff,P,V,A}
}
function run(name,N,order,per,cb,primitive=true){
 const n=N/3;
 if(n!==Math.floor(n)||(n&(n-1))!==0||n<64)throw Error("Use N=3*2^j");
 const src=source(name),du=2*U/n,initial=inlet(src,n),width=14*n;
 const state=new Float64Array(width),tmp=new Float64Array(width),
  stages=Array.from({length:4},()=>new Float64Array(width));
 const near=[-3,-2,-1,1,2,3].map(a=>Int32Array.from({length:n},(_,j)=>(j+a+n)%n));
 for(let i=0;i<n;i++){state[n+i]=initial[8*i];state[7*n+i]=1;state[9*n+i]=1;state[11*n+i]=-1}
 function rhs(s,v,out){
  const [f,p,m2]=src.profile(s),up=1/(60*du),nu=.2*Math.sqrt(m2)*1.7/(64*du*f);
  for(let i=0;i<n;i++){const a=near[0][i],b=near[1][i],c=near[2][i],d=near[3][i],e=near[4][i],h=near[5][i];
   const u=v[i],q=v[n+i],vu=up*(-v[a]+9*v[b]-45*v[c]+45*v[d]-9*v[e]+v[h]),
    qu=up*(-v[n+a]+9*v[n+b]-45*v[n+c]+45*v[n+d]-9*v[n+e]+v[n+h]);
   const vu6=v[a]-6*v[b]+15*v[c]-20*u+15*v[d]-6*v[e]+v[h],
      qu6=v[n+a]-6*v[n+b]+15*v[n+c]-20*q+15*v[n+d]-6*v[n+e]+v[n+h];
   out[i]=(u*vu-m2*q*qu)/f-p*u*(1+u*u-m2*q*q)+nu*vu6;
   out[n+i]=(u*qu-q*vu)/f+p*q*(1-u*u+m2*q*q)+nu*qu6;
   const ell=u*u/q-m2*q,m=u/q;
   for(let j=0;j<3;j++){
     let pos=(2+j)*n+i,v1=(5+j)*n+i,v2=(8+j)*n+i,vn=(11+j)*n+i;
     out[pos]=v[v1];out[v1]=ell*v[vn];out[v2]=m*v[vn];out[vn]=-ell*v[v1]-m*v[v2]
   }
  }
 }
 const receipts=[];
 function inspect(s){
   rhs(s,state,stages[0]);const z=ring(src,s,n,initial,state,order,stages[0],primitive);
   receipts.push({s:z.s,gram:z.gram,En:z.En,Fn:z.Fn,Gn:z.Gn});if(cb)cb(z)
 }
 inspect(0);
 for(const [left,right,speed] of [[0,.4,.225],[.4,.4+src.h,2],[.4+src.h,src.end,4.9]]){
  let last=left;
  for(let q=1;q<=per;q++){
   const top=q===per?right:left+(right-left)*q/per,nt=Math.max(1,Math.ceil((top-last)*speed*1.75/du)),dt=(top-last)/nt;
   for(let it=0;it<nt;it++){
    let s=last+it*dt;
    rhs(s,state,stages[0]);for(let j=0;j<width;j++)tmp[j]=state[j]+dt/2*stages[0][j];
    rhs(s+dt/2,tmp,stages[1]);for(let j=0;j<width;j++)tmp[j]=state[j]+dt/2*stages[1][j];
    rhs(s+dt/2,tmp,stages[2]);for(let j=0;j<width;j++)tmp[j]=state[j]+dt*stages[2][j];
    rhs(s+dt,tmp,stages[3]);for(let j=0;j<width;j++)state[j]+=dt/6*(stages[0][j]+2*stages[1][j]+2*stages[2][j]+stages[3][j]);
   }
   last=top;inspect(top)
  }
 }
 return {name,N,order,per,radiusB:src.b,radiusC:src.c,gram:Math.max(...receipts.map(x=>x.gram)),receipts}
}

if(typeof module!=="undefined")module.exports={source,run,gridMoment,fft,k,U,A};
if(typeof require!=="undefined"&&require.main===module){
 const [name="arc",count="3072",modes="500",subdivisions="6"]=process.argv.slice(2);
 console.log(JSON.stringify(run(name,Number(count),Number(modes),Number(subdivisions))));
}
