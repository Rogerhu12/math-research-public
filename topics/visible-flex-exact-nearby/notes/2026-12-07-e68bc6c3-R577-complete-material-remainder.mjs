
export function highTail(){
 const U=10n**42n,ceil=(a,b)=>(a+b-1n)/b,q=x=>{const [a,c='0']=(''+x).split('e'),[b,d='']=a.split('.');const m=BigInt(b+d),i=Number(c)-d.length;return i>=0?m*10n**BigInt(i)*U:ceil(m*U,10n**BigInt(-i))};
 const mul=(...a)=>a.reduce((u,v)=>ceil(u*v,U),U),div=(u,v)=>ceil(u*U,v),sq=u=>mul(u,u),root=u=>{let lo=0n,hi=u>U?u:U;while(hi>lo+1n){let t=(hi+lo)/2n;if(t*t>=u*U)hi=t;else lo=t}return hi};
 const pow=(a,n)=>{let b=U;while(n){if(n%2)b=mul(a,b);a=sq(a);n=Math.floor(n/2)}return b};
 const upExp=x=>{let p=U,s=U;for(let i=1;i<=40;i++){p=div(mul(p,x/16n+1n),q(i));s+=p}return pow(s+p,16)};
 const decay=x=>{let p=U,s=U;for(let i=1;i<=80;i++){p=p*(x/8n)/(U*BigInt(i));s+=p}let b=U;for(let i=0;i<8;i++) b=b*s/U;return div(U,b)};
 const show=x=>Number(x)/Number(U);const ep=upExp(q('4.410')),e24=upExp(q('.408')),df=mul(upExp(q('8.82')),q('1.885e-9')),w=q('1.725'),K=q('2.48'),eta=div(q('2.6e-11'),q(16)),g=mul(q('1.234'),eta),g1=mul(q(14),eta),g2=mul(q('2499.092'),eta);
 const z=[2.185e-10,2.318e-7,2.028e-7,4.806e-6,4.396e-6,4.203e-6].map(v=>mul(e24,q(v)));
 const p=mul(ep,q('1.514')),a=mul(ep,q('.514')),wr=q('4.425'),W=mul(upExp(q('8.82')),wr),P=mul(ep,q('2.064'),wr,root(wr)),C=mul(ep,q('3.212'),wr,root(wr)),M=mul(ep,q('.423'),wr,root(wr));
 const scale=mul(q('2.00001'),g),E=U+scale;
 const dW=mul(q(2),z[0])+mul(E,mul(q(2),p,z[1])+mul(q(2),a,z[2])+sq(z[1])+sq(z[2]))+mul(scale,sq(p)+sq(a));
 const dX=mul(scale,P+U)+mul(E,z[3]+mul(g1,p+z[1]));const dC=mul(scale,C+U)+mul(E,z[5]+mul(g1,p+z[1]));const dM=mul(scale,M)+mul(E,z[4]+mul(g1,a+z[2]));const dK=mul(scale,K)+mul(E,g2);
 const dF=mul(P,dC)+mul(C,dX)+mul(dX,dC)+mul(q(2),M,dM)+sq(dM)+mul(K+dK,dW)+mul(dK,W);
 const Wlow=q('.5683')-dW;const n=div(mul(E,sq(w),df+dF),mul(Wlow,root(Wlow)-2n)-2n)+mul(q(30000),q('2.6e-11'));
 const raw=[q('4e-12'),q('1.60e-12')];const fee=J=>{const j=q(J),d=decay(q('.017')),dr=decay(q('.00995')),d1=U-sq(d),d2=U-sq(dr);
 const body=mul(q('2'),root(q('11.971')),n,decay(mul(q('.017'),j)),div(U,root(d1)-2n));
 const edge=mul(q('3.000024'),raw[0]+raw[1],decay(mul(q('.00995'),j)),root(div(j,d2)+div(sq(dr),sq(d2)-2n)));
 return [body,edge,body+edge].map(show)};
 return {ep:show(ep),e24:show(e24),dW:show(dW),Wlow:show(Wlow),dF:show(dF),n:show(n),j2048:fee(2048),j4096:fee(4096),j8192:fee(8192)};
}
console.log(JSON.stringify(highTail()));
