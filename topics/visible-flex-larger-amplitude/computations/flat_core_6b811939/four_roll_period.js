'use strict';
const {fullGram}=require('./four_roll_actual_gram');
function evaluate(rows,coeff,normal){
 const n=coeff.length,A=normal?Array.from({length:n},()=>new Float64Array(n)):null,
 cvec=new Float64Array(n);let peak=0,gramMax=0,sum=0,minNz2=1,minK=Infinity,maxK=-Infinity,maxEChange=0,maxC=0;
 let start=0;
 while(start<rows.length){
   let end=start+1;while(end<rows.length&&rows[end].r===rows[start].r)end++;
   const U=rows[start].u,R=rows[start].r,S=rows[start].rho,arr=[];
   for(let i=start;i<end;i++){
     let row=rows[i],y=row.base.slice();for(let j=0;j<n;j++)for(let v=0;v<6;v++)y[v]+=coeff[j]*row.B[j][v];
     let k=S*y[1],p=S*y[2]/U,v=S*y[5]/U,pr=(y[4]-y[2]/U)/U,d=1-p*p,B=d+k*v;
     if(d<=.01||B<=.005)return {peak:Infinity,sum:Infinity,minNz2:-1};
     arr.push({row,y,k,p,v,pr,d,B});}
   function period(e){let f=-arr.length,d=0;for(let z of arr){let D=e*z.d-z.k*z.k;if(D<=0)return [Infinity,-Infinity];let a=z.B/z.d/Math.sqrt(D);f+=a;d-=a*z.d/(2*D);}return [f,d];}
   let floor=Math.max(...arr.map(z=>z.k*z.k/z.d)),lo=floor+1e-14,hi=Math.max(1.5,2*lo);
   if(!(period(lo)[0]>0))return {peak:Infinity,sum:Infinity,minNz2:-1};
   for(let k=0;k<40&&period(hi)[0]>0;k++)hi*=2;
   if(!(period(hi)[0]<0))return {peak:Infinity,sum:Infinity,minNz2:-1};
   let E=Math.min(hi,Math.max(lo,rows[start].G.E));
   for(let it=0;it<56;it++){let [v,der]=period(E);if(Math.abs(v)<2e-14*arr.length)break;
    if(v>0)lo=E;else hi=E;let trial=E-v/der;E=trial>lo&&trial<hi?trial:(lo+hi)/2;}
   if(Math.abs(period(E)[0])>5e-14*arr.length)return {peak:Infinity,sum:Infinity,minNz2:-1};
   let swB=0,swA=0;for(let z of arr){z.D=E*z.d-z.k*z.k;if(z.D<=0)return {peak:Infinity,sum:Infinity,minNz2:-1};
     let w=z.w=z.D**(-1.5);z.f=(z.k+E*z.v)*z.y[3]-E*R*z.pr*z.pr;swB+=w*z.B;swA+=w*z.f;
     minNz2=Math.min(minNz2,z.D/E);}
   let T=swA/swB,K=T/(R*E*E);minK=Math.min(minK,K);maxK=Math.max(maxK,K);
   maxEChange=Math.max(maxEChange,Math.abs(E-rows[start].G.E));
   for(let z of arr){z.L=z.f-T*z.B;z.err=z.L/(R*E*E);let nz=Math.sqrt(z.D/E),l=(z.y[3]-T*S*z.y[1]/E)/(E*nz),m=(z.y[4]-z.y[2]/U)/(Math.sqrt(E)*U*nz),n=(z.y[5]+U*z.y[1]/E)/(U*U*nz);
     z.ll=l;z.mm=m;z.nn=n;z.nz=nz;const cost=z.row.penalty,ceil=z.row.ceiling;
     if(cost>0)for(let v of [l+m,l-m,n+m,n-m])sum+=(cost*Math.max(0,Math.abs(v)-ceil))**2;
     maxC=Math.max(maxC,Math.abs((l+n)/2)+Math.hypot((l-n)/2,m));peak=Math.max(peak,Math.abs(z.err));sum+=(z.err*(z.row.localWeight??1))**2;}
   let dE,dT;
   if(normal){
     dE=new Float64Array(n);dT=new Float64Array(n);
     for(let z of arr){z.dB=new Float64Array(n);z.dD=new Float64Array(n);z.dF=new Float64Array(n);
       z.grad=new Float64Array(n);for(let j=0;j<n;j++){
         let b=z.row.B[j],dk=S*b[1],dp=S*b[2]/U,dv=S*b[5]/U,dpr=(b[4]-b[2]/U)/U;
         let dd=-2*z.p*dp,Bj=z.dB[j]=dd+dk*z.v+z.k*dv,Dj=z.dD[j]=E*dd-2*z.k*dk;
         dE[j]+=(2*(Bj/z.d-z.B*dd/(z.d*z.d))*z.w*z.D-z.B/z.d*z.w*Dj)/swB;
         z.dF[j]=(dk+E*dv)*z.y[3]+(z.k+E*z.v)*b[3]-2*E*R*z.pr*dpr;
       }}
     for(let z of arr)for(let j=0;j<n;j++){
       z.dD[j]+=z.d*dE[j];z.dF[j]+=(z.v*z.y[3]-R*z.pr*z.pr)*dE[j];
       dT[j]+=z.w*(z.dF[j]-T*z.dB[j]-1.5*z.L*z.dD[j]/z.D)/swB;}
     for(let z of arr){let v=z.grad;for(let j=0;j<n;j++){v[j]=(z.dF[j]-T*z.dB[j]-z.B*dT[j])/(R*E*E)-2*z.err*dE[j]/E;
       let ratio=(z.row.localWeight??1)**2;cvec[j]-=ratio*v[j]*z.err;for(let k=0;k<=j;k++)A[j][k]+=ratio*v[j]*v[k];}
       const ceiling=z.row.ceiling,price=z.row.penalty;
       if(price>0)for(let which=0;which<2;which++)for(let sg of [-1,1]){
         let value=(which?z.nn:z.ll)+sg*z.mm,excess=Math.abs(value)-ceiling;if(excess<=0)continue;
         let sign=Math.sign(value),rr=excess*price,Jv=new Float64Array(n);
         for(let j=0;j<n;j++){let b=z.row.B[j],dn=.5*(z.dD[j]/z.D-dE[j]/E);
           let dl=(b[3]-S*(dT[j]*z.y[1]+T*b[1]-T*z.y[1]*dE[j]/E)/E)/(E*z.nz)-z.ll*(dE[j]/E+dn),
             dm=(b[4]-b[2]/U)/(Math.sqrt(E)*U*z.nz)-z.mm*(.5*dE[j]/E+dn),
             dd=(b[5]+U*(b[1]-z.y[1]*dE[j]/E)/E)/(U*U*z.nz)-z.nn*dn;
           Jv[j]=price*sign*((which?dd:dl)+sg*dm);cvec[j]-=rr*Jv[j];
           for(let k=0;k<=j;k++)A[j][k]+=Jv[j]*Jv[k];}
       }
     }
   }
   const scale=rows[start].worldWeight||0;
   if(scale){const {ee,ff,Je,Jf}=fullGram(arr,U,R,S,E,T,normal,dE,dT);
     const target=rows[start].targetE;
     if(target!==undefined){
       const ratio=E/target,sr=Math.sqrt(ratio);
       for(let i=0;i<arr.length;i++){const oldE=ee[i],oldF=ff[i];
        if(normal)for(let j=0;j<n;j++){
          Je[i][j]=ratio*(Je[i][j]+(1+oldE)*dE[j]/E);
          Jf[i][j]=sr*(Jf[i][j]+.5*oldF*dE[j]/E);
        }ee[i]=ratio*(1+oldE)-1;ff[i]=sr*oldF;}
     }
     for(let i=0;i<arr.length;i++){gramMax=Math.max(gramMax,Math.abs(ee[i]/2)+Math.hypot(ee[i]/2,ff[i]));
       const eps=rows[start].peakScale||Infinity,ve=1+(ee[i]/eps)**2,vf=1+(ff[i]/eps)**2;sum+=scale**2*(ve*ee[i]**2+2*vf*ff[i]**2);
       if(normal)for(let j=0;j<n;j++){cvec[j]-=scale**2*((2*ve-1)*ee[i]*Je[i][j]+2*(2*vf-1)*ff[i]*Jf[i][j]);
        for(let k=0;k<=j;k++)A[j][k]+=scale**2*((2*ve-1)**2/ve*Je[i][j]*Je[i][k]+2*(2*vf-1)**2/vf*Jf[i][j]*Jf[i][k]);}}}
   start=end;
 }
 if(A)for(let j=0;j<n;j++)for(let k=0;k<j;k++)A[k][j]=A[j][k];
 return {peak,sum,rms:Math.sqrt(sum/rows.length),minNz2,minK,maxK,maxEChange,maxC,gramMax,A,c:cvec};
}
if(typeof module!=='undefined')module.exports={evaluate};
