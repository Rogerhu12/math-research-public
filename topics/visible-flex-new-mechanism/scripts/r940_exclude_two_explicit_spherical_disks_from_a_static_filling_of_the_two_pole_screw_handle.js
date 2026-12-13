'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');

function certify(){
 const {base,cfg}=certifiedBase(),{I,Q,one,zero,pi,add,sub,neg,mul,div,sq,root,trig,scale}=base.g;
 const F=1152,B=makeSharedLatitudeTable(base,F,16),R=Q(87,100),deg=x=>div(scale(pi,x),I(180)),sin=x=>trig(deg(x),false),cos=x=>trig(deg(x),true);
 const dot=(u,v)=>u.map((x,i)=>mul(x,v[i])).reduce(add),minus=(u,v)=>u.map((x,i)=>sub(x,v[i])),scl=(u,v)=>u.map(x=>mul(x,v)),cross=(u,v)=>u.map((x,i)=>{const j=(i+1)%3,k=(i+2)%3;return sub(mul(u[j],v[k]),mul(u[k],v[j]));});
 const y=Q(198,100),t=mul(sq(y),Q(1,10)),rem=I(0,1.e-12);let H=one,G=mul(y,Q(1,10)),a=one,b=G;
 for(let i=1;i<=6;i++){a=div(mul(a,t),I(2*i*(2*i-1)));b=div(mul(b,t),I(2*i*(2*i+1)));H=add(H,a);G=add(G,b);}
 H=add(H,rem);G=add(G,rem);const radius=div(H,root(sub(one,sq(G)))),Z=sub(y,mul(mul(y,sq(y)),[Q(1,600)[0],Q(194,100000)[1]])),zc=add(Z,mul(radius,G));
 function old(h,i){const t=relativeTongueTable(B,cfg,...Q(h,1000),F,16,121,192),N=t.anchor.N,T=t.anchor.T,E=scl(T,div(one,root(dot(T,T)))),J=cross(E,N),O=minus(t.anchor.v[0],N);
    const v=minus(t.midpoints[3*i+1].v[2],O);return [E,N,J].map(q=>dot(q,v));}
 const cases=[{part:'positive elbow hemisphere',h:1557,i:297,tilt:38,angle:37,n:[zero,cos(38),sin(38)],c:[I(2),zero,I(2)],a:one},
 {part:'negative pole sphere',h:-245,i:217,tilt:18,angle:28,n:[neg(sin(18)),cos(18),zero],c:[neg(zc),zero,zero],a:radius}];
 return cases.map(({part,h,i,tilt,angle,n,c,a})=>{
    const p=old(h,i),q=add(a,R),d=minus(p,c.map((z,k)=>add(z,mul(q,n[k])))),distance=root(dot(d,d));
    const v=minus(p,c),vn=dot(v,n),vx=cross(v,n),vt=root(dot(vx,vx));
    if(vn[0]<=0 || angle>=90)throw Error('Projected cap test left its acute domain');
    const minDot=sub(mul(vn,cos(angle)),mul(vt,sin(angle)));
    const bound=root(sub(add(dot(v,v),sq(q)),scale(mul(q,minDot),2))),deficit=sub(scale(R,2),bound);
    const area=mul(scale(pi,2),sub(one,cos(angle)));
    return {part,pitch:h/1000,materialTurn:[2*i+1,768],tilt,angle,centerUpper:distance[1],wholeCapUpper:bound[1],stableDeficit:deficit[0],missingGauss:area[0],missingArea:mul(sq(a),area)[0]};
 });
}
if(require.main===module){const r=certify();console.log(JSON.stringify(r));if(r.some(v=>v.stableDeficit<=.01))throw Error('Insufficient obstruction');}
module.exports={certify};