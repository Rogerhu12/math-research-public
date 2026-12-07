import {moderateMaterialTransfer} from './2026-12-07-e68bc6c3-amplitude-moderate-wave-test.mjs';

const up=x=>x>0?x*(1+16*Number.EPSILON):0;
const lower=x=>x-1e-12,upper=x=>x+1e-12;

function summarize(raw,side,expectedHash){
  const parts=raw.parts.filter(r=>r.side===side).sort((a,b)=>a.part-b.part);
  if(!parts.length || parts.some((r,i)=>r.hash!==expectedHash || r.part!==i || r.parts!==parts.length ||
      r.steps!==parts[0].steps || r.cut!==268 || r.nodes!==2048 ||
      (i>0 && (r.indices[0]!==parts[i-1].indices[1] || r.times[0]!==parts[i-1].times[1]))) ||
      parts[0].indices[0]!==0 || parts[parts.length-1].indices[1]!==parts[0].steps)
    throw Error('incomplete coverage or mismatched trial identity');
  const result={peak:Math.max(...parts.map(r=>r.peak))};
  for(const k of ['integral','southReciprocal','northSqrt','southSqrt','northReciprocal'])
    if(parts.every(r=>Number.isFinite(r[k]) && r[k]>=0))
      result[k]=parts.reduce((sum,r)=>up(sum+r[k]),0);
  return result;
}

function bounds(L,R,edge,testUpper,geometry,arrow){
  const eS=up(58.236*L.southReciprocal);
  const eN=up(138.726*(.395*eS+L.northSqrt));
  const direct=up(3.89*(1.241*eS*R.southSqrt+28.575*eN*R.northSqrt+
                           1.241*L.northSqrt*R.northSqrt));
  const instant=R.northReciprocal===undefined?Infinity:
     up(3.89*1.241*(eS*R.southSqrt+eN*R.northReciprocal));
  const baseFee=up(testUpper*L.integral+Math.min(direct,instant));
  const integrals={southL:L.southReciprocal,northL:L.northSqrt,southR:R.southSqrt,
                   northPlainR:R.northSqrt,plainL:L.integral};
  if(R.northReciprocal!==undefined)integrals.northR=R.northReciprocal;
  const transferred=moderateMaterialTransfer(geometry,arrow).finalGate(L.peak,R.peak,integrals,testUpper);
  const enc=f=>[lower(edge[0]-f),upper(edge[1]+f)];
  return {endpoint:edge,original:enc(baseFee),moderate:enc(transferred.total),
          originalFee:baseFee,moderateFee:transferred.total};
}

// Every nonzero endpoint in this certificate is exactly representable on the 210-bit grid.
const SCALE=1n<<210n,SCALE2=SCALE*SCALE;
function units(x){
  if(!Number.isFinite(x))throw Error('nonfinite endpoint');
  if(x===0)return 0n;
  const view=new DataView(new ArrayBuffer(8)); view.setFloat64(0,Math.abs(x));
  const z=view.getBigUint64(0),ex=Number(z>>52n)-1023-52+210;
  if(ex<0)throw Error('endpoint needs a finer grid');
  const u=((1n<<52n)|(z&((1n<<52n)-1n)))<<BigInt(ex);
  return x<0?-u:u;
}
const mn=(x,y)=>x<y?x:y,mx=(x,y)=>x>y?x:y;
const absQ=x=>x<0n?-x:x;
function sqrtUpper(x){
  if(!x)return 0n;
  let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));
  for(;;){const b=(a+x/a)>>1n;if(b>=a)return a*a===x?a:a+1n;a=b;}
}
function productRange(x,y){
  const terms=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
  return [terms.reduce(mn),terms.reduce(mx)];
}
function determinantTwo(entries,shape){
  const [i,j]=entries.orders;
  const at=(m,n)=>entries.pairs[m+'-'+n][shape].map(units);
  const A=at(i,i),B=at(i,j),C=at(j,i),D=at(j,j);
  const ad=productRange(A,D),bc=productRange(B,C);
  const lo=ad[0]-bc[1],hi=ad[1]-bc[0],gap=mx(0n,mx(lo,-hi));
  const abs=box=>mx(absQ(box[0]),absQ(box[1]));
  const squares=[A,B,C,D].map(z=>abs(z)**2n),m=BigInt(i),n=BigInt(j);
  const frob=sqrtUpper(squares.reduce((x,y)=>x+y,0n));
  const weighted=sqrtUpper(4n*(m*m*squares[0]+m*n*(squares[1]+squares[2])+n*n*squares[3]));
  const cv=(x,den)=>Number(x)/Number(den);
  return {determinant:[lower(cv(lo,SCALE2)),upper(cv(hi,SCALE2))],
          frobeniusUpper:upper(cv(frob,SCALE)),
          minSingularLower:Math.max(0,lower(cv(gap/frob,SCALE))),
          normalizedFrobeniusUpper:upper(cv(weighted,SCALE)),
          normalizedMinSingularLower:Math.max(0,lower(cv(4n*m*n*gap/weighted,SCALE)))};
}

export function pricePair(rawByOrder,geomByOrder,cross,arrow){
  const orders=cross.orders,entries={orders,pairs:{}}, norm={},bound={};
  if(orders.length!==2 || orders[0]===orders[1])throw Error('two distinct incident orders required');
  for(const j of orders){
    const raw=rawByOrder[j],geo=geomByOrder[j];
    if(raw.endpoint.state!==cross.state || raw.endpoint.cWindow<cross.radiusC)
      throw Error('different physical field or lock');
    norm[j]=[0,1].map(side=>{
      const sha=cross.identities[j+'-'+side].hash;
      if(geo.waves[side].hash!==sha)throw Error('different full-polynomial geometry');
      return summarize(raw,side,sha);
    });
    bound[j]=up(raw.endpoint.boundOnTestOfDisplacementAndMomentumResidual*1.000001);
  }
  for(const i of orders)for(const j of orders){
    const terminal=i===j?rawByOrder[i].endpoint.minusTerminalWronskian:
                  cross.entries.find(v=>v.left===i&&v.right===j)?.minusTrialW;
    if(!terminal)throw Error('missing mixed endpoint');
    const g={...geomByOrder[i],waves:[geomByOrder[i].waves[0],geomByOrder[j].waves[1]]};
    entries.pairs[i+'-'+j]=bounds(norm[i][0],norm[j][1],terminal,bound[j],g,arrow);
  }
  return {...entries,baseBlock:determinantTwo(entries,'original'),moderateBlock:determinantTwo(entries,'moderate')};
}

if(typeof process!=='undefined' && process.argv[1] && import.meta.url===new URL('file:'+process.argv[1]).href){
  const {readFileSync}=await import('node:fs');
  const read=name=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-amplitude-'+name+'.json',import.meta.url),'utf8'));
  const ten=read('order-ten-material-band-input'),thirteen=read('order-thirteen-material-band-input');
  const geom=read('material-wave-geometry-receipt');
  console.log(JSON.stringify(pricePair({10:ten,13:thirteen},
    {10:geom,13:{...geom,waves:thirteen.waves}},read('order-ten-thirteen-cross-traces'),
    read('r540-arrow-transfer-receipt')),null,2));
}
