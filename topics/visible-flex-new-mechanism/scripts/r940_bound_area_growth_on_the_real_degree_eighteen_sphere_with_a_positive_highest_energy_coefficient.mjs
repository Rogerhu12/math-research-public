// Directed fixed-point arithmetic at scale 10^28. The data are the complete physical
// interval areas in run 48990536191, job 150683793898, artifact 16627327698.
// Run with Node.js. Integer outputs are in units of 10^-28.
function certifyAreaGrowth() {
  const scale = 10n ** 28n;
  function decimal(value) {
    const [m, e = "0"] = value.toString().toLowerCase().split("e");
    const [a, b = ""] = m.split(".");
    const k = 28 + Number(e) - b.length;
    if (k < 0) throw Error("decimal has excessive precision");
    return BigInt(a + b) * 10n ** BigInt(k);
  }
  const point = x => [x, x];
  const absolute = x => x < 0n ? -x : x;
  function floorDiv(x, y) {
    if (y <= 0n) throw Error("positive divisor required");
    return x < 0n ? -((-x + y - 1n) / y) : x / y;
  }
  const ceilDiv = (x, y) => -floorDiv(-x, y);
  const plus = (a, b) => [a[0] + b[0], a[1] + b[1]];
  const minus = (a, b) => [a[0] - b[1], a[1] - b[0]];
  const ratio = (a, n, d) => [floorDiv(a[0] * n, d), ceilDiv(a[1] * n, d)];
  function product(a, b) {
    const four = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
    const lo = four.reduce((l,v) => l < v ? l : v);
    const hi = four.reduce((l,v) => l > v ? l : v);
    return [floorDiv(lo, scale), ceilDiv(hi, scale)];
  }
  function atanReciprocal(q) {
    let total = point(0n);
    for (let k=0; k<24; k++) {
      const den = BigInt(2*k+1) * q ** BigInt(2*k+1);
      const term = [floorDiv(scale,den),ceilDiv(scale,den)];
      total = k%2 === 0 ? plus(total, term) : minus(total, term);
    }
    return [total[0], total[1]+ceilDiv(scale,49n*q**49n)];
  }
  const pi = minus(ratio(atanReciprocal(5n),16n,1n),ratio(atanReciprocal(239n),4n,1n));
  function cosine(j, n) {
    const neg = 2*j>n;
    const x = ratio(pi,BigInt(neg?n-j:j),BigInt(n));
    const x2 = product(x,x);
    let total=point(scale), term=point(scale);
    for(let k=1;k<=18;k++) {
      term=ratio(product(term,x2),1n,BigInt(2*k*(2*k-1)));
      total=k%2===1?minus(total,term):plus(total,term);
    }
    const omitted=ratio(product(term,x2),1n,38n*37n);
    const out=[total[0]-omitted[1],total[1]];
    return neg?[-out[1],-out[0]]:out;
  }
  const coeff = ["23.548802302777780","-0.000086584570558","-0.000082617310061","0.000046816313513","0.000099519301787","-0.000154423111454","-0.000014589012451","-0.000027248481983","-0.000000084786265","-0.000083596666666","-0.000056517380786","0.000120249661761","0.000030078370019","0.000032911700003","0.000007274138484","0.000007935265195","0.000003205582070","0.000002591691508"].map(decimal);
  const areas = [[2,"23.54858139","3.53e-9"],[4,"23.54857525","7.08e-9"],[8,"23.54896185","5.23e-9"],[10,"23.54884481","2.52e-9"],[14,"23.54851721","5.09e-9"],[16,"23.54866936","4.44e-9"],[20,"23.54873420","7.32e-9"],[22,"23.54858772","5.76e-9"],[26,"23.54891822","3.14e-9"],[28,"23.54920141","6.30e-9"],[32,"23.54906622","3.55e-9"],[34,"23.54888267","4.56e-9"],[38,"23.54892084","6.43e-9"],[40,"23.54887706","5.83e-9"],[44,"23.54851532","5.80e-9"],[46,"23.54857951","2.80e-9"],[50,"23.54899237","3.13e-9"],[52,"23.54897644","3.18e-9"]];
  function trial(j,n) {
    const x=cosine(j,n);
    let prev=point(scale), curr=x;
    let sum=plus(point(coeff[0]),product(point(coeff[1]),x));
    for(let k=2;k<coeff.length;k++) {
      const next=minus(ratio(product(x,curr),2n,1n),prev);
      sum=plus(sum,product(point(coeff[k]),next)); prev=curr; curr=next;
    }
    return sum;
  }
  const e=decimal(".000610"), unit=scale;
  const loAreas=areas.map(row=>decimal(row[1])-decimal(row[2]));
  const hiAreas=areas.map(row=>decimal(row[1])+decimal(row[2]));
  // Any one real area and the full two-sided relative tensor margin enclose A_W.
  const areaW=ceilDiv(hiAreas[0]*unit,unit-e);
  const area0Lower=floorDiv(loAreas[0]*(unit-e),unit+e);
  const gap=ceilDiv(areaW*e*e,2n*unit*(unit-e));
  let residual=0n;
  for(let k=0;k<areas.length;k++) {
    const j=areas[k][0];
    if (j!==2+6*Math.floor(k/2)+2*(k%2)) throw Error("incorrect angle node");
    const delta=minus([loAreas[k],hiAreas[k]+gap],trial(j,54));
    for (const x of delta) if(absolute(x)>residual) residual=absolute(x);
  }
  const end=trial(0,1);
  const grid=4096;
  const lip=coeff.reduce((sum,x,k)=>sum+BigInt(k)*absolute(x),0n);
  let gridUpper=0n;
  for(let j=0;j<=grid;j++) {
    const growth=trial(j,grid)[1]-end[0];
    if(growth>gridUpper) gridUpper=growth;
  }
  const trialGrowth=gridUpper+ceilDiv(lip*pi[1],2n*BigInt(grid)*unit);
  const upper=trialGrowth+84n*residual+gap;
  // P_y(0)<16.898 and the 610-ppm metric bound give P_y(t)-P_y(0)<.01032.
  const rawPer=decimal("16.898"), perSlack=decimal(".01032");
  if((rawPer+perSlack)**2n*(unit-e)<=rawPer**2n*(unit+e))throw Error("perimeter bound");
  const corrected=upper+ceilDiv(2n*decimal(".000001")*perSlack,unit)+decimal(".00000001");
  // Strict room for the mirror preparation in A, R and D.  Its new A0 exceeds 23.51.
  const newArea0=decimal("23.51"), oldRadius=decimal(".29883199"), newRadius=decimal(".2988265");
  if(upper>=decimal(".00082")||area0Lower<=newArea0+decimal(".00000001"))throw Error("area margin");
  if(oldRadius**2n*newArea0<=newRadius**2n*(newArea0+corrected)) throw Error("radius margin");
  return Object.fromEntries(Object.entries({area0Lower,areaW,gap,residual,trialGrowth,
    areaGrowthUpper:upper,preparedStripAreaGrowthUpper:corrected,normalizedRadiusLower:newRadius})
    .map(([k,x])=>[k,x.toString()]));
}

console.log(JSON.stringify(certifyAreaGrowth(), null, 2));
