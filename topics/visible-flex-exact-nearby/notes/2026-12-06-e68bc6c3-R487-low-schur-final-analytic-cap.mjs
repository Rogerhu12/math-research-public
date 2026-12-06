import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,one,two,zero,add,sub,mul,div,sq,neg,hull,absTop,ep,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const z=(x+n/x)>>1n;if(z>=x)return x;x=z;}}
const rt=z=>[isq(z[0]*ONE),isq(z[1]*ONE)+1n],iv=(a,b)=>[I(a)[0],I(b)[1]],abs=a=>[0n,absTop(a)],hi=a=>upper(a[1]),lo=a=>Number(a[0])/2**128*(1-4e-15)-1e-15;
export function genuineAnalyticCap(north){
 const cutT=I(north?'.000139510':'.001181174'),x=I(north?'.000141040':'.001194127'),cutD=mul(I('.000343201'),x),beta=mul(I('1.0315'),x),
  w=north?iv('.0097332741','.0097333034'):ep(I(-4)[0]),rho=north?rt(sub(one,sq(iv('.9999809303','.9999809304')))):mul(I('.998'),w),u=rt(sub(one,sq(rho))),
  H=north?div(rt(I('.835')),iv('1.44016','1.44018')):I('.998'),dy=north?iv('2.10326932','2.10326933'):iv('2.10317548','2.10317550'),invd=div(one,dy),
  r=I(north?'.00030':'.0025'),deltaC=north?I('.000022'):zero,densityError=north?I('.00005'):zero,c=I('.9997'),L=div(w,c),
  deltaA=mul(x,add(I('.013'),cutD)),rmean=div(add(neg(mul(w,invd)),mul(rho,add(one,[-deltaA[1],deltaA[1]]))),u),dphi=div(cutT,I('2.0003')),phi=div(dphi,I(3)),
  cutXi=add(abs(rmean),add(mul(rho,dphi),add(mul(mul(u,rho),phi),div(mul(rho,mul(beta,add(one,cutD))),I(3))))),shape=div(mul(H,add(one,deltaC)),sub(one,r)),angle=mul(shape,L),ex=[ep(angle[0])[0],ep(angle[1])[1]],em=div(one,ex),ch=div(add(ex,em),two),sh=div(sub(ex,em),two),
  d=add(mul(cutD,ch),add(mul(cutXi,sh),mul(add(one,div(invd,shape)),sub(ch,one)))),R=div(add(deltaC,add(r,sq(r))),sub(one,r)),shapeError=add(densityError,R),
  X=mul(L,add(abs(sub(H,invd)),add(mul(H,shapeError),mul(shape,d)))),z=div(X,sub(one,d)),factor=rt(sub(one,sq(z))),bel=sq(div(z,add(one,factor))),
  rdev=add(d,mul(add(one,d),sub(one,factor))),tangent=mul(dy,X),rtrue=mul(dy,[sub(one,rdev)[0],add(one,rdev)[1]]),
  EA=sub(div(add(one,shapeError),sq(sub(one,d))),one),P=div(mul(two,mul(H,sq(w))),mul(dy,mul(sq(sub(one,d)),sub(one,d)))),
  YY=add(EA,div(P,mul(I(4),sq(c)))),NN=add(EA,div(P,mul(two,c))),NY=add(EA,div(P,mul(mul(two,c),rt(mul(two,c))))),DN=add(NN,div(sq(NY),sub(one,YY))),astar=div(H,sq(dy)),Lambda=mul(astar,DN),cond=div(add(mul(I(4),bel),mul(two,sq(bel))),sub(one,sq(bel)));
 if(YY[1]>=ONE||d[1]>=I('.01')[0]||z[1]>=I('.01')[0])throw Error('genuine complex cap chart exhausted');
 return {side:north?'north':'south',cutTangentialRelativeUpper:hi(cutXi),completeHOverD0Deviation:hi(d),intersectionNormalLength:hi(angle),wholeTangentialRelativeWithOutwardDecay:hi(X),PPlusAAbsoluteWithOutwardDecay:hi(tangent),realRadiusRange:[lo(rtrue),hi(rtrue)],relativeAnalyticRadiusDeviation:hi(rdev),realRadiusComplexModulusLower:lo(mul(dy,sub(one,rdev))),beltramiWienerWithDoubleOutwardDecay:hi(bel),conductivityColumnWienerDifferenceWithDoubleOutwardDecay:hi(cond),complexPrincipalError:hi(EA),potentialAmplitude:hi(P),zeroTraceError:hi(YY),mixedError:hi(NY),harmonicError:hi(NN),fullComplexCapDNRelativeError:hi(DN),fullComplexCapDNAbsoluteError:hi(Lambda)};
}
export function trueCapFar(m=46,n=2048){
 if(n<200||m<0||m>=n)throw Error('positive separated angular blocks required');
 function power(a,k){let v=one;while(k>0){if(k%2)v=mul(v,a);k=Math.floor(k/2);if(k)a=sq(a);}return v;}
 const q=div(I(100),I(101)),tail=mul(power(q,n+1-m),rt(add(one,power(q,4*m)))),cap=I('.000797577'),trace=I('1.000016'),far=mul(mul(trace,cap),tail),loss=mul(I(1+3*(n+1)),far);
 return {m,n,fullSphereGenuineCapFeedback:hi(far),oneDerivative:hi(loss)};
}
if(process.argv[1]?.endsWith('R487-low-schur-final-analytic-cap.mjs'))console.log(JSON.stringify({caps:[genuineAnalyticCap(false),genuineAnalyticCap(true)],tails:[trueCapFar(46,2048),trueCapFar(46,4096)]},null,2));
