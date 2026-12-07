// All arithmetic below majorizes nonnegative quantities on a 210-bit grid.
const S=1n<<210n, ceil=(a,b)=>(a+b-1n)/b;
function dec(n){let [l,r='']=String(n).split('.');return ceil(BigInt((l||'0')+r)*S,10n**BigInt(r.length))}
function dy(x){
 if(!Number.isFinite(x)||x<0)throw Error('positive finite binary64 expected');
 if(x===0)return 0n;
 const a=new DataView(new ArrayBuffer(8));a.setFloat64(0,x);const z=a.getBigUint64(0);
 const e=Number((z>>52n)&2047n), m=e?((1n<<52n)|(z&((1n<<52n)-1n))):(z&((1n<<52n)-1n));
 const shift=210+(e?e-1023-52:-1074);
 return shift>=0?m<<BigInt(shift):ceil(m,1n<<BigInt(-shift));
}
const mul=(a,b)=>ceil(a*b,S),src=(x,t)=>mul(x,dec(t)),div=(a,b)=>ceil(a*S,b),low=t=>dec(t)-1n;
function rt(x){if(x===0n)return 0n;let n=x*S,u=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let v=(u+n/u)>>1n;if(v>=u)return u+1n;u=v}}
function lnPrice(x){return x===0n?0:Number((x>>94n)+1n)/2**116*(1+4*Number.EPSILON)}
const sq=x=>mul(x,x), prod=(...v)=>v.reduce(mul,S);
function moderateMaterialTransfer(geom,arrow){
  const res=[];
  for(const shell of [false,true]){
    const key=shell?'inside':'outside',v=arrow[shell?'pulse':'outside'];
    const g=dy(v.g),gp=dy(v.g1),gpp=dy(v.g2);
    const dW=dy(v.dW),df=dy(v.df);let db=dy(v.db),dY=dy(v.dY);
    const W=shell?low('1.1492'):low('.63'),w=shell?low('1.5816'):low('.995'),b=low('.387');
    const jinv=div(S,w);const Jinv=sq(jinv),winv=div(S,W),bi=div(S,b),ei=src(g,'2.00001'),E=S+ei;
    const wm=dec('1.723'),wm2=sq(wm),u=shell?dec('.40'):dec('1.01'),K=dec(shell?'.03':'9.543');
    const P=dec(shell?'2.095':'3.63'),A=dec(shell?'.179':'.884');
    const Y=dec(shell?'.178':'1.143'),C=dec(shell?'1.097':'7.54'),Wm=dec(shell?'3.104':'7.01');
    // All shell maxima allow the already bounded change as well. W<=2v and v<1.552 there.
    const zt=dec('.000000000021')+prod(gp,dec('2.32'),jinv),za=dec('.0000000000025')+prod(g,dec('.789'),jinv);
    const dp=mul(wm,zt),dz=mul(wm,za);
    const Wtheta=2n*(mul(P,Y)+mul(A,C));
    const dWt=2n*(mul(dp,Y)+mul(P,dY)+mul(dz,C)+mul(A,db));
    const bc=dy(geom.bounds[key][7]),yc=dy(geom.bounds[key][8]);
    const h22=div(dec('.000000000002437')*21n+mul(u,dec('.00000000002048')),w);
    const h12=div(dec('.00000000002048')*21n+mul(u,dec('.000000000002437')),w);
    const d22=h22+mul(Jinv,src(g,'3.132')+src(mul(u,gp),'2.32'));
    const d12=h12+prod(Jinv,gp+mul(u,g),dec('.789'));
    db=mul(E,d22+prod(gp,P+dp,Jinv))+mul(ei,C+S)+10n;
    dY=mul(E,d12+prod(gp,A+dz,Jinv))+mul(ei,Y);
    const dbt=mul(E,21n*d22+mul(gp,Y+prod(u,A,Jinv)+prod(21n*S,dp,Jinv)))+mul(ei,bc);
    const dyt=mul(E,21n*d12+mul(gp,C+S+prod(u,P,Jinv)+prod(21n*S,dz,Jinv)))+mul(ei,yc);
    const logB=mul(db,bi),logW=mul(dW,winv),tw=mul(Wtheta,winv),tb=mul(bc,bi);
    const dtw=mul(dWt,winv)+mul(tw,logW),dtb=mul(dbt,bi)+mul(tb,logB);
    const inv=prod(Jinv,winv,rt(winv)),pTheta=src(tw,'1.5');
    const ai=prod(Wm,rt(Wm),bi),D=prod(Jinv,bi,rt(winv)),rtD=rt(D),rta=rt(ai);
    const da=mul(ai,logB+src(logW,'1.5')),daT=mul(da,tb+src(tw,'1.5'))+mul(ai,dtb+src(dtw,'1.5'));
    const dD=mul(D,2n*g+logB+src(logW,'.5')),dDT=mul(dD,tb+src(tw,'.5'))+mul(D,dtb+src(dtw,'.5'));
    const dd=mul(gpp,D)+mul(K,dD),ddt=prod(gpp,D,tb+dtb+src(tw+dtw,'.5'))+mul(K,dDT);
    const dc=mul(dY,bi)+prod(Y,bi,logB),dct=mul(dyt,bi)+prod(yc,bi,logB)+prod(dY,bi,bi,bc+dbt)+prod(Y,bi,bi,dbt)+2n*prod(Y,bi,bi,bc,logB);
    const wp=mul(winv,rt(winv)),dV=2n*mul(gpp,wp)+3n*prod(K,wp,logW)
      +3n*prod(wm2,wp,winv,df+mul(dec('.000000001885'),ei+src(logW,'2.5')));
    const waves=[], lD=tb+src(tw+dtw,'.5')+dtb;
    // Separate the pointwise curvature factors from a time-uniform Hessian price.
    const dV0=2n*mul(gpp,wp)+3n*prod(wm2,wp,winv,df+mul(dec('.000000001885'),ei+src(logW,'2.5')));
    const dVK=3n*prod(wp,logW);

    for(let k=0;k<2;k++){
      let f=geom.waves[k].sets[shell?'inside':'all'];
      const extrapolated=v=>src(dy(v),shell?'1':'1.000001');
      const h=extrapolated(f.h),ht=extrapolated(f.h_theta),htt=extrapolated(f.h_thetatheta);
      const p=mul(inv,extrapolated(f.P)),pt=mul(inv,extrapolated(f.P_theta)+mul(pTheta,extrapolated(f.P)));
      const ss=mul(dc,ht)+mul(da,p),st=mul(dct,ht)+mul(dc,htt)+mul(daT,p)+mul(da,pt);
      const rr=mul(dct,p)+mul(dc,pt)+mul(ddt,ht)+mul(dd,htt)+mul(dV,h);
      const charge=rt(sq(mul(rta,rr))+sq(mul(rtD,st))+src(sq(ss),'.65'));
      const ssnorm=rt(sq(mul(rtD,st))+src(sq(ss),'.65'));
      const rr0=mul(rta,mul(dct,p)+mul(dc,pt)+prod(gpp,D,lD,ht)+prod(gpp,D,htt)+mul(dV0,h));
      const rrK=mul(rta,mul(dDT,ht)+mul(dD,htt)+mul(dVK,h));
      waves.push({h,ht,htt,p,pt,charge,ssnorm,rr0,rrK});
    }
    const [L,R]=waves;
    const signed=prod(da,L.p,R.p)+mul(dc,mul(L.ht,R.p)+mul(L.p,R.ht))+prod(dd,L.ht,R.ht)+prod(dV,L.h,R.h);
    const obj={da,daT,dc,dct,dd,ddt,dV,dWt,bc,yc,signed,sl:L.charge,sr:R.charge,HsL:L.ssnorm,HsR:R.ssnorm,HrL:L.rr0,HrR:R.rr0,HrKL:L.rrK,HrKR:R.rrK};
    // After integrating the new right-source divergence by parts, only first spatial wave derivatives enter.
    obj.Rgrad=mul(dc,R.p)+mul(dd,R.ht);
    obj.Rheight=mul(dV,R.h);
    obj.Rmomentum=mul(dc,R.ht)+mul(da,R.p);
    obj.reciprocalSqrtD=rt(prod(wm2,C,rt(Wm)));
    res.push(Object.fromEntries(Object.entries(obj).map(([k,v])=>[k,lnPrice(v)])));
  }
  const [O,I]=res, t=O.signed, p=I.signed;
  function finalGate(rL,rR,oldIntegrals=null,testPrice=87.09){
    const a=dy(rL),b=dy(rR), one=dec('1.000002'),st=dy(O.HsL),rt=dy(O.HrL),rk=dy(O.HrKL);
    // All inputs are directed upper bounds. The sup fallback uses the new metric.
    // Input integrals use the old metric, whose two northern sqrt weights change by <=1.002.
    function improve(key,fallback,north=false) {
      if(!oldIntegrals || oldIntegrals[key]===undefined)return fallback;
      const bound=src(dy(oldIntegrals[key]),north?'1.002':'1');
      return bound<fallback?bound:fallback;
    }
    const ES=src(mul(one,improve('southL',src(a,'2.252')))+src(st,'.781')+src(rt,'1.471')+src(rk,'.464'),'58.237');
    const EN=src(src(ES,'.395')+mul(one,improve('northL',src(a,'.979'),true))+src(st,'.198')+src(rt,'.780')+src(rk,'.346')
           +src(dy(I.HsL),'.00324')+src(dy(I.HrL),'.018')+src(dy(I.HrKL),'.00054'),'141.472');
    const south=src(mul(one,improve('southR',src(b,'1.245')))+src(dy(O.HrR),'.781')+src(dy(O.HrKR),'.346')+src(dy(O.HsR),'.464'),'3.89');
    const northAdded=src(src(dy(O.HrR),'3.67')+src(dy(O.HrKR),'.199')+src(dy(O.HsR),'.780'),'3.89')
       +src(src(dy(I.HrR),'.176')+src(dy(I.HrKR),'.00528')+src(dy(I.HsR),'.018'),'.945');
    const northOriginal=src(mul(one,improve('northR',src(b,'4.450'),true)),'3.89');
    let originalProduct=src(mul(EN,northOriginal),'1.241');
    if(oldIntegrals && oldIntegrals.northPlainR!==undefined && oldIntegrals.plainL!==undefined){
      const direct=src(mul(one,dy(oldIntegrals.plainL))+src(st,'.780')+src(dy(I.HsL),'.018'),'1.241');
      const viaDisplacement=prod(dec('3.89'),one,dy(oldIntegrals.northPlainR),
                                  src(EN,'28.691')+direct);
      if(viaDisplacement<originalProduct)originalProduct=viaDisplacement;
    }
    const signed=mul(improve('plainL',src(a,'1.561')),dy(testPrice))+src(dy(t),'1.561')+src(dy(p),'.018');
    const strongProduct=src(mul(ES,south)+mul(EN,northAdded),'1.241')+originalProduct;
    const angleAndHeight=zone=>mul(dy(zone.Rgrad),dy(zone.reciprocalSqrtD))+src(dy(zone.Rheight),'1.241');
    const weakSouth=src(mul(one,improve('southR',src(b,'1.245'))),'4.8275')
      +src(angleAndHeight(O),'.781')+prod(dec('.464'),dec('3.89'),dy(O.Rmomentum));
    const weakNorth=src(angleAndHeight(O),'3.67')+prod(dec('.780'),dec('3.89'),dy(O.Rmomentum))
      +src(angleAndHeight(I),'.176')+prod(dec('.018'),dec('.945'),dy(I.Rmomentum));
    const weakProduct=mul(ES,weakSouth)+mul(EN,weakNorth)+originalProduct;
    const product=weakProduct<strongProduct?weakProduct:strongProduct;
    return {ES:lnPrice(ES),EN:lnPrice(EN),signedFee:lnPrice(signed),dualFee:lnPrice(product),strongProduct:lnPrice(strongProduct),weakProduct:lnPrice(weakProduct),total:lnPrice(signed+product)};
  }
  return {outside:O,pulses:I,atPeak1e4:finalGate(.0001,.0001),atPeak5e4:finalGate(.0005,.0005),finalGate};
}
export {moderateMaterialTransfer};
if (typeof process!=='undefined' && process.argv[1] &&
    import.meta.url===new URL('file:'+process.argv[1]).href) {
  const {readFileSync}=await import('node:fs');
  const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
  const result=moderateMaterialTransfer(read('./2026-12-07-e68bc6c3-amplitude-material-wave-geometry-receipt.json'),
                                       read('./2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer-receipt.json'));
  console.log(JSON.stringify(result,null,2));
}
