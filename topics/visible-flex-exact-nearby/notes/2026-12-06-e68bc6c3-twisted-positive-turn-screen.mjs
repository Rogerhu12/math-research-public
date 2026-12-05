/* Floating screen of elliptic turns from a reflected-rotation waist. No interval certificate.
   Inward conformal time x, k>0 constant, u=k*x, w/W=exp(-k*x*x/2).
   A=(P+i sqrt(k))/Q = i sum a_n exp(i*n*4*theta), B=conj A.
   A_x = -B A_theta + u ((A+B)/2 + A*A*B).
   Waist U_z=sqrt(1-mu^2)+gamma*cos(4theta)^2, V_z=-mu*sin(4theta);
   select the real yaw root as in R448. The Fourier integrator acts on every retained mode.
   Usage: node this-file.mjs [k=4] [u=.53] [mu=.04] [order=22] [steps=160].
   For the signed comparison with a lower true port, one may reverse all odd harmonics
   by the material pi/4 rotation; it acts on P and Q together.
*/
export function turning(k,xx,N,nstep,mu=.1,save=false){const m=4,Ab=Math.sqrt(1-mu*mu),kp=Math.sqrt(k);
 function yaw(g){let ya=0;for(let j=0;j<256;j++){let c=Math.cos(2*Math.PI*j/256),z=Ab+g*c*c,D=Math.sqrt(mu*mu-2*Ab*g-g*g*c*c);ya+=m*mu*z/(D*(1-mu*mu*(1-c*c)))}return ya/256}
 let lo=-.6,hi=0;while(yaw(lo)>1&&lo>-.98)lo-=.05;for(let t=0;t<65;t++){let mid=(lo+hi)/2;if(yaw(mid)>1)hi=mid;else lo=mid}const g=(lo+hi)/2, Z=mu*mu-2*Ab*g-g*g/2, z=g*g/(2*Z), L=N*2+1, arr=()=>new Float64Array(L);
 let a=arr(),pw=arr(),cc=1;pw[N]=1;for(let j=0;j<=2*N+12;j++){for(let t=0;t<L;t++)a[t]+=kp*Math.sqrt(Z)/(m*mu)*cc*pw[t];let q=arr();for(let t=0;t<L;t++){if(t>1)q[t-2]+=pw[t]/2;if(t+2<L)q[t+2]+=pw[t]/2}pw=q;cc*=(-z)*(.5-j)/(j+1)}
 a[N+1]-=g/mu;a[N-1]+=g/mu;
 function rhs(x,aa){let p=arr(),sq=new Float64Array(4*N+1);for(let j=-N;j<=N;j++){let aj=aa[N+j],ar=aa[N-j];for(let l=-N;l<=N;l++){sq[2*N+j+l]+=aj*aa[N+l];if(j+l>=-N&&j+l<=N)p[N+j+l]-=m*ar*l*aa[N+l];}}
 for(let n=-N;n<=N;n++){let ab=0;for(let j=-N;j<=N;j++)ab+=aa[N-j]*sq[2*N+n-j];p[N+n]+=k*x*(ab+(aa[N+n]-aa[N-n])/2)}return p}
 const plus=(v,d,h)=>v.map((z,i)=>z+h*d[i]),h=xx/nstep;for(let t=0;t<nstep;t++){let x=t*h;let d1=rhs(x,a),d2=rhs(x+h/2,plus(a,d1,h/2)),d3=rhs(x+h/2,plus(a,d2,h/2)),d4=rhs(x+h,plus(a,d3,h));for(let j=0;j<L;j++)a[j]+=h*(d1[j]+2*d2[j]+2*d3[j]+d4[j])/6;if(!isFinite(a[N])||Math.abs(a[N])>1e4)return {failure:x,g}}
 let qmin=1e10,qmax=-1e10,pmin=0,pmax=0,hmax=0,imin=Infinity,imax=-Infinity,dm=0;for(let j=0;j<=1024;j++){let f=Math.PI*j/1024,re=0,im=0;for(let l=-N;l<=N;l++){re-=a[N+l]*Math.sin(l*f);im+=a[N+l]*Math.cos(l*f)}let q=kp/im,p=q*re,s=(k+p*p)/q;let big=Math.abs((s+q)/2)+Math.hypot((s-q)/2,p);qmin=Math.min(qmin,q);qmax=Math.max(qmax,q);pmin=Math.min(pmin,p);pmax=Math.max(pmax,p);hmax=Math.max(big,hmax);imin=Math.min(imin,im);imax=Math.max(imax,im)}
 let tail=[];for(let j=Math.max(1,N-7);j<=N;j++)tail.push(Math.max(Math.abs(a[N-j]),Math.abs(a[N+j])));
 return {g,xx,k,u:k*xx,w:Math.exp(-k*xx**2/2),qmin,qmax,pmin,pmax,hmax,imin,imax,tail,...(save?{a:Array.from(a)}:{})};}
export function portMoments(data, order=8) {
  const N=(data.a.length-1)/2, q=Array(order+1).fill(0), p=Array(order+1).fill(0);
  const grid=Math.max(512,8*(2*N+1));
  for(let i=0;i<grid;i++) {
    const theta=2*Math.PI*i/grid;
    let real=0, imag=0;
    for(let j=-N;j<=N;j++) {
      real-=data.a[N+j]*Math.sin(j*theta);
      imag+=data.a[N+j]*Math.cos(j*theta);
    }
    const Q=Math.sqrt(data.k)/imag, P=Q*real;
    for(let j=0;j<=order;j++) {
      q[j]+=(j===0?1:2)*Q*Math.cos(j*theta)/grid;
      p[j]+=2*P*Math.sin(j*theta)/grid;
    }
  }
  return {q,p};
}
if (import.meta.url === new URL('file:'+process.argv[1]).href) {
  const [k=4,u=.53,mu=.04,n=22,steps=160]=process.argv.slice(2).map(Number);
  const sample=turning(k,u/k,n,steps,mu,true);
  if (sample.a) {
    const data=portMoments(sample);
    delete sample.a;
    console.log(JSON.stringify({...sample,...data},null,2));
  } else console.log(JSON.stringify(sample));
}
