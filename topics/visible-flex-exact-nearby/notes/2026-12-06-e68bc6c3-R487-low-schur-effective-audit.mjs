export function certifyEffectiveHead(H,P,U,R,I){ const S=1n<<160n,n=H.length,dv=new DataView(new ArrayBuffer(8)),abs=x=>x<0n?-x:x;
 const floor=(x,y)=>x/y-((x<0n&&x%y)?1n:0n),ceil=(x,y)=>-floor(-x,y);
 function enclose(x){dv.setFloat64(0,x);const bits=dv.getBigUint64(0),e=Number((bits>>52n)&2047n);if(e===2047)throw Error('nonfinite');const m=(bits>>63n?-1n:1n)*((bits&((1n<<52n)-1n))+(e?1n<<52n:0n));const shift=(e||1)-1075+160;if(shift>=0){const a=m<<BigInt(shift);return[a,a];}const d=1n<<BigInt(-shift);return[floor(m,d),ceil(m,d)];}
 const cv=A=>A.map(r=>r.map(enclose)),tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
 function prod(A,B){const C=tr(B);return A.map(r=>C.map(c=>{let l=0n,h=0n;for(let k=0;k<c.length;k++){const [a,b]=r[k],[d,e]=c[k],z=[a*d,a*e,b*d,b*e];let p=z[0],q=p;for(let j=1;j<4;j++){if(z[j]<p)p=z[j];if(z[j]>q)q=z[j];}l+=p;h+=q;}return[floor(l,S),ceil(h,S)];}));}
 function upperSq(A){let s=0n;for(const r of A)for(const [a,b]of r){const m=abs(a)>abs(b)?abs(a):abs(b);s+=m*m;}return ceil(s,S);}
 function sqrtUp(a){const v=a*S;if(!v)return 0n;let x=1n<<BigInt((v.toString(2).length+1)>>1);for(;;){const z=(x+v/x)>>1n;if(z>=x)return x*x===v?x:x+1n;x=z;}}

 const up=(a,b)=>ceil(a*b,S),divUp=(a,b)=>ceil(a*S,b),ident=A=>A.map((r,i)=>r.map(([l,h],j)=>[l-(i===j?S:0n),h-(i===j?S:0n)])),df=(A,B)=>A.map((r,i)=>r.map(([l,h],j)=>[l-B[i][j][1],h-B[i][j][0]])),normF=A=>sqrtUp(upperSq(A));
 function normBound(A){let p=prod(tr(A),A);p=prod(p,p);p=prod(p,p);p=prod(p,p);let u=upperSq(p);for(let k=0;k<5;k++)u=sqrtUp(u);return u;}
 const h=cv(H),ip=cv(P),u=cv(U),r=cv(R),t=cv(I),s0=h.map(row=>row.slice(0,n/2)),def=normF(ident(prod(h,ip))),hprice=divUp(normF(ip),S-def),C=prod(s0,ip.slice(0,n/2)),ct=tr(C),X=ident(C.map((row,i)=>row.map(([l,h],j)=>[l+ct[i][j][0],h+ct[i][j][1]]))),Gerr=normF(ident(prod(tr(u),u))),ra=prod(prod(tr(u),X),u),eta=normF(df(ra,r))+up(2n*up(up(normF(s0),hprice),def),S+Gerr);
 const err=normF(ident(prod(r,t))),nr=normBound(r),ni=divUp(normBound(t),S-err);
 if(Gerr>=S||def>=S||err>=S||up(eta,ni)>=S)throw Error('non-invertible finite complement');
 const truePrice=divUp(nr+eta,S-Gerr),trueNorm=up(S+Gerr,divUp(ni,S-up(eta,ni))),dx=2n*up(up(normF(s0),hprice),def),nx=normBound(X),trueI=divUp(ni,S-up(eta,ni)),di=up(up(ni,trueI),eta)+up(ni,err),xu=prod(X,u),T0=df(X,prod(prod(xu,t),tr(xu)));
 const dt=dx+up(S+Gerr,up(up(dx,trueI),2n*nx+dx)+up(up(nx,nx),di)),high=normBound(T0)+dt;
 const out=x=>{const z=ceil(x*1000000000n,S).toString().padStart(10,'0');return z.slice(0,-9)+'.'+z.slice(-9);};
 return {total:n,opticalHead:U[0].length,complement:n-U[0].length,gramError:out(Gerr),compressionError:out(eta),effectiveInverseUpper:out(truePrice),effectiveNormUpper:out(trueNorm),complementInverseUpper:out(high)};
}