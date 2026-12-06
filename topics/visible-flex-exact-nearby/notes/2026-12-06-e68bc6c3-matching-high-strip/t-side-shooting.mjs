import {fixed,energies} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,square,absMax,minimum,maximum}=fixed;
const coeff=[[["3.0018057032771","0.0670363922257","-0.0002729005144","0.0000029770246"],["3.0685721720130","0.0664994992061","-0.0002639734067","0.0000027695191"],["3.1348104673315","0.0659798397591","-0.0002556683811","0.0000025788676"],["3.2005372175771","0.0654762200787","-0.0002479349302","0.0000024032380"],["3.2657679059636","0.0649875419031","-0.0002407280350","0.0000022410285"],["3.3305169608602","0.0645127922257","-0.0002340074771","0.0000020908379"],["3.3947978364466","0.0640510342918","-0.0002277372356","0.0000019514383"],["3.4586230849412","0.0636013997231","-0.0002218849700","0.0000018217578"]],[["2.9871471471821","0.0668073948385","-0.0002710099687","0.0000029357780"],["3.0536864678299","0.0662741592685","-0.0002622065609","0.0000027291551"],["3.1197011496926","0.0657579125009","-0.0002540225957","0.0000025392225"],["3.1852075788202","0.0652574655216","-0.0002464080551","0.0000023641830"],["3.2502210004697","0.0647717239867","-0.0002393183076","0.0000022024683"],["3.3147556086171","0.0642996781308","-0.0002327134199","0.0000020527048"],["3.3788246260329","0.0638403939556","-0.0002265575730","0.0000019136945"],["3.4424403761100","0.0633930055224","-0.0002208185397","0.0000017843903"]]];
const [sgArg,macroArg,stepsArg="3200"]=process.argv.slice(2),sg=Number(sgArg),macro=Number(macroArg),steps=Number(stepsArg);
if(![-1,1].includes(sg)||!Number.isInteger(macro)||macro<0||macro>=8||!Number.isInteger(steps)||steps<3000)throw Error("side and eighth");
const A=coeff[(sg+1)/2][macro].map(I),pad=I(".00000008"),zero=I(0),one=I(1),at=(p,x)=>p.reduceRight((r,a)=>add(a,mul(x,r)),zero);
const component=(X,f)=>X.reduce((z,x)=>add(z,f(x)),zero),gau=(x)=>[0n,absMax(x)],x=[0n,S],aa=[at(A,x),mul(8,at([A[1],mul(2,A[2]),mul(3,A[3])],x)),mul(64,at([mul(2,A[2]),mul(6,A[3])],x)),mul(3072,A[3])];
if(!(aa[0][0]>I("2.9")[1]&&add(aa[0],pad)[1]<I("3.53")[0]&&absMax(aa[1])<I(".55")[0]&&absMax(aa[2])<I(".04")[0]&&absMax(aa[3])<I(".01")[0]))throw Error("polynomial derivative domain");
const fact=[1,1,2,6,24],F=[I(1),I(1),I("19.75"),I(650),I(63733)].map((a,j)=>div(a,fact[j]));
const conv=(a,b)=>a.map((v,i)=>component(a.slice(0,i+1).map((w,j)=>mul(w,b[i-j])),v=>v)),pulse=(z1,z2)=>{const z=[zero,I(z1),I(z2),zero,zero],v=[zero,zero,zero,zero,zero];let q=[one,zero,zero,zero,zero];for(let j=0;j<5;j++){for(let i=0;i<5;i++)v[i]=add(v[i],mul(F[j],q[i]));q=conv(q,z);}return v;};
const inv=[div(2,I("5.3"))];for(let j=1;j<5;j++)inv.push(mul(inv[j-1],div(I(".8"),I("5.3"))));
const Ac=[I("3.53"),I(".55"),I(".02"),div(I(".01"),6),zero],L=conv(inv,pulse(".576","0")),D=conv(Ac,pulse(".37",".03016")),K=L.map((r,i)=>add(add(r,D[i]),i?0:I(".025")));
if(K[0][1]>=4n*S)throw Error("curvature upper");
const g=K.map(z=>mul(I(".36"),z)),e=[one];for(let k=1;k<5;k++)e[k]=div(component(Array.from({length:k},(_,i)=>mul(i+1,mul(g[i+1],e[k-1-i]))),z=>z),k);
const bd=e.map(z=>mul(z,mul(I("1.19"),I("2.055")))),M4=mul(4,conv(bd,bd)[4]),corner=div(M4,81n*256n**4n);
const lo=[],hi=[];
for(let j=0;j<=96;j++){const tau=R(96*macro+j,768),amp=at(A,R(j,96)),z=energies(tau,I(sg),[sub(amp,pad),add(amp,pad)],steps);lo.push(sub(z[0],1));hi.push(sub(z[1],1));if(j%16===0)console.log("vertex",j);}
let cL=S,cH=S;for(let i=0;i<32;i++)for(const [sign,row] of [[-1,lo],[1,hi]]){const u=row.slice(3*i,3*i+4),a=u.reduce((s,v)=>minimum(s,v[0]),S),b=u.reduce((s,v)=>maximum(s,v[1]),-S),mid=div([a+b,a+b],2),del=mul(div([b-a,b-a],2),R(7,4)),rad=add(del,corner);
 const clear=(sign===1?sub(mid,rad):sub(mul(-1,mid),rad))[0];if(sign<0)cL=minimum(cL,clear);else cH=minimum(cH,clear);}
console.log(JSON.stringify({s:sg,macro,steps,vertices:97,energyFourthNormalizedUpper:String(M4[1]),interpolationPrice:String(corner[1]),lowClearance:String(cL),highClearance:String(cH),scale:String(S)}));
if(!(cL>0n&&cH>0n))throw Error("energy tube did not close on this macro interval");
