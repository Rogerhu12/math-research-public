'use strict';
const A = require('./c2_polarized_signed_axis');
const word={P:[.09103056526742873,1.8442035411624236,-.24774264232255505,2.2622923975996674,.956033940364141,.698296149317175],br:[.18,.27],b:.13789024460402163};
const pi=Math.PI;
function basis(L,width) {
  const modes=[];
  for(let j=0;j<=width;j++)for(const m of (j?[1+2*j,1-2*j]:[1]))for(let l=Math.abs(m);l<=L;l++)modes.push({k:0,m,l});
  for(let j=0;j<=width;j++)for(let l=2*j;l<=L;l++)if(l)modes.push({k:1,m:2*j,l});
  return modes;
}
function harmonic(L,t){
  const cs=Math.cos(t),si=Math.sin(t),Y=Array.from({length:L+1},()=>Array(L+1).fill(0)),Yp=Y.map(v=>v.slice());
  Y[0][0]=1;
  for(let m=0;m<=L;m++){
    if(m){const a=Math.sqrt((2*m+1)/(2*m));Y[m][m]=a*si*Y[m-1][m-1];Yp[m][m]=a*(cs*Y[m-1][m-1]+si*Yp[m-1][m-1]);}
    for(let l=m+1;l<=L;l++){
      const a=Math.sqrt((4*l*l-1)/(l*l-m*m)),c=l>m+1?Math.sqrt((2*l+1)*((l-1)**2-m*m)/((2*l-3)*(l*l-m*m))):0;
      Y[m][l]=a*cs*Y[m][l-1]-c*(l>m+1?Y[m][l-2]:0);
      Yp[m][l]=a*(cs*Yp[m][l-1]-si*Y[m][l-1])-c*(l>m+1?Yp[m][l-2]:0);
    }
  }return {Y,Yp};
}
function mesh(P,br,N,b){
 const w=A.body(P,br,N,true),s=[];
 function cap(h,C,tm,scale){let a=w.ps[h],at=0;const speed=t=>scale/(1+C*Math.sin(t)**2)**1.5;
   return a.map((v,i)=>{if(i){let t=(i-1)*tm/N,z=i*tm/N;at+=(z-t)*(speed(t)+4*speed((t+z)/2)+speed(z))/6;}return {...v,s:at};});}
 const north=cap(0,P[0],P[1],1),south=cap(2,P[2],w.t,w.scale),ln=north.at(-1).s,ls=south.at(-1).s,lc=P[4]+P[5],L=ln+lc+ls;
 for(const v of north)s.push({...v,dir:1});
 for(let i=2*N-1;i>=0;i--){const a=w.ps[1][i],z=i<=N?i*P[4]/N:P[4]+(i-N)*P[5]/N;s.push({...a,s:ln+lc-z,dir:-1});}
 for(let i=N-1;i>=0;i--)s.push({...south[i],s:L-south[i].s,dir:-1});
 let mark=null;for(const v of s){const R=4*b*v.B,Z=2*b*v.f,n=Math.hypot(R,Z);if(!mark||n>mark.n)mark={s:v.s,n,R,Z,dir:v.dir};}
 return {s,L,mark,w};
}
function prepare(grid,b,order,width,Q){
 const modes=basis(order,width),M=modes.length,cache=[];
 for(let iq=0;iq<Q;iq++){let q=pi*(iq+.33)/Q;cache.push(modes.map(z=>{let h=z.k?z.m:z.m-1;return [Math.cos(h*q),Math.sin(h*q)];}));}
 const c=new Float64Array(M),{Y}=harmonic(order,pi*grid.mark.s/grid.L),axis=grid.mark;
 // R0-Rpi/2 = -4 b B, Z0-Zpi/2 = 2 dir b f in physical coordinates.
 for(let i=0;i<M;i++){const z=modes[i],m=z.k?z.m:z.m-1,
   notch=1-Math.cos(pi*m/2), projection=z.k?axis.dir*axis.Z/axis.n:-axis.R/axis.n;
   c[i]=Y[Math.abs(z.m)][z.l]*notch*projection;}
 function each(emit) {
 for(let ir=1;ir<grid.s.length-1;ir++){const v=grid.s[ir],{r,p,w,dir}=v,B=b*v.B,f=b*v.f,T=b*v.T, ds=(grid.s[ir+1].s-grid.s[ir-1].s)/2;
   const a=harmonic(order,pi*v.s/grid.L), y=modes.map(z=>a.Y[Math.abs(z.m)][z.l]),dy=modes.map(z=>a.Yp[Math.abs(z.m)][z.l]*pi/grid.L);
   for(let iq=0;iq<Q;iq++){const q=pi*(iq+.33)/Q,co=Math.cos(2*q),si=Math.sin(2*q),Ur=dir*(p-2*w*T*co),Ut=dir*w*T*si,Uz=w+2*p*T*co,Vr=3*B*si/r,Vt=1,Vz=-dir*2*f*si/r;
     const e=Ur*Ur+Ut*Ut+Uz*Uz,g=Vr*Vr+1+Vz*Vz,ff=Ur*Vr+Ut+Uz*Vz,d=e*g-ff*ff,rows=[new Float64Array(M),new Float64Array(M),new Float64Array(M)];
     for(let i=0;i<M;i++){let z=modes[i],m=z.m,[cc,ss]=cache[iq][i],uu=0,uv=0,vv=0;
       if(z.k){uu=2*Uz*dy[i]*cc;uv=Vz*dy[i]*cc-Uz*m*y[i]*ss/r;vv=-2*Vz*m*y[i]*ss/r;}
       else{uu=2*dy[i]*(Ur*cc+Ut*ss);uv=dy[i]*(Vr*cc+ss)+m*y[i]/r*(-Ur*ss+Ut*cc);vv=2*m*y[i]/r*(-Vr*ss+cc);}
       // Components after Gram-Schmidt of the two genuine initial material tangents.
       rows[0][i]=uu/e;rows[1][i]=(e*uv-ff*uu)/(e*Math.sqrt(d));rows[2][i]=(e*vv-2*ff*uv+ff*ff/e*uu)/d;
     }emit(rows,r*Math.sqrt(d)*ds/Q,v.s,q);
   }
 }}
 return {M,c,each,modes};
}
function solve(H,c) {
 const n=c.length,cs=new Float64Array(n);
 for(let i=0;i<n;i++){cs[i]=Math.sqrt(H[i][i]);if(!(cs[i]>0))throw Error('zero design');}
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++)H[i][j]/=cs[i]*cs[j];
 let minPivot=Infinity;
 for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let u=H[i][j];for(let a=0;a<j;a++)u-=H[i][a]*H[j][a];if(j===i){minPivot=Math.min(minPivot,u);if(!(u>5e-12))throw Error('dependent design '+u);H[i][j]=Math.sqrt(u);}else H[i][j]=u/H[j][j];}
 const x=Float64Array.from(c,(v,i)=>v/cs[i]);for(let i=0;i<n;i++){for(let j=0;j<i;j++)x[i]-=H[i][j]*x[j];x[i]/=H[i][i];}
 for(let i=n-1;i>=0;i--){for(let j=i+1;j<n;j++)x[i]-=H[j][i]*x[j];x[i]/=H[i][i];}
 for(let i=0;i<n;i++)x[i]/=cs[i];return {x,minPivot};
}
function fit(P,br,b,L,J,N,Q) {
 const training=mesh(P,br,N,b),w=prepare(training,b,L,J,Q),H=Array.from({length:w.M},()=>new Float64Array(w.M));
 w.each((rows,wt)=>{const [a,b,c]=rows;for(let i=0;i<w.M;i++){const aa=wt*a[i],bb=2*wt*b[i],cc=wt*c[i],hi=H[i];for(let j=0;j<=i;j++)hi[j]+=aa*a[j]+bb*b[j]+cc*c[j];}});
 const {x,minPivot}=solve(H,w.c),mark=w.c.reduce((v,t,i)=>v+t*x[i],0);for(let i=0;i<x.length;i++)x[i]*=training.mark.n/mark;
 const val=mesh(P,br,2*N,b),t=prepare(val,b,L,J,2*Q+1);
 let max=0,rr=0,area=0,spot; t.each((rows,wt,s,q)=>{let [a,b,c]=rows.map(f=>f.reduce((z,v,i)=>z+v*x[i],0)),norm=Math.abs((a+c)/2)+Math.hypot((a-c)/2,b);if(norm>max){max=norm;spot=[s,q];}rr+=wt*(a*a+2*b*b+c*c);area+=wt;});
 return {L,J,N,Q,M:w.M,minPivot,max,rms:Math.sqrt(rr/area),spot,markRate:training.mark.n,markLocation:training.mark.s};
}
module.exports={word,basis,harmonic,mesh,prepare,solve,fit};
if(require.main===module)for(let v of [[7,2,30,12],[11,3,44,16],[15,4,60,20]])console.log(JSON.stringify(fit(word.P,word.br,word.b,...v)));
