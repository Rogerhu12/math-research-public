// Direct finite Fourier transform on every vector, using Z/3[Z]/Phi_13(Z).
// Separately check the two integral old theta coefficients through odd k <= 41.
function finiteFourier() {
  const q=13,m=3, mod=x=>(x%q+q)%q, R=x=>(x%m+m)%m, L=q*q;
  const code=(a,b)=>mod(a)+q*mod(b), A=x=>x%q, B=x=>Math.floor(x/q);
  const plus=(x,y)=>code(A(x)+A(y),B(x)+B(y));
  const conjugate=x=>code(A(x),-B(x));
  const prod=(x,y)=>code(A(x)*A(y)+2*B(x)*B(y),A(x)*B(y)+B(x)*A(y));
  const norm=x=>A(prod(x,conjugate(x)));
  const trace=x=>mod(2*A(x));
  const normTable=Array.from({length:L},(_,x)=>norm(x));
  const inverse=new Int16Array(L);
  for(let x=1;x<L;x++) for(let y=1;y<L;y++) if(prod(x,y)===1) inverse[x]=y;
  const J=Array(q).fill(0);
  for(let x=1,i=0;i<q-1;i++,x=mod(2*x)) J[x]=i%m;
  const a=2,b=5,delta=normTable.findIndex(x=>mod(b*x+a)===0);
  const T=Array.from({length:L},(_,u)=>u).filter(u=>normTable[u]===1);
  const phi=u=>R(A(u)*A(u)+B(u)+Number(u===1));
  const total=T.reduce((s,u)=>R(s+phi(u)),0);
  if(!total) throw Error("choose nonzero angular mean");
  const G=new Int16Array(q);
  for(let t=1;t<q;t++) G[t]=R(2*J[t]);
  const src=new Int8Array(L*L),tar=new Int8Array(L*L),rows=[];
  for(const v of T) for(let x=1;x<L;x++) {
    const y=prod(prod(delta,v),conjugate(x)),i=x*L+y;
    src[i]=J[mod(a*normTable[x])];tar[i]=phi(v);
    rows.push([x,y,src[i],tar[i]]);
  }
  const pair=Array.from({length:L},(_,x)=>Array.from({length:L},(_,y)=>
    trace(prod(x,conjugate(y)))));
  let checks=0;
  for(let X=0;X<L;X++) for(let Y=0;Y<L;Y++) {
    const P=new Int16Array(q),H=new Int16Array(q);
    for(const [x,y,f,h] of rows) {
      const k=mod(a*pair[x][X]+b*pair[y][Y]);P[k]+=f;H[k]+=h;
    }
    const Q=mod(a*normTable[X]+b*normTable[Y]),i=X*L+Y;
    const delay=X||Y ? (Q ? 2 : 1) : 0;
    for(let t=0;t<q;t++) P[t]-=delay*G[t];
    P[0]-=src[i]+(Q ? 2*J[Q] : 0);
    H[0]-=tar[i]-(X||Y ? total : 0);
    // Two vectors give the same element iff their difference is constant.
    for(let t=1;t<q;t++) if(R(P[t]-P[0])||R(H[t]-H[0]))
      throw Error("incorrect transform at "+X+","+Y);
    checks++;
  }
  if(checks!==q**4) throw Error("incomplete Fourier test");
  return {q,m,points:checks,planes:T.length,total};
}

function oldTheta() {
  const eta=x=>[1,7].includes(x%8)?1:-1;
  const d=219,un=new Map(),weighted=new Map();
  const chi=l=>{
    if(d%l===0)return 0;
    for(let i=1;i<l;i++) if((i*i+d)%l===0)return 1;
    return -1;
  };
  const ch=n=>{
    let s=1;
    for(let l=3;l*l<=n;l+=2) while(n%l===0){s*=chi(l);n/=l;}
    return n>1?s*chi(n):s;
  };
  for(let k=1;k<=41;k+=2){
    const M=d*k*k;let r=0,w=0;
    for(let x=1;3*x*x<=M;x+=2)for(let y=x;x*x+2*y*y<=M;y+=2){
      const z=Math.sqrt(M-x*x-y*y);
      if(!Number.isInteger(z)||z<y)continue;
      const h=x===y&&y===z?8:x===y||y===z?24:48;
      r+=h;w+=h*(eta(x)*eta(y)+eta(y)*eta(z)+eta(z)*eta(x));
    }
    un.set(k,r);weighted.set(k,w);
    let sigma=0,E=0,W=0;
    for(let t=1;t<=k;t++)if(k%t===0){
      sigma+=t;E+=ch(t)*un.get(k/t);W+=ch(t)*weighted.get(k/t);
    }
    if(W||E!==96*sigma)throw Error("old theta at "+k);
  }
  return {oddLayers:weighted.size,last:41};
}
console.log(JSON.stringify(finiteFourier()));
console.log(JSON.stringify(oldTheta()));
