// Integer-q Hamilton representatives, both projective flags and the linear product.
function check(p,I,a,b,expectedB,expectedC){
  const mod=x=>(x%p+p)%p, e=n=>(n%(p-1)+p-1)%(p-1);
  function pow(x,n){if(!mod(x))throw Error("nonunit");let r=1;for(x=mod(x),n=e(n);n;n>>=1,x=mod(x*x))if(n&1)r=mod(r*x);return r}
  const inv=x=>pow(x,-1), chi=x=>!mod(x)?0:pow(x,(p-1)/2)===1?1:-1;
  const roots=new Map();for(let t=0;t<p;t++)roots.set(mod(t*t),t);
  const sqrt=x=>{if(!roots.has(mod(x)))throw Error("missing square root");return roots.get(mod(x))};
  const d=219,N=p+1+2*a, uu=[1,-1,-1], vv=[1,1,0],ww=[1,-1,2];
  const lin=(c,u,f,v)=>u.map((x,i)=>c*x+f*v[i]);
  const m=[lin(1,uu,-6,ww),lin(7,uu,6,vv),lin(7,uu,-6,vv),lin(1,uu,6,ww)];
  const dot=(A,B)=>A.reduce((t,x,i)=>t+x*B[i],0);
  const cross=(A,B)=>[A[1]*B[2]-A[2]*B[1],A[2]*B[0]-A[0]*B[2],A[0]*B[1]-A[1]*B[0]];
  const mod4=x=>(x%4+4)%4,mod8=x=>(x%8+8)%8;
  const x1=mod(mod(14973-37440*I)*inv(121)),x2=mod(mod(14973+37440*I)*inv(121));
  const f0=pow(mod(x1*inv(x2)),2);
  function target(x){const z=mod(x*inv(d)), w=sqrt(x), r=sqrt(z+1),s=sqrt(z-1), out=[];
    for(const h of [mod(r+s),mod(r-s)])for(const sign of [1,-1]){
      const c=mod(d*inv(mod(h*w)));out.push([mod(-c*sign*mod(h*h)*inv(2)),c,0]);
    }return out;}
  const targetA=target(x1),targetB=target(x2),u0=m[0];
  let shell=1,old=1,fibres=0,sumE=0;const visited=new Set(),bound=Math.floor(Math.sqrt(p));
  for(let A=-bound;A<=bound;A++)if(mod4(A)===1)
    for(let x=-bound;x<=bound;x++)if(!(x%2))for(let y=-bound;y<=bound;y++)if(!(y%2)){
      const zabs=Math.sqrt(p-A*A-x*x-y*y);if(!Number.isInteger(zabs)||zabs%2)continue;
      for(const z of new Set([zabs,-zabs])){
        const v=[x,y,z],cr=cross(v,u0),n=u0.map((t,k)=>(2*A*A-p)*t+2*v[k]*dot(v,u0)-2*A*cr[k]);
        if(dot(n,n)!==219*p*p)throw Error("ternary norm");
        const key=n.join(",");if(visited.has(key))throw Error("repeated ternary row");visited.add(key);
        const bits=v.map(w=>mod4(w)/2), h=bits.reduce((j,t,i)=>t?j^(i+1):j,0);
        const dyadic=bits.map((_,j)=>4*(bits[(j+1)%3]^bits[(j+2)%3]));
        if(n.some((t,j)=>mod8(t-p*u0[j])!==dyadic[j]))throw Error("old mark");
        const A0=mod(A+x*I),A1=mod(y-z*I),B0=mod(-y-z*I),B1=mod(A-x*I);
        const ell=B0?mod(A0*inv(B0)):B1?mod(A1*inv(B1)):null;
        const U=ell===null?null:mod(ell*inv(I)), eps=-chi(mod(n[0])*mod(n[1]));
        if(eps!==(U===null?0:chi(mod(U)*mod(U*U-1))))throw Error("Lang mark");
        let col=1;for(let j=0;j<4;j++)col=mod(col*pow(dot(m[j],n),j===h?3:-1));
        old=mod(old*col);
        const val=arr=>arr.reduce((r,M)=>mod(r*mod(dot(M.map(mod),n.map(mod)))),1);
        shell=mod(shell*pow(mod(val(targetA)*inv(val(targetB))),6*b*eps));
        sumE+=eps;fibres++;
      }
    }
  const Bq=pow(old,12);
  if(fibres!==p+1||sumE!==-2*a||Bq!==expectedB)throw Error("old packet");
  const result=mod(mod(pow(Bq,N)*shell)*pow(f0,-12*b*(1+a)));
  if(result!==pow(mod(expectedB*pow(expectedC,-12)),N))throw Error("joint discrepancy");
  return {p,fibres,sumE,Bq,result};
}
for(const p of [[157,28,11,-6,75,71],[2293,600,23,42,2231,2138],[2437,398,-49,-6,682,274],[3037,281,11,54,65,3011]])console.log(JSON.stringify(check(...p)));
