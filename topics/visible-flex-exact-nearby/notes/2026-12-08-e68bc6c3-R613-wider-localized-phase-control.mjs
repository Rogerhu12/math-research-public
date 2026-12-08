/* Compare a wider localized metric direction after a full physical radial correction. */
const U=10n**54n;
function N(x){const [h,d='']=String(x).split('.');return BigInt(h)*U+BigInt(d.padEnd(54,'0'))}
const a=(x,y)=>x+y,m=(x,y)=>(x*y+U-1n)/U,down=(x,y)=>x*y/U;
const d=(x,y)=>(x*U+y-1n)/y;
const sum=(...x)=>x.reduce(a,0n),prod=(...x)=>x.map(N).reduce(m,U);
function verify(){
 const ep=U/(2n**34n),rt=U/(2n**17n);
 const w=N('1.73'),U0=N('1.004'),W=N('.61'),C=N('7.62'),M=N('1.53'),S=N('8.3'),p=N('2.64'),aa=N('.9'),K=N('10'),J=N('2.1');
 const wt=2n*sum(m(p,S),m(aa,M)),wa=2n*sum(m(p,M),m(aa,C)),jt=d(m(prod('1.5','2.1'),wt),W),ja=d(m(prod('1.5','2.1'),wa),W);
 const ct=sum(N('296'),m(U0,S+C),m(K,p)),mt=sum(N('1644'),m(K,aa),2n*m(U0,M));
 const Dt=m(J,ct)+m(C,jt),Zt=m(N('.5'),m(J,wt)),L=m(M,J);
 const Lt=m(J,mt)+m(M,jt),La=m(J,N('296'))+m(M,ja);
 const pt=m(m(w,w),S+U)+m(U0,p),at=m(m(w,w),M)+m(U0,aa);
 const val1=m(J,m(p,C)+m(aa,M));
 const v1t=sum(m(jt,m(p,C)+m(aa,M)),m(J,sum(m(pt,C),m(p,ct),m(at,M),m(aa,mt))));
 const g=d(m(J,m(M,M)+m(7n*U+N('.1'),m(N('23.1'),ep))),N('.4'));
 for(const [x,y] of [[Dt,2600],[Zt,50],[L,3.22],[Lt,3900],[La,800],[val1,46],[v1t,11000],[g,13]])if(x>N(y))throw Error('coefficient '+String(y));
 const M0=N('61'),Ma=1062n*M0,root8=N('2.828428');
 // Positive radial time multiplier inverse >=.4/7.1^(3/2); Z<1.281.
 if(m(N('1.281'),prod('7.1','2.665'))>=m(N('.4'),M0))throw Error('root inverse');
 const p5=m(root8,8n*(m(Dt,M0)+Zt)+3n*sum(2n*m(L,Ma),m(La,M0),val1));
 const a5=m(3n*root8,m(g,Ma)+m(Lt,M0));
 const v5=m(3n*root8,sum(N('1550'),130n*M0,v1t));
 const C5=N('11900000'),C4=N('55');
 if(sum(m(p5,p5),m(a5,a5),m(v5,v5))>=down(C5,C5))throw Error('three slots');
 const v1res=m(prod('.79','2.64','1.12','1.12','2.5'),8n*N('1.00001'));
 if(v1res>C4)throw Error('time trace');
 const readout=d(prod('1.00001','1.003568743','1.005902'),N('3.14159'));
 const scalar=m(readout,N('438.398579')),eta=m(readout,d(N('285.110024'),N('16')));
 if(sum(m(scalar,scalar),m(eta,eta))>=down(N('142'),N('142')))throw Error('complete real phase row');
 const dir=N('0.09813'),rows=N(142),inv=N('4094536292');
 // Actual integrated |exp(I)-1| <= 2*8000*epsilon on this larger support.
 const E=16000n*ep;
 const sig=down(down(N('.94280')+N('.37463'),N('.66110')),U-E)-m(N('.66540'),U+E);
 const reg=down(N('.4774'),sig-16n*m(U+E,m(N('110')+6300n*ep,m(ep,rt))));
 if(reg<dir)throw Error('direct');
 if(8n*(m(M0,M0)+9n*m(m(ep,ep),m(M0,M0)+m(Ma,Ma)))>=down(N('174'),N('174')))throw Error('comparison field');
 const rec=m(N('174'),m(ep,rt)),rhs=m(m(ep,ep),C4+m(C5,rt));
 const feedback=m(rows,rec+m(inv,rhs));
 const pivot=down(dir,rt)-feedback;
 if(pivot<N('.000000460'))throw Error('Schur');
 const Z=d(U+m(rows,inv),N('.000000460'));
 const trueG=rec+m(inv,rhs);
 const bound=Z+inv+m(trueG,Z);
 if(bound>N('1270000000000000000'))throw Error('inverse');
 return Object.fromEntries(Object.entries({p5,a5,v5,C5,directPerRoot:reg,positivePrimalError:rhs,materialResponse:trueG,pivot,wholeInverse:bound}).map(([k,v])=>[k,Number(v)/Number(U)]));
}
console.log(JSON.stringify(verify()));
