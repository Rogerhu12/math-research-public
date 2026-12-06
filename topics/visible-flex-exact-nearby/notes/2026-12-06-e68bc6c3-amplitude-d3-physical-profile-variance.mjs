import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
import {profileIntegrationPrimitives} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-coordinate-intervals.mjs';
import {I,exp,div,add,sub,U,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readScalarNodes} from './2026-12-06-e68bc6c3-R487-46-scalar-nodes.mjs';
export function frozenProfileEnergy(rootNodes,clock,data,H,options={}){
 const {box,plus,minus,times,divi,square,sqrtR,down,up,hullR,absmax,absmin,widen,rowsOf,trigs,angularCoeffs,unhexR}=profileIntegrationPrimitives();
 const N=options.angularSectors||24,WW=supportMetricLadder(data),timesT=clock.nodes.map(unhexR),T=H.time,B=H.HCols,center=box(H.normalization.center),zero=[0,0],one=[1,1],two=[2,2],pos=x=>[Math.max(0,x[0]),Math.max(0,x[1])];
 if(timesT.length!==848||T.length!==848||rootNodes.length!==848||B!==25||H.degree!==24||N<8)throw Error('profile input identity');
 for(let i=0;i<848;i++)if(Math.abs(T[i]-(timesT[i]-timesT[0]))>3e-12)throw Error('frozen harmonic time differs from reference by more than the covered cell margin');
 const bytes=typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(H.HBinary64LE):Uint8Array.from(Buffer.from(H.HBinary64LE,'base64')),
  view=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength),coeff=T.map((_,i)=>Array.from({length:B},(_,j)=>box(view.getFloat64(8*(B*i+j),true)))),
  PI=[3.141592653589792,3.141592653589795], charts=Array.from({length:N},(_,j)=>trigs(down(j*PI[0]/(3*N)),up((j+1)*PI[1]/(3*N)),32));
 const hHull=a=>{let e=0;for(let j=1;j<B;j++)e=up(e+absmax(a[j]));return widen(a[0],e);},hh=coeff.map(a=>minus(hHull(a),center)),
 ha=coeff.map(a=>{let e=0;for(let j=1;j<B;j++)e=up(e+up(3*j*absmax(a[j])));return e;}),
 slope=coeff.slice(1).map((a,i)=>hHull(a.map((x,j)=>divi(minus(x,coeff[i][j]),minus(box(T[i+1]),box(T[i])))))),
 tanh=x=>{const v=exp(I(2*x));return toFloat(div(sub(v,U),add(v,U)));},
 radTol=.0000401,velTol=.0001301,angleTol=.0000401,metricRatio=[.9999799,1.0000201];
 let area=zero,first=zero,second=zero,energy=zero,bulk=zero,iL=0,iR=1,minW=Infinity,minV=Infinity,peak=0;
 for(let i=0;i<847;i++){
  const tl=timesT[i],th=timesT[i+1],d=minus(box(th),box(tl)),rows=rowsOf(rootNodes,i,d),w=times(WW(tl,th),metricRatio);
  const l=down(T[i]-.002001),r=up(T[i+1]+.002001);
  while(iL<846&&T[iL+1]<l)iL++;iR=Math.max(iR,iL+1);while(iR<847&&T[iR]<r)iR++;
  let hr=hullR(hh.slice(iL,iR+1)),ht=hullR(slope.slice(iL,iR));
  if(l<0){hr=hullR([hr,minus(plus(coeff[0][0],[l,0]),center)]);ht=hullR([ht,one]);}
  if(r>T[847]){hr=hullR([hr,minus(plus(coeff[847][0],[0,up(r-T[847])]),center)]);ht=hullR([ht,one]);}
  let angular=Math.max(...ha.slice(iL,iR+1)),f=[tanh(hr[0])[0],tanh(hr[1])[1]],s2=pos(minus(one,square(f)));
  for(let j=0;j<N;j++){
   let R=angularCoeffs(rows,charts[j]),v=widen(hullR(R[0]),radTol),pr=widen(divi(hullR(R[1]),w),velTol),ar=widen(divi(hullR(R[2]),w),angleTol),r2=times(two,v),W=minus(minus(r2,square(pr)),square(ar));
   // R496/R501 real W inequality on this particular joint ball.
   W[0]=Math.max(W[0],.63144);
   minW=Math.min(minW,W[0]);minV=Math.min(minV,v[0]);const wt=divi(times(square(w),sqrtR(W)),times(r2,sqrtR(r2))),
    integral=times(divi(d,[N,N]),wt),mixed=minus(times(ar,ht),times(pr,[-angular,angular])),raw=minus(times(r2,plus(square(ht),[0,up(angular*angular)])),square(mixed)),
    en=times(divi(d,[N,N]),times(square(s2),divi(pos(raw),sqrtR(times(r2,W)))));
   area=plus(area,integral);first=plus(first,times(f,integral));second=plus(second,times(square(f),integral));energy=plus(energy,en);peak=Math.max(peak,en[1]);
   if(l>=.5&&r<=11.469)bulk=plus(bulk,times(s2,integral));
  }
 }
 // The C9 extension is genuinely nonconstant inside the two .002 smoothing collars.
 for(const i of [0,846]){const a=hullR([hh[i],hh[i+1]]);if(absmin(a)<5.35||absmax(slope[i])>1.01||Math.max(ha[i],ha[i+1])>.001)throw Error('polar extension checks');}
 const capArea=.000052,capE=.000001;
 first=widen(first,capArea);area=plus(area,[0,capArea]);energy=plus(energy,[0,capE]);
 const variance=minus(second,divi(square(first),area)),gap=minus(times(box(6*.99868),variance),energy);
 if(!(gap[0]>1.9404 && variance[0]>.59809 && energy[1]<1.64343))throw Error('full physical variance and energy budget');
 return {stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',radialPanels:847,angularSectors:N,scalarTol:radTol,scaledRadialJetTol:velTol,scaledAngularJetTol:angleTol,metricRatio,
  minimumV:minV,minimumW:minW,area,first,second,energy,variance,capEnergyBound:capE,strictGapLower:gap[0],bulkLower:bulk[0],strongestSingleCellEnergy:peak};}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-d3-physical-profile-variance.mjs')){
 const {readFile}=await import('node:fs/promises'),read=async n=>JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-'+n,import.meta.url),'utf8')),
 [nodes,clock,data,H]=await Promise.all([readScalarNodes(),read('amplitude-scalar-witness-R487-848-clock.json'),read('amplitude-frozen-conformal-metric-data.json'),read('R487-scalar-harmonic-coordinate-checkpoint.json')]);
 console.log(JSON.stringify(frozenProfileEnergy(nodes,clock,data,H),null,2));}
