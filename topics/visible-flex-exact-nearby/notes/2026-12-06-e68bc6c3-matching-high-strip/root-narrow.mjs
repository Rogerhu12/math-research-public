import {original,run,low} from "./reference.mjs";
let s=original(low+"root.mjs","47a5f39aa22fad0966819648aab1332989e922018a8fddec0b251a4559654719")
 .replace(new URL(low+"metric-library.mjs",import.meta.url).href,new URL("./metric-library.mjs",import.meta.url).href)
 .replace('limitArg="436"','limitArg="596"').replace('end>436','end>596')
 .replace('geo.knots.map(library)','geo.knots.map(s=>library(s))')
 .replace('.385*.125**3','.385*.03125**3').replace('eps=.000066,slope=.0006','eps=.0000746,slope=.00070');
const p=s.indexOf('const state=start?'),q=s.indexOf('let cached=',p);if(p<0||q<=p)throw Error('source state');
s=s.slice(0,p)+`const caps=[.000006,.00048],result={first:start,end,sg,dt:0,t0:0,t1:0,osc0:0,osc1:0,F:1,a:100,d:100,peak:[0,0]},logs=[];\n`+s.slice(q);
const marker=' let E=state.e0+';const cut=s.indexOf(marker);if(cut<0)throw Error('source integration');
s=s.slice(0,cut)+`
 const [E,J]=caps,t=sup[3]+E,fpp=2/(aL*aL*dL),gf=2*sup[1]**2/dL**3+sup[2]/dL**2;
 const fc=t*fpp,fd=fc*sup[1]/dL,l0=fd+fpp*sup[4],l1=2*fd+fpp*(2*sup[4]+J),l10=(2*t*gf+4*sup[1]*sup[4]/dL**2)/(aL*aL)+fpp*sup[5];
 const D0=(r0+l0*E)*(1+1e-12)+1e-12,D1=(r1+l1*J+l10*E)*(1+1e-12)+1e-12;
 if(start!==0)throw Error("narrow local ellipticity uses the whole prefix");
 const aE=1.01e-10+result.t0+(dt+1e-14)*D0+2e-13,aJ=1.01e-10+result.t1+(dt+1e-14)*D1+2e-13;
 const F=val[2][0]/(aH**3*dH)-aJ/(aL*aL)-sup[11]*fc*aE/aL-1e-12;
 const dist=n=>[n/(aL*aL*dL),n/(aH*aH*dH)],scalar=(Math.max(...dist(val[3][1]))-Math.min(...dist(val[3][0])))*(1+1e-12)+1e-12;
 result.t0+=(dt+1e-14)*D0+1e-13;result.t1+=(dt+1e-14)*D1+1e-13;
 const mass=(dt+1e-14)*scalar+1e-13;if(i<396)result.osc0+=mass;else result.osc1+=mass;result.F=Math.min(result.F,F);result.a=Math.min(result.a,aL);result.d=Math.min(result.d,dL);result.dt+=dt;result.peak[0]=Math.max(result.peak[0],D0);result.peak[1]=Math.max(result.peak[1],D1);
 if(!(Number.isFinite(result.t0+result.t1+result.osc0+result.osc1+F)))throw Error('nonfinite cell');
 if((i+1)%20===0||i+1===396||i+1===end)console.log('checkpoint',i+1,JSON.stringify(result));left=right;
}
console.log('root-integrals',JSON.stringify(result));
`;
await run(s);
