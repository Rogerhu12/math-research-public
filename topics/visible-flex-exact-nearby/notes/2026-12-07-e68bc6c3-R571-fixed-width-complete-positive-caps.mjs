import {readFileSync} from 'node:fs';
import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {transferPositiveCaps} from './2026-12-07-e68bc6c3-R568-complete-positive-graphs.mjs';
const sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U);
function extraField(base,side,section){
  const [w,iw]=base,iw2=sq(iw),R=I('1.2e-12'),u=I('1.002'),omega=I(45),r=sqrt(I(31)),medium=section==='middle',near=section==='near';
  const p=mul(r,I(medium?'2.047e-10':'4.601e-11')),a=mul(I('29.758'),R),aa=mul(I('997.858'),R),v=mul(I('1.841'),R),pa=mul(omega,p);
  const qm=prod(r,I('1.005'),add(mul(I(1150),I('2.047e-10')),mul(I(25000),R)));
  const qo=mul(r,add(mul(I('22.9'),I('4.601e-11')),mul(I(1750),R)));
  const q=medium?qm:qo;
  const z=[v,mul(iw,p),mul(iw,a),mul(iw2,add(q,mul(u,p))),mul(iw2,add(pa,mul(u,a))),mul(iw2,add(aa,mul(u,p)))];
  if(!near)return z;
  const h=side?['.001134','.000000829','.00000001266']:['.002435','.000001660','.00000002208'];
  // Pure two-jet collar and its finite-trace derivative; p' uses only the low projected trial forcing.
  const area=sq(w),patchQ=add(mul(r,mul(I(50000),R)),mul(r,mul(I('.001'),area)));
  const extra=[add(mul(I('.001'),R),mul(I('1e-12'),area)),mul(iw,add(mul(I('.946'),R),mul(I('1.4e-8'),area))),mul(iw,add(mul(I('.0002'),R),mul(I('1e-10'),area))),sum(I(h[0]),mul(iw2,sum(patchQ,mul(I(171002),R)))),add(I(h[1]),prod(iw2,I('47.001'),R)),add(I(h[2]),prod(iw2,I('1.002'),R))];
  return z.map((x,i)=>add(x,extra[i]));
}
function polarCubic(){
 const R=I('9.462e-13'),sides=[];
 for(const north of [false,true]){
  const w=I(north?'.00973327':'.01831563'),ratio=I(north?'.634':'0.997'),scale=I('2.09');
  const Uin=div(prod(I('1.002'),I('1027.616'),R),prod(sq(w),ratio,scale));
  const curvature=add(mul(I('1.02'),Uin),mul(I(10),R));
  const total=add(I(north?'.000142508':'.001194954'),curvature),first=sub(I(north?'.000135532':'.001159173'),curvature);
  const T=I(north?'.0004':'.003'),g=I(north?'.00000017':'.0000091'),map=sum(mul(I(2),total),mul(I(11),g));
  const cubic=mul(exp(I('-.001')),sub(first,mul(I('2.51'),g)));
  if(map[1]>=T[0]||cubic[0]<=I(north?'.00012':'.0011')[1])throw Error('polar coefficient or contraction ball');
  sides.push({input:toFloat(total)[1],Tnew:toFloat(map)[1],cubic:toFloat(cubic)[0]});
 }return sides;
}
const readpart=name=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-'+name+'-receipt.json',import.meta.url),'utf8'));
const natural=transferPositiveCaps(readpart('R539-middle-radial-coefficient'),readpart('R539-outer-polar-coefficient'),{field:extraField,amplitude:div(I('1.68235e-9'),I(16)),robin:[1.719628,1.398467],force:.03});
console.log(JSON.stringify({natural,cubic:polarCubic()}));
