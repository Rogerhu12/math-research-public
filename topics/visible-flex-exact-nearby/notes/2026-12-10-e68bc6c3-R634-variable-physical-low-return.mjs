// Dyadic interval checks for the full physical low-return and finite-order error.
const S=1n<<640n,ceil=(a,b)=>(a+b-1n)/b;
const pt=x=>[BigInt(x)*S,BigInt(x)*S];
const rat=(x,d)=>[BigInt(x)*S/BigInt(d),ceil(BigInt(x)*S,BigInt(d))];
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]],times=(a,b)=>[a[0]*b[0]/S,ceil(a[1]*b[1],S)];
const over=(a,b)=>{if(b[0]<=0n)throw Error('nonpositive denominator');return [a[0]*S/b[1],ceil(a[1]*S,b[0])];};
const minus=(a,b)=>{if(a[0]<b[1])throw Error('negative difference');return [a[0]-b[1],a[1]-b[0]];};
const inv=a=>over(pt(1),a);
const square=a=>times(a,a);
function isqrt(n){if(n<2n)return n;let k=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(k+n/k)>>1n;if(t>=k)return k;k=t;}}
const root=a=>[isqrt(a[0]*S),isqrt(a[1]*S)+1n];
function xp(a){
  let x=a,n=0;while(x[1]>S/4n){x=over(x,pt(2));n++;}
  let v=pt(1),sum=pt(1);
  for(let j=1;j<=100;j++){v=over(times(v,x),pt(j));sum=plus(sum,v);}
  sum[1]+=2n*ceil(v[1]*x[1],101n*S);
  for(let j=0;j<n;j++)sum=square(sum);
  return sum;
}
const xpminus=a=>inv(xp([a[0]<400n*S?a[0]:400n*S,a[1]<400n*S?a[1]:400n*S]));
const D=s=>{if(!/^\d*(\.\d*)?$/.test(s))throw Error(s);const[t,f='']=s.split('.');return rat((t||'0')+f,10n**BigInt(f.length));};
const gate=(x,s)=>{if(x[1]>=D(s)[0])throw Error('strict bound '+s);};
const tick=x=>Number(x[1])/Number(S);
const E=D('.000199');
const outer=['.000000127427256','.000000619102878','.000000000656428','.000000000578415'].map(D).reduce(plus,pt(0));
gate(outer,'.0000007477650');
const mass=over(times(times(pt(4),square(D('1.433928'))),plus(D('.000017016388'),outer)),D('.73697'));
gate(mass,'.000198249');
function price(J,L,N,p){
 const j=pt(J),l=pt(L),six=pt(6*L),g=pt(34000);
 const ell=BigInt(L-1).toString(2).length;
 const sum0=plus(over(pt(2),D('.63')),times(rat(2,3),plus(pt(1),times(pt(ell),D('.694')))));
 const h0=times(over(D('1.24'),pt(7)),root(sum0));
 const x=minus(times(D('.000135'),j),times(D('.00056'),pt(L-1)));
 const arm=times(pt(10n**19n),times(plus(times(pt(100),pt(J+1)),times(pt(4000000),root(pt(J+1)))),times(h0,xpminus(x))));
 const k1=over(g,root(times(D('.63'),six))),c0=over(g,six);
 const pref=times(D('1.733'),plus(pt(54002),times(xp(c0),square(plus(pt(1),k1)))));
 const BL=times(pref,square(arm));
 const c=over(plus(g,E),six),ce=xp(c);
 const per=times(D('1.733'),times(E,ce));
 let pow=pt(1);
 for(let k=1;k<=N+1;k++)pow=over(times(pow,c),pt(k));
 const dy=times(D('1.733'),times(six,times(ce,pow))),total=plus(plus(BL,per),dy);
 const one=times(D('1.733'),times(root(plus(six,D('2.55'))),arm));
 const onePrice=new Map([[600000,'.00440005'],[700000,'.0000009278'],[2**21,'5.075e-28'],[2**24,'1.4e-141'],[2**30,'1.61e-139'],[2**36,'4.63e-137'],[2**42,'2.24e-134'],[2**48,'1.20e-131']]).get(J);
 const [mant,exp]=onePrice.split('e-');
 if(exp){const u=over(D(mant),pt(10n**BigInt(exp)));if(one[1]>=u[0])throw Error('single true arm');}else gate(one,mant);
 for(const [i,v] of [BL,per,dy,total].entries())gate(v,p[i]);
 return {J,L,orders:N,singleArm:tick(one),low:tick(BL),regularComparison:tick(per),orderedTail:tick(dy),total:tick(total)};
}
const specs=[
 [600000,8192,11,['.00002940','.00068877','.000004263','.000723']],
 [700000,16384,9,['.000000000000409','.00048738','.000002','.000490']],
 [2**21,2**18,4,['.00000000000000000000000000000000000000000000000000000001','.00035241','.00010956','.00046197']],
 [2**24,2**21,3,['.00000000000000000000000000000000000000000000000000000001','.00034581','.00004857','.00039438']],
 [2**30,2**27,2,['.00000000000000000000000000000000000000000000000000000001','.00034489','.00001751','.00036240']],
 [2**36,2**33,1,['.00000000000000000000000000000000000000000000000000000001','.00034488','.019436','.019781']],
 [2**42,2**39,1,['.00000000000000000000000000000000000000000000000000000001','.00034488','.00030368','.00064856']],
 [2**48,2**45,1,['.00000000000000000000000000000000000000000000000000000001','.00034488','.00000475','.00034963']]];
const table=specs.map(d=>price(...d));
// A true first insertion has no interior angular projection; drop the nonnegative E cost.
for(const [index,maximum] of [[6,'.00030368'],[7,'.00000475']]){
 const [J,L]=specs[index],c=over(pt(34000),pt(6*L));
 const dy=times(D('1.733'),times(pt(6*L),times(xp(c),over(square(c),pt(2)))));
 gate(plus(D(specs[index][3][0]),dy),maximum);
}
console.log(JSON.stringify(table));
