// Positive rational majorants for the normalized R536 nonlinear Dirichlet panels.
const U=10n**36n;
const ceil=(x,y)=>(x+y-1n)/y;
function q(x){
 const [a,ep='0']=String(x).toLowerCase().split('e'),[b,c='']=a.split('.');
 const n=BigInt(b+c),e=Number(ep)-c.length;
 return e>=0?n*10n**BigInt(e)*U:ceil(n*U,10n**BigInt(-e));
}
const add=(...x)=>x.reduce((a,b)=>a+b,0n),mul=(...x)=>x.reduce((a,b)=>ceil(a*b,U),U),
 div=(a,b)=>ceil(a*U,b),sq=x=>mul(x,x),max=(...xs)=>xs.reduce((a,b)=>a>b?a:b),
 show=(x,n=24)=>{const s=10n**BigInt(n),y=ceil(x*s,U);return String(y/s)+'.'+String(y%s).padStart(n,'0');};
export function pricePanels(m,{northSubdivision=1,uniformShell=false}={}){
 const h=div(U,q(northSubdivision===1?1449:2599*northSubdivision)),n=q(3*m),eu=q('1.0014'),u=q('1.002'),w=q('1.723'),w2=q('2.967'),wmin=q('1.59065');
 const phi=m===3?q('2.646'):q('3.874'),p=m===3?q('2.047814e-11'):q('1.857430e-11'),b=m===3?q('2.849424e-12'):q('2.650316e-12'),a=q('2.436718e-12'),hs=q('1.006e-9');
 const x=uniformShell?q('1e-6'):(m===3?q('4.346666e-7'):q('7.301401e-7')),peak=m===3?q('.003953471'):q('.004705223');
 const shape0=sq(div(q(7),q(8192))),shape1=div(q(7),q(8192));
 const g=mul(x,shape0),gp=div(mul(x,shape1),wmin),gpp=div(x,sq(wmin)),e=mul(q('2.00001'),g);
 const al=q('2.319474'),a1=q('.788363'),a2=q('3.131725'),P=q('1.512'),A=q('.513'),K=q('2.477'),F=q('1.885e-9');
 const zz=add(b,mul(x,shape0,al)),zp=add(p,div(mul(x,shape1,al),wmin)),za=add(a,div(mul(x,shape0,a1),wmin));
 const ejj=add(hs,div(mul(x,shape1,al),sq(wmin)),mul(gp,add(P,zp)),e),
   jj=add(ejj,mul(gpp,al)),
   mm=add(hs,div(mul(x,add(shape0,shape1),a1),sq(wmin)),mul(gp,add(A,za))),
   tt=add(hs,div(mul(x,add(mul(shape1,al),mul(shape0,a2))),sq(wmin)),mul(gp,add(P,zp)),e);
 const wb=add(mul(q(2),add(zz,mul(P,zp),mul(A,za))),sq(zp),sq(za),mul(q(2),add(q('1.598'),zz),e));
 // The leading d'' row is separately enclosed on the whole shell, including c=0.
 const rem=add(F,mul(q('1.087'),ejj),mul(q('.059'),tt),mul(q(2),q('.218'),mm),mul(jj,tt),sq(mm),mul(K,wb),mul(gpp,wb));
 const change=add(mul(q(2),zz),mul(add(U,e),add(mul(q(2),P,zp),mul(q(2),A,za),sq(zp),sq(za))),mul(e,q('2.55')));
 const strongAll=mul(q('1.00001'),add(rem,mul(gpp,add(mul(q('1.087'),al),q('4.425')))));
 if(change>q(uniformShell?'4.1e-9':'2.821e-9')||strongAll>q(uniformShell?'2.80e-6':'2.03e-6'))throw Error('true shell coefficient guard');
 const inside=mul(q('1.00001'),add(mul(gpp,peak),mul(q(2),rem),mul(q('4.78'),q(uniformShell?'4.1e-9':'2.821e-9'),q(uniformShell?'2.80e-6':'2.03e-6'))));
 const outside=mul(q(2),add(q('1.825e-8'),F)),start=div(max(inside,outside),q('.10050'));
 const val=div(mul(eu,sq(h)),q(8)),slope=div(mul(eu,h),q(2));
 const tangent=mul(n,val),p1=mul(w,slope),p2=mul(w,tangent),v0=mul(w2,val);
 const ys=mul(u,slope),yc=add(mul(sq(n),val),ys),ym=add(mul(n,slope),mul(u,tangent));
 const scale=q('0.000002'),P1=q('1.513'),A1=q('.514'),K1=q('2.478'),C=q('7.526'),X=q('8.153'),M=q('1.142'),J=q(2);
 const dw=mul(q(2),add(v0,mul(P1,p1),mul(A1,p2))),wq=add(sq(p1),sq(p2));
 const Lw=mul(phi,add(dw,mul(q(2),phi,scale,wq))),LJ=mul(q('4.78'),Lw);
 if(mul(Lw,scale)>q('.0001'))throw Error('support ball');
 const L0=add(mul(X,yc),mul(q(2),M,ym),mul(C,ys),mul(K1,dw)),
   Q0=mul(phi,add(mul(ys,yc),sq(ym),mul(K1,wq))),
   LE=add(L0,mul(q(2),scale,Q0)),emax=add(q(uniformShell?'2.80e-6':'2.03e-6'),mul(scale,add(L0,mul(scale,Q0))));
 const LA=add(mul(C,LJ),mul(phi,yc,add(J,mul(scale,LJ))));
 const contract=div(add(mul(LJ,emax),mul(J,LE),mul(q(2),scale,LA)),q('.10050'));
 if(contract>=U||start+mul(contract,scale)>=scale)throw Error('contraction on declared ball failed');
 const radius=div(start,U-contract);
 const jump=mul(q(2),phi,slope,radius),hxx=mul(phi,radius,add(U,ys)),hxt=mul(phi,radius,ym),htt=mul(phi,radius,yc);
 const oldCone=div(q('1.016'),q('.69023238')),newRatio=q('1.00001'),Mv=mul(phi,ym,radius),Cv=mul(phi,yc,radius),Wdot=mul(Lw,radius);
 const dir=add(mul(div(w,q('.7946')),add(Mv,mul(div(q('1.142'),q('.3879')),Cv))),mul(q('3.091'),add(div(Cv,q('.3879')),div(Wdot,q('1.2628')))));
 const oneFoot=mul(oldCone,q('1.561'),newRatio,dir);
 const extra=div(oneFoot,q('.0064119753'));
 const xtotal=add(extra,m===3?q('4.346666e-7'):q('7.301401e-7'));
 if(northSubdivision!==1&&xtotal>=q('1e-6'))throw Error('old correct physical-order bracket fails');
 const transport=northSubdivision===1?{}:{northSubdivision,parameterWindow:'1e-6',wholePositiveFoot:show(oneFoot),relativeShell:show(extra),absoluteShell:show(xtotal)};
 return {m,...transport,weightedLeadingError:show(mul(gpp,peak)),strongProjectedInside:show(inside),strongProjectedOutside:show(outside),
   contraction:show(contract),accelerationL2:show(radius),radialHessian:show(hxx),mixedHessian:show(hxt),tangentialHessian:show(htt),
   supPhysicalSlopeOverW:show(mul(phi,radius,slope)),maxInteriorJumpOverW2:show(jump),
   supFieldOverW2:show(mul(phi,radius,val)),supportChange:show(mul(Lw,radius))};
}
export const receipt={state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',cells:19601,method:'fixed-endpoint Green on every original cell; physical theta and true W(v) normalization',rows:[pricePanels(3),pricePanels(7)]};
if(import.meta.url===new URL(process.argv[1],'file:').href)console.log(JSON.stringify(receipt,null,2));
