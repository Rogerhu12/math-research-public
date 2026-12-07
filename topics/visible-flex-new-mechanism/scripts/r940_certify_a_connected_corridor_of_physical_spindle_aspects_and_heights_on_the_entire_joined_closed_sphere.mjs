// Interval certificate on the joined-sphere cap, for aspect and height rectangles.
// Run with Node from the repository root. The pinned original two-jet interval
// arithmetic is reused without executing its separate fixed-aspect certificate.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const baseFile='topics/visible-flex-new-mechanism/scripts/r940_certify_the_full_spindle_cap_smoothing_and_capsule_support_for_every_height_in_the_meridian_root_bracket.mjs';
const original=readFileSync(baseFile,'utf8');
const raw=Buffer.from(original,'utf8');
const blob=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
if(blob!=='a6f2ca434af4a18d514dc1372107c289b8035771')throw Error('different arithmetic reference '+blob);
const cut=original.indexOf('\nconst R=I(11),h=I(.51)');
if(cut<0)throw Error('original interval arithmetic block missing');
const names=['I','A','N','S','M','rec','V','sca','add','sq','sqrt','invFact',
             'sn','cs','j','jadd','jsub','jc','jm','jf','jin','jat','jas','jsin','jcos','dot','sqsum','cr','zero','one'];
const arithmetic=Function(original.slice(0,cut)+'\nreturn {'+names.join(',')+'}')();
const {I,A,N,S,M,rec,V,sca,add,sq,sqrt,invFact,sn,cs,j,jadd,jsub,jc,jm,jf,
       jin,jat,jas,jsin,jcos,dot,sqsum,cr,zero,one}=arithmetic;
const R=I(11),L=I(3.16),rr=I(.944),pc=I(.64),dx=I(.74),H=I(4.391,4.394),pi=I(3.141592653589792,3.141592653589794);
function test(p,u,alt,h){
const P=j(p,one),U=j(u,zero,one),X=jm(P,jcos(U)),Z=jm(P,jsin(U));
const z2=jc(jm(P,P),I(1/484)),den=jadd(j(one),z2),rv=jin(jc(den,R)),cl=jm(jsub(j(one),z2),jin(den)),u1=jm(X,rv),v=jm(Z,rv);
const lt=jas(v),theta=jat(jm(u1,jin(cl))),la=lt[0],hh=sq(h),sl=sn(la),cc=sqrt(S(one,M(hh,sq(sl)))),cova=cs(la);
const tR=jc(jm(z2,jin(den)),R),cu=jcos(lt),ih=rec(h),dw=S(one,hh),th=theta[0];
let fx=[zero,zero,zero],fy=[zero,zero,zero],ip=[one],tp=[one];
for(let i=1;i<=22;i++){ip.push(M(ip[i-1],ih));tp.push(M(tp[i-1],th))}
for(let k=1;k<=10;k++){let i=2*k,sg=(-1)**k;
  let hx=S(ip[i],one),hy=S(ip[i-1],h);
  for(let j=0;j<=2;j++){
    fx[j]=A(fx[j],sca(M(tp[i+1-j],hx),sg*invFact[i+1-j]));
    fy[j]=A(fy[j],sca(M(tp[i-j],hy),sg*invFact[i-j]));
  }
}
for(const arr of [fx,fy])for(let j=0;j<=2;j++)arr[j]=A(arr[j],I(-1e-16,1e-16));
const ax=jc(jm(cu,jf(theta,...fx)),R),ay=jc(jm(cu,jf(theta,...fy)),R);
const ab=Math.max(Math.abs(la[0]),Math.abs(la[1])),lo=(1-ab*ab/6)**2/6;
const av=M(dw,M(la,sq(la))); const int=M(av,I(lo,1/(3*(cc[0]+cova[0]))));
const dz=V(M(dw,sq(sl)),A(cc,cova));
const ddz=V(M(M(sl,dw),A(one,M(hh,sq(cova)))),M(cc,A(cc,M(hh,cova))));
const xmax=jsub(ax,jc(jm(X,tR),rec(R))),ymax=jadd(jsub(ay,jc(tR,sca(h,2))),j(alt)),zmax=jsub(jc(jf(lt,int,dz,ddz),R),jc(jm(Z,tR),rec(R)));
const tt=jc(jsub(P,j(pc)),rec(dx)),t=tt[0],f=S(one,t),w=jf(tt,M(M(f,sq(f)),add(one,sca(t,3),sca(sq(t),6))),sca(M(sq(t),sq(f)),-30),sca(M(M(t,f),S(one,sca(t,2))),-60));
const W=[jadd(X,jm(w,xmax)),jadd(j(H),jm(w,ymax)),jadd(Z,jm(w,zmax))];
const col=k=>W.map(y=>y[k]);const g=col(0),a=col(1),b=col(2).map(v=>V(v,p)),wno=cr(b,a);const nrm=sqrt(sqsum(wno)),no=wno.map(v=>V(v,nrm));
if(no[1][0]<=0)return false;
const C=g.map((v,i)=>S(v,M(rr,no[i])));
if(sqsum(g)[1]>=4.7089**2||sqsum(C)[1]>=(4.7089-.944)**2||C[1][0]<=3.160001||S(dot(C,no),M(L,no[1]))[0]<=.001)return false;
const G0=sqsum(a),G1=dot(a,b),G2=sqsum(b),B0=dot(no,col(3)),B1=dot(no,col(4).map((v,i)=>V(S(v,b[i]),p))),B2=dot(no,col(5).map((v,i)=>V(A(v,M(p,a[i])),sq(p))));
for(const s of [-1,1]){const r=sca(rr,s),v=A(G0,M(r,B0)),q=A(G2,M(r,B2));
if(v[0]<=0||q[0]<=0||M(v,q)[0]<=sq(A(G1,M(r,B1)))[1])return false}
return true}
function verifyRange(begin,end,h,alt,depthmax=24){
let passed=0,splits=0,depth=0,bad=[];
function recu(i,nv,j,nu){const p=I(.64+.74*i/2**nv,.64+.74*(i+1)/2**nv),phi=M(pi,I(j/2**(nu+1),(j+1)/2**(nu+1)));
let ok=false;try{ok=test(p,phi,alt,h)}catch(e){if(!String(e).includes('interval'))throw e}
if(ok){passed++;depth=Math.max(depth,nv+nu);return}
if(nv+nu>=depthmax){bad.push([i,nv,j,nu]);return}
splits++;
if(nv<=nu+1){recu(2*i,nv+1,j,nu);if(!bad.length)recu(2*i+1,nv+1,j,nu)}else{recu(i,nv,2*j,nu+1);if(!bad.length)recu(i,nv,2*j+1,nu+1)}
}
for(let i=begin;i<end;i++)for(let j=0;j<8;j++){recu(i,3,j,3);if(bad.length)return {passed,splits,depth,bad}}
return {passed,splits,depth,bad}}


// Exact decimal numerators. Aspects have denominator 100 and heights 100000.
const boxes=[[50,52,8212,8684],[52,54,8041,8513],[54,56,7869,8342],[56,58,7729,8170],[58,60,7621,8030],[60,62,7513,7922],[62,64,7404,7814],[64,66,7296,7705],[66,68,7188,7597],[68,70,7139,7488],[70,72,7090,7440],[72,74,7041,7391],[74,76,6992,7342],[76,78,6944,7293],[78,80,6895,7245],[80,82,6846,7196],[82,84,6797,7147],[84,86,6748,7098]];
let total=0;
for(const [a,b,c,e] of boxes){
  const aspect=I(a/100,b/100),height=I(c/100000,e/100000);
  const leaves=[];let maxDepth=0;
  for(let i=0;i<8;i++){
    const result=verifyRange(i,i+1,aspect,height,23);
    if(result.bad.length)throw Error(JSON.stringify({a,b,c,e,radialEighth:i,...result}));
    leaves.push(result.passed);
    maxDepth=Math.max(maxDepth,result.depth);
  }
  total+=leaves.reduce((x,y)=>x+y,0);
  console.log(JSON.stringify({aspectNumerators:[a,b],heightNumerators:[c,e],leaves,maxDepth}));
}
console.log(JSON.stringify({rectangles:boxes.length,totalLeaves:total,unresolved:0,reach:.944,diameterUpper:9.418,panelRadius:.943}));
