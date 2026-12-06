// Exact rational arithmetic for the R481 expanding-radius collar.
function gcd(a,b){while(b){[a,b]=[b,a%b];}return a<0n?-a:a;}
function rat(n,d=1n){if(d<=0n)throw Error('denominator');const k=gcd(n,d);return [n/k,d/k];}
function q(s){if(Array.isArray(s))return s;const [a,b='']=String(s).split('.');return rat(BigInt((a||'0')+b),10n**BigInt(b.length));}
function add(x,y){x=q(x);y=q(y);return rat(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);}
function sub(x,y){y=q(y);return add(x,[-y[0],y[1]]);}
function mul(x,y){x=q(x);y=q(y);return rat(x[0]*y[0],x[1]*y[1]);}
function div(x,y){y=q(y);return mul(x,[y[1],y[0]]);}
function pow(x,n){x=q(x);return rat(x[0]**BigInt(n),x[1]**BigInt(n));}
function primitive(x) {
  const terms=[[1,1,1],[1,6,3],[3,40,5],[5,112,7],[35,1152,9],[63,2816,11]];
  return terms.reduce((sum,[a,b,k])=>add(sum,mul(rat(BigInt(a),BigInt(b)),pow(x,k))),q(0));
}
const radial=mul('1.1498',sub(primitive('.56709'),primitive('.403')));
const margin=sub(radial,'.216149');
const first=mul('1.31',sub('.568','.403'));
const second=sub('.5',div('.403','1.31'));
const gain=add(first,div(mul(second,pow('.216149',2)),2));
const length=add('.18',div(sub('.568','.403'),mul('2.494','1.14')));
if(sub(margin,'.00019905')[0]<=0n||sub('.220644',gain)[0]<=0n||sub('.239',length)[0]<=0n||sub('.403',mul('.307','1.31'))[0]<=0n)throw Error('open collar budget');
const negativeGain=add(mul('1.15','.568'),
  div(mul(pow('.216149',2),sub(mul(2,'.568'),div('.567','1.15'))),2));
const waistClearance=div('.567','6.866'),waistDrift=mul('.01',mul('6.866','1.15'));
if(sub('.669',negativeGain)[0]<=0n||sub(waistClearance,waistDrift)[0]<=0n||sub(waistClearance,'.0825')[0]<=0n)throw Error('negative donor budget');
const axial=div(sub(1,pow(div('.237',mul('.403','1.14')),2)),mul('1.31','7.27'));
if(sub(axial,'.0769')[0]<=0n)throw Error('active axial coefficient');
const scale=10n**12n,down=x=>String(x[0]*scale/x[1]),up=x=>String((x[0]*scale+x[1]-1n)/x[1]);
console.log(JSON.stringify({rotationGainLower:down(radial),thresholdClearanceLower:down(margin),
    collarLengthUpper:up(length),volumeGainUpper:up(gain),negativeVolumeGainUpper:up(negativeGain),instantaneousControlLower:down(axial),waistClearanceLower:down(waistClearance),waistDriftUpper:up(waistDrift),scale:String(scale)}));
