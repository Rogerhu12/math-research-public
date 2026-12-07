import {I,U,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {northKAM} from './2026-12-07-e68bc6c3-R556-full-return-kam.mjs';
const S=(...xs)=>xs.map(I).reduce(add),P=(...xs)=>xs.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),E=(...xs)=>exp(P(...xs)),K=(x,n)=>P(...Array(n).fill(x)),one=I(1);
const lower=(x,y)=>{if(!(I(x)[0]>I(y)[1]))throw Error('lower '+toFloat(I(x))+' vs '+y);};
const upper=(x,y)=>lower(y,x);
const realZ=[['3.266e-10','8.844e-9','1.400e-9','1.37955e-6','3.42514e-7','7.3185e-8'],
 ['3.266e-10','8.029e-9','1.400e-9','1.37955e-6','3.4063e-7','7.3185e-8'],
 ['3.266e-10','4.557e-9','8.897e-10','2.84563e-7','1.23115e-7','3.0521e-8']];
const w='1.724',u='.4',w2=K(w,2),width='.00342',d=K(width,2),amp='2.32',xi='2.483e-7';
const raw=([v,p,a,s,m,b])=>[I(v),P(w,p),P(w,a),S(P(w2,s),P(u,w,p)),S(P(w2,m),P(u,w,a)),S(P(w2,b),P(u,w,p))];
const pulse=[P(d,amp),P(width,amp),P(d,'.789'),I(amp),P(width,'.789'),P(d,'3.14')];
const old=raw(['1.34e-8','3.46e-7','2.15e-8','.00002018','.00000190','.000000224']);
const oldExtra=['9.285e-11','3.54e-11','2.565e-11','3.07e-9','3.186e-10','2.3085e-10'];
const ratio=old.map((o,i)=>D(S(P(raw(realZ[0])[i],E(24,'2.57','.045')),P(xi,pulse[i],E(3,'2.57','.045')),i?0:'9e-11'),P(S(o,oldExtra[i],P('3.26e-6',pulse[i])),E(3,'2.57','.185'))));
ratio.forEach(x=>upper(x,'.954'));
const rootRatio=(side,r,ro)=>{
 const [p,a,b]=side===1?['1.314386e-7','2.146526e-8','1.656484e-7']:['9.276410e-8','1.364751e-8','8.672371e-8'];
 const old4=[S('1.3388351e-8','5.702e-12','8.960e-11'),S(P(w,p),'7.082e-11'),S(P(w,a),'5.1318e-11'),S(P(w2,b),P(u,w,p),'6.16e-9')];
 return [0,1,2,5].map((idx,i)=>D(S(P(raw(realZ[side])[idx],E(24,'2.57',r)),i?0:'8.960e-11'),P(old4[i],E(3,'2.57',ro))));};
for(const s of [1,2])for(const [r,ro] of [['.028','.12'],['.020','.060']])rootRatio(s,r,ro).forEach(v=>upper(v,1));
upper(D(P(sqrt(I(8)),E(24,'2.57','.045'),'4.505093e-11'),P(E(3,'2.57','.185'),'2.135727e-9')),'.242');
upper(D(1,E(3,'2.57','.185')),'.242');
upper(D(P(w,'8.897e-10',E(24,'.026')),P(S(P('6.021','2.135727e-9'),'2.565e-11'),E(3,'2.57','.185'))),'.056');
upper(D('5.7e-12',D(P('4.468','1.3351e-10'),'2.2')),'.056');
const qS='1.007005',qN='.919528',bN='.723233',qp='1.000004';
const im=E(S('.318646','.020056')),ip=E('.020056');
const body=P('.242','5.494166e-8'),edge=P('.056','4.378877e-8');
const rawReturn=P(3,S(D(P(S(1,im),body),bN),P(S(1,'2.174251'),edge)));
upper(rawReturn,'1.56e-7');upper(P('.01160','3.765903'),'.045');upper(P('.01160','2.174251'),'.026');
const tau=D(sub(I('.010'),I('.0027')),sub(I('.042'),I('.0027'))),oldReturn=exp(S(P(sub(one,tau),log(I('4.62e-10'))),P(tau,log(I('.164')))));
upper(S(oldReturn,P('1.138',rawReturn)),'2.05e-7');
const returnRows=[[42,53],[33,47],[28,44],[23,44]].map(([f,r])=>northKAM('.0100','.000000205',f,r));
const [ra,rb,rc,rd]=returnRows;
lower(ra.minRealLabelDerivative,'.989718');upper(ra.maxLabelDerivative,'1.010295');
lower(rd.actualLabelRadius,'.0055455');upper(D(sub(I(rb.maxLabelDerivative),one),rb.actualLabelRadius),'4.31');
upper(D(P(2,sub(I(rc.maxLabelDerivative),one)),K(rc.actualLabelRadius,2)),'2100');
upper(P(qS,qp,D('2.701219','1.120706'),ip,'.014'),'.045');upper(P(qS,'1.395037','.014'),'.020');upper(P(qS,qp,D(ip,bN),'.014'),'.026');
upper(D(P(w,'1.400e-9',E(24,'2.57','.020')),P(S(P('6.021','2.135727e-9'),'5.1318e-11'),E(3,'2.57','.060'))),1);
const oneFoot=P(3,'1.138',S(edge,D(P('2.225011',ip,'3.606e-8'),bN),D(body,bN)));
upper(oneFoot,'1e-6');
upper(P(qS,'1.395037','.013'),'.028');upper(P(qN,'2.257559','.013'),'.028');
const comp=(f,g)=>[P(f[0],g[0]),P(f[1],g[1]),S(P(f[2],K(g[1],2)),P(f[1],g[2])),S(P(f[3],K(g[1],3)),P(3,f[2],g[1],g[2]),P(f[1],g[3]))];
const inverse=([m,M,b,c])=>[D(1,M),D(1,m),D(b,K(m,3)),S(D(c,K(m,4)),D(P(3,K(b,2)),K(m,5)))];
const hs=inverse(['.9999728693','1.0000271307','.054035','79.78924']);
const out=[['.81348742','1.52339064','7.414657','1906.74791'],['.90493466','1.13516476','.474707','273.10714']].map((ps,side)=>{
 const e=I(side?'.000002231':'.000007634'),r=I('.013'),rr=inverse([sub(one,e),S(1,e),D(e,r),D(P(2,e),K(r,2))]);
 const tmp=side?[0,0,0,0].map(I):comp([0,D('1e-6','.014'),D('2e-6',K('.014',2)),D('6e-6',K('.014',3))],ps);
 const sm=[sub(hs[0],tmp[1]),S(hs[1],tmp[1]),S(hs[2],tmp[2]),S(hs[3],tmp[3])];
 return comp(rr,comp(ps,inverse(comp(['.989718','1.010295','4.31','2100'],sm))));});
const price=out.map(row=>row.map((x,i)=>toFloat(x)[i===0?0:1]));

// Wide baseline and the small angular graph transfer in native curvature angles.
upper(P('1.007006',D('2.701219','1.120706'),ip,'.073'),'.185');
upper(P('1.007006',D(ip,bN),'.073'),'.104');
upper(P('.919528',D('2.701219','1.120706'),'.073'),'.185');
upper(P('.919528',D(1,bN),'.073'),'.104');
const aS=P('1.138','1.007006',D(ip,bN)); upper(aS,'1.62');
upper(P('.073','1.395037','1.007006'),'.185');
const realA=D(1,P('1.523391','1.0000271307'));lower(realA,'.6564');
const phiOld=P('.012','1.000007634');
upper(phiOld,'.01200010');
const t2=K(D('.01200010','.073'),2);
const oldRe=sub(realA,D(P('1.62',t2),sub(one,t2))); lower(oldRe,'.611');
const diskFee=D('1e-6',sub(I('.014'),I('.01200010')));
const shiftedRe=sub(oldRe,S(diskFee,P('.000007634',S('1.62',diskFee))));
lower(shiftedRe,'.610'); lower(P('.012','.610'),'.00731');
const hRe=sub(one,sub(I(rd.maxLabelDerivative),one));lower(hRe,'.95446');
lower(P('.0055455',hRe),'.00529');upper(D(1,P('.610',hRe)),'1.719');
console.log(JSON.stringify({ratios:ratio.map(x=>toFloat(x)[1]),northReturn:toFloat(rawReturn)[1],D_S:toFloat(oneFoot)[1],KAM:returnRows.map(z=>[z.actualLabelRadius,z.minRealLabelDerivative,z.maxLabelDerivative]),inverse:price,strip:.00529,inverseDerivative:1.719}));

