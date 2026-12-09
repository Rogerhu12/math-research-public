function certify() {
 const Q=10n**24n, pi0=3141592653589793238462643n, r0=1414213562373095048801688n;
 if (!(r0*r0<2n*Q*Q && 2n*Q*Q<(r0+1n)**2n)) throw Error("sqrt2");
 function fl(a,b){return a<0n?-((-a+b-1n)/b):a/b}
 function ce(a,b){return -fl(-a,b)}
 function expcert(x,j,round){let den=1n,m=1n,num=0n;for(let k=1;k<=j;k++)den*=BigInt(k);
 for(let k=0;k<=j;k++){if(k)m*=BigInt(k);num+=(k%2?-1n:1n)*den/m*x**BigInt(k)*Q**BigInt(j-k)}
 return round(num,den*Q**BigInt(j-1))}
 function leg(a,t){let b=1;for(let k=0;k<(t-1)/2;k++)b=(b*(a%t))%t;return b===1?1:-1}
 let ans=[];
 for(const [D,ps] of [[1507,[11,137]],[2409,[3,11,73]]]){
  let max=100*D,P=new Int32Array(max+1),e2=new Int32Array(max+1),e4=new Float64Array(max+1);
  for(let l=2;l<=max;l++)if(!P[l]){for(let n=l;n<=max;n+=l)if(!P[n])P[n]=l;
   if(l%4!==1||ps.includes(l))continue;
   let sign=ps.map(t=>leg(l,t)).reduce((a,b)=>a*b,1);
   let found=false;for(let a=1;a*a<l;a+=2){let b=Math.sqrt(l-a*a);if(!Number.isInteger(b))continue;
    let x=((a+b)%4===1)?a:-a;
    e2[l]=sign*2*x;e4[l]=sign*2*x*(x*x-3*b*b);found=true;break}
   if(!found)throw Error("Gaussian generator");
  }
  let cl=fl(pi0*Q,2n*(r0+1n)*BigInt(D)),ch=ce((pi0+1n)*Q,2n*r0*BigInt(D));
  let wl=expcert(ch,7,fl),wh=expcert(cl,6,ce),yl=Q,yh=Q;
  let h2=new Int32Array(max+1),h4=new Float64Array(max+1);h2[1]=h4[1]=1;
  let lo2=0n,hi2=0n,lo4=0n,hi4=0n;
  for(let n=1;n<=max;n++){
   if(n>1){let l=P[n],m=n/l;if(l!==2&&!ps.includes(l)){
    h2[n]=e2[l]*h2[m];h4[n]=e4[l]*h4[m];
    if(m%l===0){h2[n]-=l*h2[m/l];h4[n]-=l**3*h4[m/l]}}
    if(!Number.isSafeInteger(h4[n]))throw Error("coefficient overflow");
   }
   yl=fl(yl*wl,Q);yh=ce(yh*wh,Q);
   let a=2n*BigInt(h2[n]),b=2n*BigInt(h4[n]),z=BigInt(n);
   lo2+=fl(a*(a<0n?yh:yl),z);hi2+=ce(a*(a<0n?yl:yh),z);
   let wlo=yl*(Q+z*cl),whi=yh*(Q+z*ch);
   lo4+=fl(b*(b<0n?whi:wlo),Q*z*z);hi4+=ce(b*(b<0n?wlo:whi),Q*z*z);
  }
  let tail=ce(1624n*BigInt(D)*Q,2n**100n);
  ans.push([D,max,...[lo2-tail,hi2+tail,lo4-tail,hi4+tail].map(x=>x.toString())]);
 }
 return ans;
}
console.log(JSON.stringify(certify()));
