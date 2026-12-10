import { pathToFileURL } from 'node:url';
import { readFileSync } from 'node:fs';
import { positiveReferenceCurvature } from '../2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import { I,U,Z,add,sub,mul,div,log,exp,sqrt,sq,toFloat } from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const json = name => JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-'+name,import.meta.url)));
const clock = json('amplitude-frozen-conformal-metric-data.json'), initial = json('R487-final-physical-turning-circles-receipt.json');
function curvatureBounds(north) {
  const unit = 1n<<128n;
  const fixed = x => [I(x)[0]>>32n, (I(x)[1]+(1n<<32n)-1n)>>32n];
  const offset = [fixed('4.63176731631272577816090963726')[0],fixed('4.63176731631272577816090963727')[1]];
  const root = north?['6.230920331054','6.23092033111']:['4.67141821484','4.67141821486'];
  const lo=fixed(root[0])[0]-offset[1],hi=fixed(root[1])[1]-offset[0];
  const kmin=north?2n:17n,kmax=north?28n:25n;
  let count=0;
  for (const eta of [initial.eta-1.337e-10,initial.eta+1.337e-10]){
    const m=positiveReferenceCurvature(clock,eta,true),split=fixed('.000010')[1];
    const work=[[0n,split],[split,fixed('.005999')[1]]];
    while(work.length){
      const [p,q]=work.pop(), cell=north?[lo+p,hi+q]:[lo-q,hi-p];
      let accepted;
      if(q<=split){
        const raw=m.rootSlope(cell), v=north?raw:[-raw[1],-raw[0]];
        accepted=v[0]>=kmin*unit && v[1]<=kmax*unit;
      }else{
        const v=m.k(cell);
        accepted=v[0]>=kmin*q && v[1]<=kmax*p;
      }
      if(accepted){ count++; continue; }
      const mid=(p+q)>>1n;
      if(mid===p||mid===q)throw Error('curvature ratio');
      work.push([p,mid],[mid,q]);
    }
  }
  return count;
}
const S=(...v)=>v.map(I).reduce(add,Z), M=(...v)=>v.map(I).reduce(mul,U);
const D=(a,b)=>div(I(a),I(b)), minus=(a,b)=>sub(I(a),I(b)), root=x=>sqrt(I(x));
const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('failed strict inequality '+toFloat(I(x))+' / '+toFloat(I(y)));};
const above=x=>toFloat(x)[1],below=x=>toFloat(x)[0];
const L=I('.005999'), h=I('.00114'), cutoff=I('.0009'), tiny=I('.000021');
const qlo=I('.90'),qhi=I('1.02'), wr=I('1.82'), wlo=I('.611'), realH=I('7.2'), complexH=I(16);
const jt=D(M('4.18',exp(M(-3,2151,minus('.005',h)))),root(minus(1,exp(M(-6,minus('.005',h))))));
const uh=S(1,M(root(2),exp(M(3,741,h))));
const ut=D(M(86,exp(S(M(196,log(I(2))),M(-742,log(I('1.3'))),M(4353,h)))),minus(1,D(exp(M(3,h)),'1.3')));
const remainder=M('19.64',S(M(jt,uh),M('2.09',ut)));
lt(remainder,'1.56e-7');
function evaluation(g){return root(D(4,minus(1,exp(M(-6,g)))));}
export function price(north,s,chartOnly=false) {
  const pair=(a,b)=>I(north?b:a), wl=pair('.994','1.57'),wm=pair('1.013','1.612'),W=pair('.644','1.124'),g=pair('1.276','3.043');
  const kmin=pair(17,2),kmax=pair(25,28);
  const realF=pair('.004680','.001938'), phys0=M(2,wm,'1.62',S(D(M(80,L),sq(wl)),D(realF,W)));
  lt(M('1.740',exp(D(M(phys0,L),'.47'))),wr);
  lt(M(2,wm,S(M('1.62','1.481'),M('.75','12.26'))),38);
  const dF=S(M('12.252','.005116'),M('8.218','.002631'),M(2,'1.477','.003557'),M('.005116','.002631'),sq(I('.003557')),M('2.511','.00004'),M('4e-8','7.279'));
  const FA=M('.000279',exp(M(D(h,'.005'),log(D(16,'.000279')))));
  lt(S(FA,dF),'.11');
  const Cmin=minus(S('.241',M(minus('.469','.241'),D(minus('.005',h),S('.005',h)))),'.0027');
  lt('.38',Cmin);
  lt(D(S(M('.392','8.23'),D(M(wm,'1.62','.11'),wlo)),'.239'),complexH);
  lt(D(S(M('.392','8.23'),D(M(wm,'1.62',realF),W)),'.47'),realH);
  const jp=D(M(qhi,exp(M(complexH,L)),root(S(wr,M(38,h)))),M('.38',wl)),rx=D(h,jp),d=M(jp,s);
  lt(d,cutoff);const dw=M(38,d),v=M(complexH,L),r=D(dw,wlo),t=D(dw,W);
  const lh=M(S(complexH,realH),L),rho=D(M(exp(M(-1,lh)),minus(minus(1,D(sq(v),2)),M(v,r))),M(S(1,t),root(S(1,sq(r)))));
  const ua=M(exp(lh),S(1,r)),nu=D(M('1.5',s),M(L,root(M(L,kmin)))),gam=M(qhi,exp(M(realH,L)));
  const az=D(M(wm,wr,exp(M(realH,L))),qlo),ap=D(gam,M(wl,W)),dz=M(gam,wm,wr),dp=D(exp(M(realH,L)),M(qlo,wl,W));
  const V=D(M(jp,S(M(2,kmax,L),D(M(3,sq(wm),'.11'),wlo))),M(wlo,root(wlo)));
  const z=M(L,exp(M(g,L)),root(D(az,2))),zb=M(root(M(L,az)),exp(M(g,L)));
  const xu=root(dz),tu=S(root(az),M(g,z)),ztest=root(D(L,3)),gt=D(1,root(L)),gx=D(M(root(kmax),L),root(12));
  const Bx=I('1.001e8'),shear=D(M('1.5',s),L);
  lt(S('1e8',M(400,S(7,M(shear,jp)))),Bx);
  const kd=M(2,'3e-14',S(M(400,jp,S(tu,M(nu,xu)),z),D(M(Bx,zb,xu),root(kmin))));
  lt(kd,'.0001');
  const drain=S(minus(1,rho),M(nu,ua,S(v,r),gam),M(sq(nu),ua,sq(gam)));
  const c=minus(minus(minus('.919978',M(drain,sq(S(1,M(g,root(ap),z))))),M(2,V,sq(z))),'.0001');lt(0,c);
  const scratch=D(1,minus(rx,s));
  const ktest=M('3e-14',S(M(400,jp,S(tu,M(nu,xu)),ztest),D(M(Bx,zb,L),root(12)),M(2,Bx,scratch,z,ztest)));
  const gain=S(M(ua,ap,S(tu,M(nu,xu)),S(gt,M(nu,gx))),M(ua,dp,xu,gx),M(V,z,ztest),ktest);
  const rawTop=pair('.241','.61'), eTop=pair('.56','1.42');
  lt(S(D(M(sq(wm),'.11'),M(wlo,root(wlo))),'8e-13'),rawTop);
  const gap=minus(h,cutoff),head=S(1,log(I(7201))),x=I('.000007349'),xt=D('.000009877',gap);
  const outer=M(evaluation(D(gap,2)),remainder,rawTop),e0=M(rawTop,S('1.00000001',M(xt,head),M(x,10800,head)));
  lt(S(e0,M(xt,outer),D(M(2,x,outer),gap)),eTop);
  if(chartOnly)return {north,s,L,wl,wm,W,g,kmin,kmax,jp,rx,az,ap,dz,dp,V,z,zb,xu,tu,Bx,nu,gam,ua,c,realF,qhi,wr};
  const jr=D(M(qhi,exp(M(realH,L)),root(wr)),M('.47',wl));
  function result(start,wide,body,real){
    const theta=D(minus(d,tiny),minus(cutoff,tiny)),f=M(start,exp(M(theta,log(D(wide,start)))));
    const F=S(body,M(D(2,3),L,root(L),root(az),exp(M(g,L)),S(M(jp,f),M(jr,real))));
    const pressure=M(root(2),S(D(M(gain,F),c),D(M(L,jp,f),2)));
    const ext=j=>above(M(pressure,exp(M(-3,j,s))));
    return {body:above(F),pressure:above(pressure),above24576:ext(24576),above81920:ext(81920)};
  }
  const correction=result('9e-15','9e-15',pair('3.37107e-10','4.31903e-10'),'9e-15');
  const m=D(M(wl,'.47'),M(qhi,root('1.740'))), xmax=D(M(wm,pair('2.89','1.41')),M(qlo,root(W)));
  const sup=I(xmax)[1]>D(1,m)[1]?xmax:D(1,m);
  const realGain=exp(D(S(M(2,log(D(1,m))),log(sup)),6));
  return {width:toFloat(s)[0],physicalDisplacement:above(d),coercivity:below(c),curvatureToPhysicalHeight:above(realGain),scaleCorrection:correction,raw:result('.004146',rawTop,pair('.00001952656','.00002472622'),'.003608'),enhanced:result('.005741',eTop,pair('.00001932713','.00002431834'),'.005741')};
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
const data=[false,true].map(north=>({end:north?'north':'south',curvaturePanels:curvatureBounds(north),rows:(north?['.00005','.00010','.00022','.00027','.000275']:['.00005','.00010','.00018','.00022']).map(s=>price(north,I(s)))}));
console.log(JSON.stringify(data));
}
