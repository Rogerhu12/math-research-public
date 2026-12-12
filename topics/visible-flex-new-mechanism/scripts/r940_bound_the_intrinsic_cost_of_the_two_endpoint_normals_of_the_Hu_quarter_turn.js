'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
function certifyHuQuarterTurnEndpointNormals(g,profileTool){
 const {I,Q,k,pi,one,zero,add,sub,mul,div,sq,neg,root,scale}=g,N=4000;
 const {J,Jedge,B,W,cs,du,lowAngle,angleAt,trig}=profileTool(g,N,8,10,86,true);
 const end=Q(2,5),s1=neg(end),s2=Q(-2,9),u=Q(589,10000),w=mul(Q(86,100),B),cy=Q(14,125),R=Q(4,25),side=Q(32,1000);
 const sh=mul(Q(65,1000),mul(Q(4,10),B)),th=lowAngle(div(add(u,sh),W)),sn0=trig(th,false),co0=trig(th,true),q=I(-mul(u,th)[1],0),nz=I(-div(sn0,co0)[1],0),nv=I(co0[0],1),Z=add(side,mul(u,nv));
 const rn=sub(div(one,k),q),rf=div(Jedge,k),a=mul(k,s1),b=mul(k,s2),ca=trig(a,true),sa=trig(a,false),cb=trig(b,true),sb=trig(b,false);
 const X=[mul(rn,sa),sub(div(one,k),mul(rn,ca)),Z],n=[mul(nv,sa),neg(mul(nv,ca)),nz];
 const idx=86*N/100,c=trig(angleAt(idx),true),sn=trig(angleAt(idx),false);
 let zf=side;for(let i=idx;i<N;i++)zf=sub(zf,mul(du,cs[i]));
 const Y=[zf,sub(cy,mul(rf,cb)),neg(mul(rf,sb))],m=[neg(sn),neg(mul(cb,c)),neg(mul(sb,c))];
 const dot=(a,b)=>a.reduce((t,v,i)=>add(t,mul(v,b[i])),zero),d=Y.map((v,i)=>sub(v,X[i])),ell=root(d.reduce((t,v)=>add(t,sq(v)),zero));
 const abs=x=>I(x[0]>0?x[0]:x[1]<0?-x[1]:0,Math.max(-x[0],x[1])),u1=div(abs(dot(d,n)),ell),u2=div(abs(dot(d,m)),ell);
 function debt(y){let pow=y,coef=one,total=zero;for(let i=1;i<=32;i++){pow=mul(pow,sq(y));coef=mul(coef,Q(2*i-1,2*i));total=add(total,div(mul(coef,pow),I(2*i+1)));}return total;}
 let route=zero;const jjrow=[],coeff=[];const width=sub(w,u),dt=div(width,I(N)),slope=div(sub(s2,s1),width),changed=mul(Q(4,10),B);
 for(let i=0;i<N;i++){const l=add(u,scale(dt,i)),h=add(u,scale(dt,i+1)),arg=l[0]<changed[1]?add(h,sh):h;
  const id=Math.min(N,Math.ceil(div(arg,du)[1])),jj=J[id][1];jjrow.push(jj);coeff.push(Math.round(65536/(jj*jj)));}
 const total=coeff.reduce((a,b)=>a+b,0);for(let i=0;i<N;i++){const ds=mul(sub(s2,s1),Q(coeff[i],total));route=add(route,root(add(sq(dt),sq(mul(I(jjrow[i]),ds)))));}
 const initialDiameter=scale(mul(rf,trig(mul(k,end),false)),2);
 if(initialDiameter[0]<=scale(R,10)[1]||ell[0]<=mul(R,pi)[1])throw Error('radius or disjoint endpoint angular intervals not secured');
 const stretch=add(ell,mul(R,add(debt(u1),debt(u2)))),square=sq(div(I(stretch[0]),I(route[1]))),fixed=sub(square,one)[0],common=div(sub(square,one),add(square,one))[0];
 if(common<=1.e-6)throw Error('no obstruction on this enclosure');
 return {initialDiameter,chord:ell,absoluteNormalCosines:[u1,u2],newLengthLower:stretch[0],oldLengthUpper:route[1],fixedMetricErrorLower:fixed,freeCommonErrorLower:common};
}
module.exports=certifyHuQuarterTurnEndpointNormals;
if(require.main===module)console.log(JSON.stringify(certifyHuQuarterTurnEndpointNormals(geometry(100,0,true),profile)));
