'use strict';
// Scalar uniform proof at all amplitudes, longitudes and phases of six identical smooth packets.
function verify(cfg) {
 const D=10n**20n,fl=(a,b)=>{let k=a/b;return k-(a<0n&&a%b!==0n?1n:0n);},up=(a,b)=>-fl(-a,b);
 const conv=z=>{const [a,b='1']=String(z).split('/');return up(BigInt(a)*D,BigInt(b));};
 const mul=(...z)=>z.reduce((a,b)=>up(a*b,D),D),div=(a,b)=>up(a*D,b),sq=a=>mul(a,a),cube=a=>mul(a,a,a);
 const T=conv('83/2000'), W=conv('1/100'), mu=conv(cfg.meanP), P=conv(cfg.slopeP), qlo=BigInt(cfg.q[0])*D/BigInt(cfg.q[1]);
 const [a1,a2,a3]=cfg.a.map(conv), one=D,cos=one-up(sq(T),2n);
 const N=[up(mul(sq(T),mu),4n),up(mul(sq(T),mu),2n),up(mul(sq(T),mu),2n),up(3n*mul(sq(sq(T)),mu),8n)];
 const denom=qlo*cos/D,den12=div(up(sq(T),2n),cos),den3=div(up(3n*sq(sq(T)),8n),cos);
 const B=[div(N[0],denom)];
 B.push(div(N[1],denom)+mul(B[0],den12));
 B.push(div(N[2],denom)+mul(2n*B[1]+B[0],den12));
 B.push(div(N[3],denom)+mul(3n*(B[2]+B[1]),den12)+mul(B[0],den3));
 const [b,ba,baa,baaa]=B,L=one+b,curl=mul(T,P);
 const y1=mul(3n*W,ba+mul(L,sq(T))),y2=mul(3n*W,baa+mul(2n*ba+L,sq(T))),y3=mul(3n*W,baaa+mul(3n*(baa+ba),sq(T))+mul(L,sq(sq(T))));
 const z1=mul(T,W,mu)+mul(3n*W,T,b+up(sq(T),2n)+ba),z2=mul(3n*W,mul(baa+2n*ba,T)+mul(L,cube(T)));
 const z3=mul(3n*W,mul(baaa+3n*baa,T)+mul(3n*ba+L,cube(T)));
 const cy1=ba+mul(L,sq(T)),cz1=mul(ba+L,T),cy2=baa+mul(2n*ba+L,sq(T)),cz2=mul(baa+2n*ba,T)+mul(L,cube(T));
 const Qy=mul(L,y1+mul(T,z1)),Qay=mul(L,y2+mul(T,z2))+mul(y1,cy1)+mul(z1,cz1);
 const Qaay=mul(L,y3+mul(T,z3))+2n*(mul(y2,cy1)+mul(z2,cz1))+mul(y1,cy2)+mul(z1,cz2);
 const Q=mul(3n*W,Qy),Qa=mul(3n*W,Qay),Qaa=mul(3n*W,Qaay);
 const ly=mul(4n*b,P),Qyy=mul(L,ba)+mul(ly,y1+mul(T,z1))+mul(L,curl,mul(T,y1)+z1);
 const xdev=mul(a2,Q)+mul(sq(a1),Qa),xmin=one-xdev,xy=mul(a1,Qy);
 const det=fl(xmin*cos,D)-mul(xy,a1,y1);
 if(det<=0n)throw Error('Jacobian lower bound');
 const nx=div(mul(a1,L,mul(T,y1)+z1),det),ny=div(T+mul(xy,nx),cos);
 const xxx=mul(a3,Q)+3n*mul(a1,a2,Qa)+mul(cube(a1),Qaa),xxy=mul(a2,Qy)+mul(sq(a1),Qay);
 const Hxx=mul(nx,xxx)+mul(ny,mul(a2,y1)+mul(sq(a1),y2))+mul(a2,z1)+mul(sq(a1),z2);
 const Hxy=mul(nx,xxy)+mul(a1,mul(ba,xy,nx)+mul(L,T));
 const Kyy=curl+mul(nx,a1,Qyy)+mul(ly,xy,nx);
 const Hyy=mul(Kyy,sq(L)+sq(xy)), mixed=mul(xdev,xy),vmin=xmin-mul(mixed,xy);
 const Kxx=div(Hxx+2n*mul(mixed,Hxy)+mul(sq(mixed),Hyy),fl(vmin*vmin,D)),Kxy=div(Hxy+mul(mixed,Hyy),vmin);
 const curv=conv('9345/1000');
 if(curv<=Kxx||curv<=Kyy||fl((curv-Kxx)*(curv-Kyy),D)<=sq(Kxy))throw Error('curvature '+[Kxx,Kxy,Kyy].map(x=>Number(x)/Number(D)));
 if(nx>conv('24/10000')||ny>conv('43/1000')||conv('374/1000')+mul(a1,Q)>conv('38/100'))throw Error('support '+[nx,ny].map(x=>Number(x)/Number(D)));
 const values={det,nx,ny,Kxx,Kxy,Kyy,Hxx,Hxy,xdev,xy,y1,z1,Q,Qa,Qaa,xxx};
 return Object.fromEntries(Object.entries(values).map(([k,v])=>[k,String(v)]));
}

function actual(){
 // p is symmetric. On either linear ramp, v in [.3,.7] gives p=(v-.02)/.96.
 // 2*.47*.4*4*(7/24)*(17/24) > 1/4, and int p = .53 by symmetry.
 // Physical-y p'<=1/(.01*.47*.96)<222.
 const role={a:[8,62,8657],meanP:'53/100',q:[1,4],slopeP:'222'};
 const L=266n,J=2877n;
 if(465n*1000n*12500n>=8n*L*J*1000n ||
    1000n**2n*12500n>=62n*L*L*J ||
    75n*1000n**3n*12500n>=2n*8657n*L**3n*J ||
    100n*100n*100n>=222n*47n*96n ||
    2n*47n*4n*4n*7n*17n*4n<=100n*10n*24n*24n)
   throw Error('profile derivative constants');
 return {source:'six-packet theta=83/2000,w=1/100,L=133/500,J=2877/12500',
         bound:role,denominator:'100000000000000000000',...verify(role)};
}
if(typeof module!=='undefined'&&module.exports){
 module.exports={verify,actual};
 if(require.main===module)console.log(JSON.stringify(actual()));
}
