/** Genuine physical scalar-constant shooting from a certified base/tangent material flow.
 * An exact rotation is bracketed using real signs. The whole complex defect
 * stays a distinct (and generally stricter) test on the same physical interval. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {correctPhysicalScalarConstant,certifyOddEndpoint,certifyInputLabelClock,contourPrimitives} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const {ONE,I,as,add,sub,mul,div,qr,absTop,neg,one,zero,two,cd,fd,max,min,sq,ex,scalar,upper}=pairedFieldPrimitives();
const {pi,trig,harmonics}=contourPrimitives(),p=(x,y)=>cd(x*y,ONE),point=x=>[x,x],lower=x=>Number(x)/Number(ONE)-Math.abs(Number(x)/Number(ONE))*2**-48-1e-32;
function terminalColumn(Z,strip,N=1024){
 const k=Z.length/2-1;let maxReal=-(1n<<390n),minReal=1n<<390n,second=0n,growth=absTop(Z[0]),der=0n;
 for(let j=1;j<=k;j++){const v=2n*(absTop(Z[2*j])+absTop(Z[2*j+1])),n=BigInt(j),s=p(v,ex(scalar(strip,j))[1]);
  second+=v*n*n;growth+=s;der+=s*n;}
 for(let i=0;i<N;i++){const [co,si]=harmonics(k,...trig(mul(pi,qr(BigInt(2*i),BigInt(N)))));let x=Z[0];
  for(let j=1;j<=k;j++)x=add(x,scalar(sub(mul(Z[2*j],co[j]),mul(Z[2*j+1],si[j])),2));
  maxReal=max(maxReal,x[1]);minReal=min(minReal,x[0]);}
 const loss=p(second,div(sq(div(pi,I(N))),two)[1]);return {min:minReal-loss,max:maxReal+loss,growth,der};
}
function labelDerivative(H,height){let a=0n,b=0n;for(let i=0;i<H.length;i++){const j=BigInt(i+1),g=p(3n*j*absTop(as(H[i])),ex(scalar(point(height),i+1))[1]);a+=g;b+=j*g;}
 return {lower:ONE-a,upper:ONE+a,second:b};}
export function bracketTrueScalarConstant(flow,label,{strip='.004',gridN=16384,extent='0.00000001'}={}){
 const {endpoint:U,tangentEndpoint:Z,prices:P}=flow,k=U.length/2-1,r=I(strip),topRate=mul(as(.43),ex(r)),tr=topRate[1];
 let term=ONE;for(let j=0;j<=k;j++)term=p(term,tr);const top=cd(2n*term*ONE,BigInt(k+1)*(ONE-tr)),
  fit=correctPhysicalScalarConstant(U,Z,label),H=fit.coefficients,c=as(fit.scalarConstant),amount=absTop(c),
  Y=U.map((v,i)=>add(v,mul(c,Z[i]||zero))),data=certifyOddEndpoint(Y,H,0,{strip,outer:'.04',n:2048,N:gridN,m:12288}),
  baseClock=certifyInputLabelClock(Y,H,{strip,N:1024}),z=terminalColumn(Z,r),hReal=labelDerivative(H,0n),
  hemi=z.max<0n?-z.max:z.min>0n?z.min:0n,d0=as(data.fullEvenDefect)[1],
  slope=fd(hemi*hReal.lower,ONE),budget=x=>P.base+top+p(x,P.first)+p(p(x,x),P.second);
 if(hemi<=0n||slope<=0n)throw Error('a signed physical endpoint parameter has not been certified');
 let half=1n,wideBudget=null,encl=I(extent)[0],realSigns=false;
 for(let i=0;i<12;i++){wideBudget=budget(amount+half);const need=d0+p(hReal.upper,wideBudget);
  if(fd(half*slope,ONE)>need){realSigns=true;break;}half=cd(2n*need*ONE,slope)+1n;if(amount+half>encl)break;}
 if(amount+half>encl)realSigns=false;
 const Y1=P.upperY+p(amount+half,P.tangentY),Z1=z.der,
  Ymin=P.lower-p(amount+half,P.tangentY),yRadius=p(r[1],Y1),hc=labelDerivative(H,yRadius),pathH=labelDerivative(H,I('.00073')[1]),
  clockChange=p(half,p(hc.second,p(z.growth,Y1))+p(hc.upper,Z1)),inputClock=as(baseClock.realPartInputClockDerivativeLower)[0]-I('0.00000000000005')[1]-clockChange,
  Ecenter=d0+p(half,p(hc.upper,z.growth)),trueDefect=Ecenter+p(I('1.17')[1],wideBudget),
  bootstrap=realSigns&&fd(Ymin*r[0],ONE)>I('.00073')[1]&&inputClock>I('.16')[1]&&fd(inputClock*r[0],ONE)>I('.0006')[1]&&pathH.lower>I('.848')[1]&&pathH.upper<I('1.17')[0]&&wideBudget<I('0.000000000001')[0];
 return {target:fit.target,scalarCenter:fit.scalarConstant,halfWidth:upper(half),physicalParameterBracketQ128:[(c[0]-half).toString(),(c[1]+half).toString()],
  completeRealOppositeSigns:realSigns,remainingPhysicalRadius:upper(wideBudget),fullTrueEvenDefect:upper(trueDefect),wholeBootstrap:bootstrap,
  meetsTranslatedKAMThreshold:bootstrap&&trueDefect<I('0.000000000000610')[0],baseEndpoint:data,inputClock:baseClock,fullNeighborClockLower:lower(inputClock),
  wholeMaterialDerivativeLower:lower(Ymin),terminalColumnReal:[lower(z.min),Number(z.max)/Number(ONE)+Math.abs(Number(z.max)/Number(ONE))*2**-48+1e-32],
  minimalRealParameterSlope:lower(slope),stripParameterNorm:upper(z.growth),outputLabelDerivativeLower:lower(pathH.lower),outputLabelDerivativeUpper:upper(pathH.upper),
  terminalFourierTail:upper(top),fitHistory:fit.history,finalLabel:H};
}
