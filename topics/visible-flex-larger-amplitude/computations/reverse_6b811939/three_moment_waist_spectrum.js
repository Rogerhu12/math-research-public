'use strict';
// Finite initial-waist angular-resolution diagnostic; no closed-surface certificate.
function runWaistSpectrum(B=5.5,d=.09,N=1024){
 const PI=Math.PI,rbar=1+B/4,scale=.88/rbar,phi0=3*PI/8,left=phi0-d,right=phi0+d;
 const eta=x=>x<=-1?0:x>=1?1:1/(1+Math.exp(-2*x/(1-x*x)));
 function integral(x){if(x<=left)return x;if(x>=right)return x+B*(x-phi0);
  const f=t=>eta((t-phi0)/d);
  function rec(a,b,fa,fm,fb,old,eps,dep){const m=(a+b)/2,lm=(a+m)/2,rm=(m+b)/2,fl=f(lm),fr=f(rm),l=(m-a)*(fa+4*fl+fm)/6,r=(b-m)*(fm+4*fr+fb)/6,er=l+r-old;if(dep===0||Math.abs(er)<15*eps)return l+r+er/15;return rec(a,m,fa,fl,fm,l,eps/2,dep-1)+rec(m,b,fm,fr,fb,r,eps/2,dep-1);}
  const a=left,b=x,m=(a+b)/2,fa=f(a),fm=f(m),fb=f(b);
  return x+B*rec(a,b,fa,fm,fb,(b-a)*(fa+4*fm+fb)/6,2e-15,24);
 }
 function kap(q){let k=Math.floor(q/(PI/2)),t=q-k*PI/2;if(k%2)t=PI/2-t;const s=rbar*t;
  let p;if(s<=left)p=s;else if(s>=right+B*d)p=(s+B*phi0)/(1+B);else{let a=left,b=right,p0=(a+b)/2;for(let j=0;j<15;j++){const f=integral(p0)-s;if(f>0)b=p0;else a=p0;let nx=p0-f/(1+B*eta((p0-phi0)/d));if(!(nx>a&&nx<b))nx=(a+b)/2;if(Math.abs(f)<1e-14)break;p0=nx;}p=p0;}
  return 1/(scale*(1+B*eta((p-phi0)/d)));
 }
 const a=Array.from({length:N},(_,i)=>kap(2*PI*i/N)),re=a.slice(),im=Array(N).fill(0);
 for(let i=1,j=0;i<N;i++){let b=N>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){[re[i],re[j]]=[re[j],re[i]];}}
 for(let len=2;len<=N;len*=2){let ang=-2*PI/len,wr=Math.cos(ang),wi=Math.sin(ang);for(let i=0;i<N;i+=len){let xr=1,xi=0;for(let j=0;j<len/2;j++){let k=i+j,l=k+len/2,tr=re[l]*xr-im[l]*xi,ti=re[l]*xi+im[l]*xr;re[l]=re[k]-tr;im[l]=im[k]-ti;re[k]+=tr;im[k]+=ti;const t=xr*wr-xi*wi;xi=xr*wi+xi*wr;xr=t;}}}
 let hi=0,hk=0;for(let k=Math.floor(.8*N/2);k<=N/2;k++){let x=2*Math.hypot(re[k],im[k])/N;if(x>hi){hi=x;hk=k;}}
 return {B,d,N,kmin:Math.min(...a),kmax:Math.max(...a),mean:re[0]/N,expectedMean:1/.88,nyquist:Math.abs(re[N/2])/N,lastFifthMax:hi,mode:hk};
}
module.exports={runWaistSpectrum};
if(require.main===module){const B=Number(process.argv[2]||5.5),d=Number(process.argv[3]||.09),ns=process.argv.length>4?process.argv.slice(4).map(Number):[256,512,1024,2048,4096,8192,16384];for(const N of ns){if(!(N>=16&&Number.isInteger(N)&&Number.isInteger(Math.log2(N))))throw Error('N must be a power of two at least 16');console.log(JSON.stringify(runWaistSpectrum(B,d,N)));}}
