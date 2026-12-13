'use strict';
// Node without arguments. The long-lead script in the same directory supplies the marked endpoint data.
const code=require('fs').readFileSync(require.resolve('./r940_close_the_four_diagonal_strips_with_longer_flat_leads_past_a_direction_reversal.js'),'utf8');
const {sqrt,abs,min,max,pi,ell,A,T,d,C,plus,mul,dot,norm,step,sin,cos,l1,anchor}=Function('module',code+'\nreturn {sqrt,abs,min,max,pi,ell,A,T,d,C,plus,mul,dot,norm,step,sin,cos,l1,anchor};')(undefined);
const tables=[
[201188282,96096123,34307671,-2667300,24256591,17574478,7792619,14462220,24547752,31275741,32185189,26919574,16804140,6909543,17335423,26176971,-18044634,-13728951,-9646461,-6192596,-3048734,-151993,2671788,5522052,8452090,11511672,14388260,17370787,-119294007,-109621117,-100080270,-117001925,-121442655,-123425360,-121835951,-120724431,-99919519,-106560293,-121489926,271644055],
[206982654,96760678,29180223,-3937079,33714171,26757410,15199667,21984293,32444745,38038505,38666710,33693745,23285283,21066878,26783191,33653036,-19304736,-14979388,-10527952,-5595895,-1417715,2225171,5635225,9069951,12523825,11958931,11602631,12024741,-166923212,-107036706,-76580274,-125269030,-128948948,-114906249,-123686180,-125882026,-86841844,-115236040,-151839758,196273607],
[202081592,103050125,-18121687,-13896602,56588056,49438841,46033865,49268424,53730579,54936660,50527450,40080908,23920376,12470663,23897636,36192873,53886230,51610039,48341948,44275844,39256312,34027208,28976580,23902071,19017012,13185415,6341743,-951852,-123736548,-117977643,-117080287,-121438431,-124819983,-123650923,-118544856,-106815497,-92362677,-88618463,-109166333,134722887],
[203909365,95728607,34324088,-6700958,27541613,19842112,7209253,15611714,26843055,32876698,33150234,27384004,16217714,6822582,17869719,26250592,-15407160,-13901340,-11298588,-9136233,-6470482,-4011272,-1567166,959924,3840887,7476446,11591500,16975451,-130554536,-113223009,-104286872,-124700954,-127261995,-128634068,-128531016,-125511634,-105161277,-109897031,-125289331,294124882],
[201817660,96262841,35068056,452368,23905365,17964139,9926143,14108967,25008633,31731115,32889406,28253739,18475263,9365855,19758474,28617555,-19544111,-13161900,-8451472,-3605661,211952,3585444,6767390,9966603,13316759,15885482,18046621,17465245,-115584503,-107989242,-104526326,-121069726,-123558775,-121927281,-119779062,-122683270,-105209900,-108542834,-127651601,273069444],
[202453401,100758075,-3048380,-13903707,35186600,23888309,9703407,17414987,30646069,38296145,39582083,34574758,24174650,15776417,25205693,37058998,18520906,15259031,11724438,7517145,2985215,-1607051,-6204891,-10775027,-15183585,-18996276,-21707680,-23776027,-133130178,-117075422,-107990819,-124931813,-133895072,-135430588,-135933666,-128676577,-117760629,-116450858,-133368879,396081209],
[201215728,99660543,6305462,-10318742,32051517,22399518,11578098,17567982,28314425,34349331,34485016,28701146,17211778,6764088,18756068,29710376,10959110,10804969,10165925,8675952,6545468,4236872,1886946,-450253,-2747621,-4782138,-6228852,-7440283,-120553033,-107147623,-102680739,-114679627,-122196007,-123486763,-122005657,-115926860,-100270050,-101791674,-119749644,244357565],
[201060562,99220176,10004242,-8971552,31102103,27870776,23432819,17850256,12284369,9920094,13437591,19322331,24615976,28804687,31644251,33069648,33044358,31560530,28617140,24235137,18453589,11311741,4158846,7356415,14784747,21462398,26773672,30836453,5761393,6245734,6748544,7193416,7443148,7469548,7281657,6850768,6293235,5684187,5047988,4400848,3748278,3097546,2451833,1811035,1190497,583996,-28716,-455526,-869823,-1248619,-1608525,-1929103,-114860643,-110955304,-108369984,-103463427,-99104177,-99418433,-105272763,-108412034,-111762459,-115272726,-116101860,-116842362,-115899293,-115773926,-112379790,-107350070,-105186874,-96541364,-91369478,-99893033,-106861642,-108355088,-115326791,148843233],
[201100992,97982625,19393130,-6874995,27172342,24900288,20920434,16028789,10383686,7946404,12227199,17769420,23177627,27393637,30371704,31954989,32133268,30883925,28206954,24157792,18744434,12467631,5197409,6545721,13877432,19796942,24653242,27512967,-4669774,-3347952,-2183089,-1086256,-132597,617025,1184914,1564384,1861013,2100938,2310928,2502218,2687414,2874485,3070166,3279827,3512818,3766002,4035645,4369226,4731639,5105312,5516471,5998573,-113672405,-112190721,-107038618,-101877714,-99126619,-97093496,-103205846,-108416259,-111241335,-114712610,-116596198,-118487386,-117342541,-115343940,-111997560,-109983699,-104440899,-95839900,-94710338,-97777356,-105846993,-112087940,-113785579,153470539],
[201049515,98364942,16834250,-6948788,28016254,25861881,22001620,17575365,12872762,11405333,14607892,19250901,24302097,28282039,31129474,32625835,32759058,31488068,28807460,24651838,19048943,12844895,5770636,6982768,14200924,20122719,25074917,27919421,-1292346,-29280,1181385,2310189,3299343,4018172,4464291,4732133,4894006,4978697,5023589,5048718,5065859,5085307,5110128,5145399,5202925,5276436,5320653,5335089,5264211,5172008,5104743,5062677,-113603948,-111799634,-106329387,-101396856,-99188599,-98006484,-103765767,-108115695,-110889352,-114083197,-115735547,-118785038,-117912352,-115236573,-112259357,-109215355,-101454186,-93770326,-94752469,-97318804,-104954092,-111034198,-111804048,141153521]];

// Midpoint and radius in units of 10^(-100). All radii round up.
const S=10n**100n,ab=x=>x<0n?-x:x;
function N(a,b=1){let x=BigInt(a)*S,y=BigInt(b);return [x/y,x%y===0n?0n:1n]}
const O=N(0),I=N(1),p=(x,y)=>[x[0]+y[0],x[1]+y[1]],ng=x=>[-x[0],x[1]],s=(x,y)=>p(x,ng(y));
function m(x,y){return [x[0]*y[0]/S,1n+((ab(x[0])+x[1])*y[1]+x[1]*ab(y[0]))/S]}
function dv(x,y){
 const lower=y[0]-y[1];if(lower<=0n)throw Error('denominator or pivot');
 const mid=x[0]*S/y[0];return [mid,1n+(x[1]*S+y[1]*ab(mid)+y[0])/lower]
}
const sq=x=>m(x,x),pos=x=>x[0]>x[1],sum=a=>a.reduce(p,O),at=(x,j)=>m(x,N(j)),small=(x,y)=>dv(x,N(y));
function num(x){
 if(x[1]>S/(10n**16n)||ab(x[0])>S*200n)throw Error('wide endpoint entry');
 return Number(x[0])/1e100
}
function mat(n){return Array.from({length:n},()=>Array(n).fill(O))}
function P([a,b,c]){return [[a,O,ng(c),b],[O,a,b,c],[ng(c),b,ng(a),O],[b,c,O,ng(a)]]}
const K=[[0,0,0,-1],[0,0,1,0],[0,-1,0,0],[1,0,0,0]];
const ex=N(75423147865,1e12),ey=N(-44898161383,1e12),rr=p(sq(ex),sq(ey));
const E=[s(I,rr),at(ex,2),at(ey,2)].map(x=>dv(x,p(I,rr))),PE=P(E);
const R=[966785842498,214125435623,121165916777,69240545752].map(x=>N(x,1e12));
const lift=[[I,O,O,O],[O,O,O,I],R,[ng(R[3]),R[2],ng(R[1]),R[0]]];
const D=N(18962612,1e7),nodes=[201030,202200,204400,207300];

function edge(h,rho,gamma,lambda,W) {
 const W2=sum(W.map(sq)),U=N(11,10),pp=N(314159,1e5);
 if(!pos(s(sq(U),W2))||!pos(ng(lambda)))throw Error('edge inputs');
 const delta=s(s(rho,dv(m(h,[ab(gamma[0]),gamma[1]]),pp)),m(sq(dv(h,pp)),s(U,lambda)));
 if(!pos(delta))throw Error('local energy');
 const M=P(W);for(let i=0;i<4;i++)M[i][i]=p(M[i][i],lambda);
 const B=mat(12),F=mat(16),idx=[],half=N(1,2),h2=small(h,2),h3=m(h,sq(h));
 for(let i=0;i<4;i++){
  idx[i]=[[i,half],[i+8,half]];
  idx[i+4]=[[i,ng(I)],[i+8,I]];
  idx[i+8]=[[i+4,ng(I)],[i+12,I],[i,ng(h2)],[i+8,ng(h2)]];
  B[i+4][i+4]=dv(rho,h);B[i+8][i+8]=dv(at(delta,12),h3);
  for(let j=0;j<4;j++){
   B[i][j]=m(h,M[i][j]);
   const mm=sum(M[i].map((x,k)=>m(x,M[j][k])));
   B[i+4][j+4]=p(B[i+4][j+4],s(small(B[i][j],12),dv(m(h3,mm),at(delta,720))));
   B[i+4][j]=B[j][i+4]=at(gamma,K[i][j]);
   B[i+8][j]=B[j][i+8]=M[i][j];
   B[i+8][j+4]=B[j+4][i+8]=dv(at(gamma,-2*K[i][j]),h)
  }
 }
 for(let i=0;i<12;i++)for(let j=0;j<12;j++)for(let [a,x]of idx[i])for(let [b,y]of idx[j])F[a][b]=p(F[a][b],m(m(x,y),B[i][j]));
 return F
}
function reduce(M,n){
 for(let k=0;k<n;k++)for(let i=k+1;i<M.length;i++){
  const t=dv(M[k][i],M[k][k]);
  for(let j=i;j<M.length;j++)M[i][j]=s(M[i][j],m(t,M[k][j]))
 }
 const T=M.slice(n).map(r=>r.slice(n));
 for(let i=0;i<T.length;i++)for(let j=0;j<i;j++)T[i][j]=T[j][i];return T
}
function merge(A,B){
 const M=mat(24);
 for(let i=0;i<16;i++)for(let j=0;j<16;j++){
  M[i^8][j^8]=p(M[i^8][j^8],A[i][j]);
  const a=i>=8?i+8:i,b=j>=8?j+8:j;M[a][b]=p(M[a][b],B[i][j])
 }
 return reduce(M,8)
}
function op(A){return max(...A.map(row=>row.reduce((t,x)=>t+abs(x),0)))}
function certify(row) {
 const n=(row.length-4)/3,v=row.map(q=>N(q,1e8)),X=v[0],W=v.slice(1,4),kappa=v.at(-1);
 const h=small(X,2*n),Wdot=sum(W.map((q,j)=>m(q,E[j])));
 if(!pos(s(Wdot,N(999,1000)))||!pos(s(N(4),kappa))||!pos(kappa)||!pos(s(N(21,10),X)))throw Error('multiplier bounds');
 let c=O,b=O,F;
 for(let i=0;i<n;i++){
  const j=4+2*n,lambda=small(p(v[j+max(0,i-1)],v[j+min(n-2,i)]),2),rho=v[4+i],gamma=v[4+n+i];
  const B=edge(h,rho,gamma,lambda,W),U=merge(B,B);
  F=i?merge(F,U):U;
  c=s(c,at(m(h,lambda),2));b=p(b,dv(m(h,rho),at(sq(X),2)))
 }
 return nodes.map(zz=>{
  const L=N(zz,1e5),z=dv(s(L,D),p(L,D)),ids=[12,13,14,15,0,1,2,3,8,9,10,11];
  const H=ids.map(i=>ids.map(j=>F[i][j]));
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   const a=s(i===j?p(I,z):O,m(s(I,z),PE[i][j]));
   H[i][j]=p(H[i][j],small(m(kappa,a),2))
  }
  const J=reduce(H,4),outer=op(J.map(r=>r.map(num)));
  if(outer>45)throw Error('endpoint matrix norm '+outer);
  const B=mat(4);
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)for(let a=0;a<4;a++)for(let b=0;b<4;b++)
    B[i][j]=p(B[i][j],m(m(lift[i][a],lift[j][b]),J[a+4*(i>>1)][b+4*(j>>1)]));
  const k=s(s(s(c,m(b,sq(L))),dv(m(m(X,Wdot),D),L)),dv(m(m(kappa,sq(X)),s(L,D)),at(L,2)));
  return {P:B.map(r=>r.map(num)),k:num(k),outer}
 })
}
function residual(t,x,y){
 const Z=[cos(x/2),sin(x/2),cos(y/2),sin(y/2)];
 let v=t.k;for(let i=0;i<4;i++)for(let j=0;j<4;j++)v+=Z[i]*Z[j]*t.P[i][j];return v
}
function cover(){
 const forms=tables.map(certify),usage=tables.map(()=>0);
 const outer=max(...forms.flatMap(a=>a.map(v=>v.outer)));
 let visits=0,leaves=0,least=100,maxDepth=0;
 function rec(a,b,w,depth){
  visits++;
  const x=[sin(a),sin(a+w)],y=[sin(b),sin(b+w)],mi=t=>t[0]<=0&&t[1]>=0?0:min(abs(t[0]),abs(t[1]));
  const q=mi([x[0]-y[1],x[1]-y[0]]),L=2.01030+.372*(mi(x)**2+mi(y)**2)+.12*q*q-1e-10;
  let score=1,chosen=[];
  for(let j=1;j<nodes.length;j++){
   const c=nodes[j-1]/1e5,e=nodes[j]/1e5;
   if(L>e)continue;
   const t=max(0,(L-c)/(e-c));
   let best=-100,id=-1;
   for(let i=0;i<forms.length;i++){
    const f=forms[i][j-1],g=forms[i][j],X=tables[i][0]*1e-8,k=tables[i].at(-1)*1e-8;
    const error=.31*max(op(f.P),op(g.P))*w*w+max(0,k*X*X-1.998*X)*(.27*(e-c))**2/4;
    let v=1;
    for(let A of [a,a+w])for(let B of [b,b+w]){
     const y=residual(f,A,B),z=residual(g,A,B);
     v=min(v,z-error,(1-t)*y+t*z-error)
    }
    if(v>best)best=v,id=i
   }
   score=min(score,best);chosen.push(id);if(score<.00034)break
  }
  if(score>.00034){least=min(least,score);leaves++;maxDepth=max(maxDepth,depth);for(let i of chosen)usage[i]++;return}
  if(depth===12)throw Error('unresolved material angles '+[a,b,w,score]);
  for(let i=0;i<2;i++)for(let j=0;j<2;j++)rec(a+i*w/2,b+j*w/2,w/2,depth+1)
 }
 rec(-.43,-.43,.86,0);
 return {outer,visits,leaves,least,maxDepth,usage}
}
function marks(f) {
 const a=anchor(f),{s,c,β}=a.D;
 let state=a.D.v,turn=0,pos=0;
 for(let i=0;i<5;i++){
  state=step(state,i,a.k[i],i===4?.95:1);
  turn+=C[i].h*l1(a.R[i])*a.E/.8;pos+=turn*ell/9
 }
 const [X,U,V,N]=state,t=.35*pi/2,g=c*sin(t),z=sqrt(1-g*g);
 let height=0;
 for(let j=0;j<4096;j++)height+=t/4096*sqrt(1-(c*sin(t*(j+.5)/4096))**2);
 const Y=[A+T*s/β+c*(d+cos(t)),0,-height],u=[g,0,z],v=[0,1,0],n=[-z,0,g];
 const chord=mul(plus(Y,X,-1),1/.923),length=norm(chord),e=mul(chord,1/length);
 const frame=(x,y,b)=>[plus(mul(x,cos(b)),y,sin(b)),plus(mul(y,cos(b)),x,-sin(b))];
 const [t0,b0]=frame(U,V,-1.633324),[t1,b1]=frame(u,v,-1.4759804);
 if(!(turn<.00000037&&pos<.00000038&&a.E<5.1e-8))throw Error('anchor budget');
 if(f===0){
  state=a.D.v;let error=0;
  for(let i=0;i<9;i++){state=step(state,i,a.k[i]);error+=C[i].h*l1(a.R[i])*a.E/.8}
  const radius=norm(state[0]);
  if(!(error<1e-6&&radius>4.61512&&length>2.010317&&length<2.010318&&
       abs(dot(e,N))<.025&&abs(dot(e,n))<.099&&dot(e,t0)>.99&&dot(e,t1)>.99&&
       abs(dot(e,b0))<1e-7&&abs(dot(e,b1))<1e-7))throw Error('initial');
  return {radius,turn,pos,length}
 }
 const rw=.5*sqrt(1+dot(t0,t1)+dot(b0,b1)+dot(N,n));
 const lift=[rw,(dot(N,b1)-dot(b0,n))/(4*rw),(dot(t0,n)-dot(N,t1))/(4*rw),(dot(b0,t1)-dot(t0,b1))/(4*rw)];
 const e0=[dot(e,t0),dot(e,b0),dot(e,N)];
 const target=E.map(num),q1=R.map(num);
 if(!(norm(plus(e0,target,-1))<1e-10&&lift.every((x,i)=>abs(x-q1[i])<1e-10)&&abs(length-num(D))<3e-8))throw Error('reference');
 const h=2.073/2,S=sin(h);
 let gap=100;for(let a of [-.15,.15])for(let b of [-.15,.15])gap=min(gap,2*S+.5*S*(1-cos(h))-norm(plus(plus(chord,N,a),n,b)));
 if(gap<.00333)throw Error('length cap');
 return {turn,pos,length,gap}
}
console.log(JSON.stringify({initial:marks(0),later:marks(17/24),tests:cover()}));
