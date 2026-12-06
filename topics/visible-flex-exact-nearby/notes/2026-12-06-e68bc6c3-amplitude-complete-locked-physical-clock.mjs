import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {correctPhysicalScalarConstant,certifyOddEndpoint,certifyInputLabelClock,lowerPhysicalQ128} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const {I,as,ONE,add,sub,mul,div,qr,absTop,neg,one,zero,two,cd,fd,max,min,sq,ex,scalar,upper}=pairedFieldPrimitives(),
 p=(a,b)=>cd(a*b,ONE),point=x=>[x,x],low=lowerPhysicalQ128;
function size(U,r,d=0,osc=false){let a=osc||d?0n:absTop(U[0]);for(let j=1;2*j<U.length;j++){const n=BigInt(j),z=2n*(absTop(U[2*j])+absTop(U[2*j+1]));a+=p(z*n**BigInt(d),ex(scalar(r,j))[1]);}return a;}
function label(H,height){let a=0n,b=0n;for(let j=1;j<=H.length;j++){const n=BigInt(j),z=3n*n*absTop(as(H[j-1])),q=p(z,ex(point(n*height))[1]);a+=q;b+=q*n;}return {lower:ONE-a,upper:ONE+a,dev:a,second:b};}
export function lockedPhysicalClock(flow,label0,{strip='.004',extent='.00000001',grid=8192}={}){
 const {endpoint:U,tangentEndpoint:Z,prices:P}=flow,r=I(strip),fullExtent=I(extent)[1],K=U.length/2-1,zeta=mul(as(.43),ex(r))[1];
 let tail=ONE;for(let j=0;j<=K;j++)tail=p(tail,zeta);tail=cd(2n*tail*ONE,BigInt(K+1)*(ONE-zeta));
 const fit=correctPhysicalScalarConstant(U,Z,label0),H=fit.coefficients,C=as(fit.scalarConstant),absC=absTop(C),
  Y=U.map((v,i)=>add(v,mul(C,Z[i]??zero))),Zb=size(Z,r),Zosc=size(Z,r,0,true),Z0=size(Z,zero),Zosc0=size(Z,zero,0,true),zd=size(Z,r,1),
  maxDY=P.upperY+p(fullExtent,P.tangentY),m=P.lower-p(fullExtent,P.tangentY),maxH=label(H,p(r[1],maxDY)+I('.0000001')[1]),hReal=label(H,0n),
  bound=c=>P.base+tail+p(c,P.first)+p(p(c,c),P.second),ec=bound(absC),opts={outer:'.04',n:1536,N:grid,m:6144},
  rc=certifyOddEndpoint(Y,H,0,{...opts,strip:'0'}),cc=certifyOddEndpoint(Y,H,0,{...opts,strip}),
  centerErrReal=as(rc.fullEvenDefect)[1]+p(hReal.upper,ec),slope=p(I('.6659933')[0],hReal.lower)-1n;
 if(slope<=0n)throw Error('real label orientation');
 const dC=cd(centerErrReal*ONE,slope)+1n,bracket=absC+dC<=fullExtent,
  wide=bound(min(fullExtent,absC+dC)),T=certifyInputLabelClock(Y,H,{strip,N:2048}),mt=as(T.realPartInputClockDerivativeLower)[0],
  e0=as(cc.fullEvenDefect)[1],e0r=as(rc.fullEvenDefect)[1],e1=Zosc+p(maxH.dev,Zb),e1r=Zosc0+p(hReal.dev,Z0),
  e2=cd(p(maxH.second,p(Zb,Zb)),2n),e2r=cd(p(hReal.second,p(Z0,Z0)),2n),
  nc=e0+p(dC,e1)+p(p(dC,dC),e2)+p(maxH.upper,wide),nr=e0r+p(dC,e1r)+p(p(dC,dC),e2r)+p(hReal.upper,wide),
  tu=p(maxH.upper,p(dC,Zb)+wide),direct=e0+tu,trueDef=min(direct,nc+nr),
  corridor=fd(m*r[0],ONE)-wide-p(dC,Zb),r0=min(fd(mt*r[0],ONE),fd(maxH.lower*corridor,ONE)-e0)-I('.00000000000001')[1],
  margin=max(I('.0000001')[1],4n*tu),rTrue=r0-margin,
  clockRealLoss=r0>margin&&margin>tu?cd(2n*tu*ONE,margin):ONE;
 const success=bracket&&wide<=I('.0000001')[0]&&rTrue>=I('.0006')[1]&&trueDef<I('.000000001549')[0]&&maxH.lower>0n&&m>0n;
 return {requiresTrueRotationBracket:true,completeRealRotationBracket:bracket,finalPhysicalC:fit.scalarConstant,halfWidth:upper(dC),
  baseResidual:upper(P.base+tail),linearParameterResidual:upper(P.first),quadraticParameterResidual:upper(P.second),fullResidualAtPhysicalParameter:upper(wide),
  uncenteredE0:upper(e0),nonconstantE1:upper(e1),nonconstantE2:upper(e2),realE0:upper(e0r),realNonconstantE1:upper(e1r),realNonconstantE2:upper(e2r),
  cDerivativeMeanRemoved:Number(Z[0][0]+Z[0][1])/2/Number(ONE),nonconstantStrip:upper(nc),nonconstantReal:upper(nr),directStrip:upper(direct),lockedStripDefect:upper(trueDef),
  finiteMaterialStrip:strip,uniformMaterialRealDerivativeLower:low(m),clockFiniteDerivativeLower:low(mt),
  outputLabelStripDerivativeLower:low(maxH.lower),outputLabelStripDerivativeUpper:upper(maxH.upper),clockChangeInNormalizedU:upper(tu),
  trueClockPreimageStrip:low(rTrue),lowerOfTrueOverFiniteClock:low(ONE-clockRealLoss),
  sufficientR509:success,finiteContour:cc,realContour:rc,fitHistory:fit.history,physicalOutputLabel:H};
}