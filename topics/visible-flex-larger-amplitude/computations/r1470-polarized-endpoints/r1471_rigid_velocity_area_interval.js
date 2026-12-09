'use strict';
const T=require('./mixed_polarized_tube_interval');
const tiny=1e-297,eps=2**-49,up=a=>a+Math.abs(a)*eps+tiny,dn=a=>a-Math.abs(a)*eps-tiny;
const abs=a=>Math.max(-a[0],a[1]),low=a=>Math.max(0,a[0],-a[1]);
function ssum(v,upper){const pad=upper?up:dn;return v.reduce((s,a)=>pad(s+pad(a*a)),0);}
function run(){const p=T.profile(),a=up(21/10),cap=up(58/1000);let w=0,z=0,failed=0;const sqrtUpper=x=>{const r=up(Math.sqrt(x));if(dn(r*r)<x)throw Error('root');return r;};
 for(const e of p.cells){const f=T.radial(e,p.top,e.l,e.u),X=f.X,Y=f.Y,g0=ssum(X[1].map(low),false),g1=ssum(X[2].map(low),false);if(Math.min(g0,g1)<=0)throw Error('frame rank');
 const v0=up(ssum(Y[1].map(abs),true)/g0),v1=up(ssum(Y[2].map(abs),true)/g1),nn=up(ssum([abs(Y[1][1])],true)/g0),
 W=up(cap+up(a*sqrtUpper(up(v0+v1)))),N=up(cap+up(a*sqrtUpper(nn)));w=Math.max(w,W);z=Math.max(z,N);if(!(W<dn(68/100)&&N<dn(272/1000)))failed++;}
 const den=1000n,uw=680n,uz=272n,D=den**2n;
 const certified=100n*(D*D-uw**2n*uz**2n)>45n*(D+uw**2n)**2n && (D+uw**2n)*(D+uz**2n)*10000n<126n**2n*D**2n && 45n*7828n*1000000n>349n*8n*126n*1000000n && 349n*1000000n>174n*(2000000n-349n) && 30n**2n+42n**2n+25n**2n<58n**2n && 72n**2n+12n**2n+50n**2n===7828n;
 if(failed||!certified)throw Error('outward comparison failed');return{originalRadialCells:p.cells.length,unresolved:failed,upperEffectiveRotation:w,upperNormalRotation:z,relativeAreaLossPPMLower:349,commonMetricOperatorPPMLower:174};}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run()));