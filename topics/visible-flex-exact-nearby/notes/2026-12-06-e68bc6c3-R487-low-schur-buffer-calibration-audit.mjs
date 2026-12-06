export function calibratedBufferResidual(H,L,low,high,X,head,halfwidth){
 const S=1n<<160n,n=H.length,dv=new DataView(new ArrayBuffer(8)),abs=x=>x<0n?-x:x;
 const floor=(x,y)=>x/y-((x<0n&&x%y)?1n:0n),ceil=(x,y)=>-floor(-x,y);
 function enclose(x){dv.setFloat64(0,x);const bits=dv.getBigUint64(0),e=Number((bits>>52n)&2047n);if(e===2047)throw Error('nonfinite');const m=(bits>>63n?-1n:1n)*((bits&((1n<<52n)-1n))+(e?1n<<52n:0n));const shift=(e||1)-1075+160;if(shift>=0){const a=m<<BigInt(shift);return[a,a];}const d=1n<<BigInt(-shift);return[floor(m,d),ceil(m,d)];}
 const cv=A=>A.map(r=>r.map(enclose)),tr=A=>A[0].map((_,i)=>A.map(r=>r[i]));
 function prod(A,B){const C=tr(B);return A.map(r=>C.map(c=>{let l=0n,h=0n;for(let k=0;k<c.length;k++){const [a,b]=r[k],[d,e]=c[k],z=[a*d,a*e,b*d,b*e];let p=z[0],q=p;for(let j=1;j<4;j++){if(z[j]<p)p=z[j];if(z[j]>q)q=z[j];}l+=p;h+=q;}return[floor(l,S),ceil(h,S)];}));}
 function upperSq(A){let s=0n;for(const r of A)for(const [a,b]of r){const m=abs(a)>abs(b)?abs(a):abs(b);s+=m*m;}return ceil(s,S);}
 function sqrtUp(a){const v=a*S;if(!v)return 0n;let x=1n<<BigInt((v.toString(2).length+1)>>1);for(;;){const z=(x+v/x)>>1n;if(z>=x)return x*x===v?x:x+1n;x=z;}}

 const id=A=>A.map((r,i)=>r.map(([l,h],j)=>[l-(i===j?S:0n),h-(i===j?S:0n)])),diff=(A,B)=>A.map((r,i)=>r.map(([l,h],j)=>[l-B[i][j][1],h-B[i][j][0]])),nf=A=>sqrtUp(upperSq(A)),h=cv(H),l=cv(L),x=cv(X),he=cv(head),s=h.map(r=>r.slice(0,n/2)),t=h.map(r=>r.slice(n/2)),sub=(I,J)=>I.map(i=>J.map(j=>l[i][j])),a=sub(low,low),b=sub(high,low),d=sub(high,high);
 const frameError=nf(id(prod(tr(s),s)))+nf(id(prod(tr(t),t)))+nf(diff(diff(prod(s,tr(s)),prod(t,tr(t))),l)),res=diff(b,prod(d,x)),sform=diff(diff(a,prod(tr(b),x)),prod(tr(x),res)),price=nf(diff(sform,he));
 let omit=0n;for(let i=0;i<d.length;i++){let sum=0n;for(let j=0;j<d.length;j++)if(Math.abs(i-j)>halfwidth){const v=d[i][j],p=abs(v[0]),q=abs(v[1]);sum+=p>q?p:q;}if(sum>omit)omit=sum;}
 const show=q=>Number(ceil(q*1000000000000n,S))/1e12;
 return {frameError:show(frameError),dropRowSum:show(omit),residualUpper:show(nf(res)),xBound:show(nf(x)),headRoundoff:show(price)};
}