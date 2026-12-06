import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,absTop,cd,max,min,ep,upper}=pairedFieldPrimitives();
const q=x=>I(x)[1],mx=(a,b)=>cd(a*b,ONE),dv=(a,b)=>cd(a*ONE,b),root=x=>{let y=1n<<BigInt(Math.ceil((x*ONE).toString(2).length/2));for(;;){let z=(y+(x*ONE)/y)>>1n;if(z>=y)return y+1n;y=z;}},pow=(x,n)=>{let y=ONE;for(let j=0;j<n;j++)y=mx(y,x);return y;};
const scalar=(size)=>({n:size,d:0n,i:0n}),shift=(size,d,i)=>({n:size,d,i}),add=(x,y)=>({n:x.n+y.n,d:x.d+y.d,i:x.i+y.i}),mult=(x,y)=>({n:mx(x.n,y.n),d:mx(x.n,y.d)+mx(y.n,x.d)+mx(x.d,y.d),i:mx(x.n,y.i)+mx(y.n,x.i)+min(mx(x.d,y.i),mx(y.d,x.i))});
const scaled=(f,c)=>mult(f,scalar(c)),larger=(a,b)=>({n:max(a.n,b.n),d:max(a.d,b.d),i:a.i+b.i}),out=x=>({upperBefore:upper(x.n),changeUniform:upper(x.d),changeIntegral:upper(x.i)});
export function pricePhysicalTransfer(first,second,column,{wideControl=false,complex=true}={}){
 if(first.price.firstDegree!==64||first.price.secondDegree!==96||second.price.firstDegree!==96||second.price.secondDegree!==96||first.price.strip!=='.045'||second.price.strip!=='.045'||first.timeSHA!==second.timeSHA)throw Error('wrong transfer inputs');
 const D=first.states[0],N=second.states[2],duration=q(12),support=q('2.11'),phaseWidth=q('1.435'),deta=wideControl?q('.00001')+absTop(as(D.eta)):absTop([as(N.eta)[0]-as(D.eta)[1],as(N.eta)[1]-as(D.eta)[0]]),dl=wideControl?q('.000103'):absTop(as(N.lambda)),E=mx(q('1.235'),deta)+dl,EU=mx(q('13.261'),deta)+5n*dl,oneScale=ep(E)[1]-ONE,twoScale=ep(2n*E)[1]-ONE,bridgeInv=dv(ONE,q('.9988')-1n),baseW=q('1.721'),baseP=q('1.510'),baseA=q('.511'),
 B0={ss:q('8.150'),tt:q('7.524'),st:q('1.140')},k0=q('9.512'),K0=q('9.55'),res={};
 function field(key,base=0n,polar=false){const group=polar?'polar':'whole';return shift(base,as(first.price[group][key])[1]+as(second.price[group][key])[1],as(first.price.integral[key])[1]+as(second.price.integral[key])[1]);}
 const uCost=(base)=>mx(mx(ep(2n*E)[1],EU),mx(base,bridgeInv)),metricDiff=(base,price,len)=>shift(0n,mx(base,price),mx(mx(base,price),len));
 const p=add(field('pW',baseP),metricDiff(baseP,oneScale,duration)),a=add(field('aW',baseA),metricDiff(baseA,oneScale,duration)),v=field('v'),
 WW=add(scaled(v,2n*ONE),add(mult(p,p),mult(a,a)));WW.n=q('7');
 const oldW=(complex?q('.5692699'):q('.6319375'))-1n,oldT=(complex?q('.2436396'):q('.3886175'))-1n,newW=oldW-WW.d,newT=oldT;
 if(newW<=0n)throw Error('positive real W bound exhausted');
 const B={};for(const k of ['ss','st','tt']){
  const b=B0[k],extra=uCost(k==='st'?baseA:baseP),s=metricDiff(b+(k==='st'?0n:ONE),twoScale,duration);
  B[k]=add(add(field(k,b),s),shift(0n,extra,mx(extra,support)));}
 const Tlower=newT-B.tt.d;if(Tlower<=0n)return {certifiedWLower:Number(newW)/2**128*(1-4e-15)-1e-15,changeW:out(WW),BttHypothesisExhausted:true};
 function invW(k){const ini=pow(dv(ONE,root(oldW)-2n),k),du=mx(q(String(k/2)),pow(dv(ONE,root(newW)-2n),k+2));return shift(ini,mx(du,WW.d),mx(du,WW.i));}
 const iW=invW(1),iW3=invW(3),iW5=invW(5),iT0=dv(ONE,oldT),iTscale=mx(iT0,dv(ONE,Tlower)),iT=shift(iT0,mx(B.tt.d,iTscale),mx(B.tt.i,iTscale));
 const w2=add(scalar(mx(baseW,baseW)),metricDiff(mx(baseW,baseW),twoScale,duration)),ks=shift(k0,mx(deta,BigInt(column.maxSlope))+43n*dl,mx(deta,BigInt(column.absoluteDerivativeIntegral))+mx(mx(43n*dl,phaseWidth),ONE)),
 kratio=mx(ep(2n*E)[1],mx(bridgeInv,bridgeInv)),K=add(shift(K0,mx(ks.d,kratio),mx(ks.i,kratio)),metricDiff(K0,twoScale,duration)),
 TT=mult(B.st,B.st),det=add(mult(B.ss,B.tt),TT),Vc=add(scaled(mult(mult(w2,det),iW5),3n*ONE),mult(ks,iW3)),sqrtP=root(q(7)+WW.d),slopeW=mx(q('1.5'),sqrtP),W32=shift(mx(q(7),root(q(7))),mx(slopeW,WW.d),mx(slopeW,WW.i));
 const ca=mult(W32,iT),cb=mult(B.st,iT),un=mult(add(B.ss,mult(TT,iT)),iW3),fix=mult(mult(K,iT),iW),cdiff=larger(un,fix);
 const ass=mult(B.tt,iW3),ast=mult(B.st,iW3),att0=mult(B.ss,iW3),att1=add(mult(mult(TT,iT),iW3),fix),att=larger(att0,att1);
 res.admittance={a:out(ca),b:out(cb),d:out(cdiff),Vconformal:out(Vc)};res.divergenceForm={ss:out(ass),st:out(ast),tt:out(att)};
 res.curvature={conformal:out(ks),physical:out(K)};res.delta={W:out(WW),Bss:out(B.ss),Bst:out(B.st),Btt:out(B.tt)};
 const down=x=>Number(x)/2**128*(1-4e-15)-1e-15;
 const polarDelta={};for(const k of ['ss','tt','st']){const b=B0[k],fig=field(k,b,true);polarDelta[k]=fig.d+mx(b+(k==='st'?0n:ONE),twoScale);}
 const Ps=(q('1.2496738')-1n)-polarDelta.ss,Pt=(q('1.2796750')-1n)-polarDelta.tt,PtCross=q('.006074')+polarDelta.st;if(Ps<=0n||Pt<=0n)throw Error('polar diagonal lost');
 res.chart={polarDomain:"real physical angles",newWLower:down(newW),newNegativeBttLower:down(Tlower),polarNegativeBssLower:down(Ps),polarNegativeBttLower:down(Pt),polarMixedUpper:upper(PtCross),polarDetLower:down(Ps*Pt/ONE-mx(PtCross,PtCross))};
 res.commonParameterRange=wideControl?'entire R487 double rectangle':'actual N64 metric to actual final metric';res.angularDomain=complex?'Mobius strip .045':'all real physical angles';return res;
}

export function priceSeparatedBands(record,m=46,n=2048){
 if(record.angularDomain!=='Mobius strip .045'||m>=n||m<0)throw Error('separated complex angular bands required');
 const {a,b,d,Vconformal:v}=record.admittance,r=ep(-I('.034')[0])[1],den=ONE-r,tail=n+1,
 poly=dv(q(1+3*tail),den)+dv(3n*r,mx(den,den)-1n),pref=mx(ep(-I('.017')[0]*BigInt(tail-m))[1],root(mx(q(2*(2*m+1)*(1+3*m)),poly)));
 function norm(key){const x=[a,b,d,v].map(k=>as(k[key])[1]);return x[0]+2n*x[1]+x[2]+dv(x[3],q(3*tail)-1n);}
 const full=norm('upperBefore')+norm('changeUniform'),finite=root(q(1+9*m*m)),di=[a,b,d,v].map(x=>as(x.changeIntegral)[1]);
 return {m,n,stripPhysical:'.017',instantaneousFinalEitherDirection:upper(mx(full,pref)),instantaneousChange:upper(mx(norm('changeUniform'),pref)),integratedChange:upper(mx(norm('changeIntegral'),pref)),integratedFiniteLowGeneratorChange:upper(mx(finite,di[0]+2n*di[1]+di[2])+di[3])};
}

export function pricePhysicalForcings(first,second,record,column,n=2048) {
 if(record.angularDomain!=='Mobius strip .045'||record.commonParameterRange!=='actual N64 metric to actual final metric')throw Error('actual complex strip comparison required');
 const t=as(record.chart.newWLower)[0],V=as(record.delta.W.upperBefore)[1]+as(record.delta.W.changeUniform)[1],dV=as(first.price.whole.v)[1]+as(second.price.whole.v)[1],realV=(q('.6319375')-1n)/2n-q('.0111290')-dV;
 if(t<=0n||realV<=0n)throw Error('scalar denominator lost');const rd=root(t)-2n,inv=dv(ONE,rd),fac=pow(inv,3),g=q('1.235'),du=q('13.261'),w=q('1.722'),w2=mx(w,w),invBridge=dv(ONE,q('.9987')-1n),P=q('1.5101')+as(first.price.whole.pW)[1]+as(second.price.whole.pW)[1],A=q('.5111')+as(first.price.whole.aW)[1]+as(second.price.whole.aW)[1],dW=mx(2n*g,mx(P,P)+mx(A,A)),D={};for(const k of ['Bss','Btt','Bst'])D[k]=as(record.delta[k].upperBefore)[1]+as(record.delta[k].changeUniform)[1];const dk=BigInt(column.maxSlope),k=as(record.curvature.conformal.upperBefore)[1]+as(record.curvature.conformal.changeUniform)[1],ds=mx(2n*g,D.Bss+ONE)+mx(du,mx(P,invBridge)),dt=mx(2n*g,D.Btt+ONE)+mx(du,mx(P,invBridge)),db=mx(2n*g,D.Bst)+mx(du,mx(A,invBridge)),det=mx(D.Bss,D.Btt)+mx(D.Bst,D.Bst),ddet=mx(ds,D.Btt)+mx(dt,D.Bss)+2n*mx(db,D.Bst),WF=mx(w2,det)+mx(k,V),dWF=mx(mx(2n*g,w2),det)+mx(w2,ddet)+mx(dk,V)+mx(k,dW),KW=dv(mx(mx(w2,2n*ONE),root(V)),4n*(realV*realV/ONE)),evalEta=mx(fac,dWF+mx(mx(q('1.5'),dv(dW,t)),WF))+mx(mx(absTop(as(second.states[2].KW)),KW),2n*g+dv(dW,2n*t));
 const r=ep(-I('.034')[0])[1],tail=n+1,weight=mx(ep(-I('.017')[0]*BigInt(tail))[1],root(dv(2n*ONE,mx(ONE-r,q(3*tail))-1n)));
 return {n,physicalKWBorder:upper(KW),physicalEtaBorder:upper(evalEta),normalizedFarKW:upper(mx(KW,weight)),normalizedFarEta:upper(mx(evalEta,weight))};
}

export function priceRadialBubbles(record,m=24,hDenominator=2400){
 if(record.angularDomain!=='all real physical angles'||!Number.isInteger(m)||m<1||!Number.isInteger(hDenominator)||hDenominator<=0)throw Error('whole real operator and integer angular/radial bounds required');
 const top=x=>as(x.upperBefore)[1]+as(x.changeUniform)[1],V=top(record.delta.W),b=top(record.admittance.b),d=top(record.admittance.d),pot=top(record.admittance.Vconformal),T=as(record.chart.newNegativeBttLower)[0],W32=mx(V,root(V)),D=T*ONE/W32;
 const hpi=dv(ONE,(q(3)*BigInt(hDenominator))),nh=3n*BigInt(m)*hpi,delta=mx(b,nh),surv=ONE-delta;if(surv<=0n)throw Error('covariant kinetic control lost');
 const energy=D*surv*surv/(ONE*ONE)-mx(d,mx(nh,nh))-mx(pot,mx(hpi,hpi)),down=x=>Number(x)/2**128*(1-4e-15)-1e-15;
 return {physicalHarmonics:3*m,numberOfEvenModes:m+1,maximumCellLength:'1/'+hDenominator,meridionalKineticLower:down(D),bubbleEnergyLower:down(energy),maxCellsNeeded:12*hDenominator+1};
}

export function priceAllAngularRadialComplement(record,{baseDensity=500,modeDensity=100}={}){
 if(record.angularDomain!=='all real physical angles'||!Number.isSafeInteger(baseDensity)||!Number.isSafeInteger(modeDensity)||baseDensity<1||modeDensity<1)throw Error('positive radial mesh density and real chart required');
 const n0=BigInt(baseDensity),n1=BigInt(modeDensity),top=x=>as(x.upperBefore)[1]+as(x.changeUniform)[1],V=top(record.delta.W),D=as(record.chart.newNegativeBttLower)[0]*ONE/mx(V,root(V)),b=top(record.admittance.b),d=top(record.admittance.d),vc=top(record.admittance.Vconformal),rat=cd(ONE,n1),mean=cd(ONE,3n*n0),keep=ONE-mx(b,rat);
 if(keep<=0n)throw Error('covariant radial bound exhausted');
 const c=D*keep*keep/(ONE*ONE)-mx(d,mx(rat,rat))-mx(vc,mx(mean,mean)),down=x=>Number(x)/2**128*(1-4e-15)-1e-15;
 if(c<=0n)throw Error('radial complement not coercive');return {baseDensity,modeDensity,angularSlopePrice:upper(rat),meanPrice:upper(mean),trueRadialEnergyLower:down(c),trueRadialInverseUpper:upper(dv(ONE,c)),boundedProjectionH1Upper:upper(ONE+root(mx(rat,rat)+mx(mean,mean)))};
}
