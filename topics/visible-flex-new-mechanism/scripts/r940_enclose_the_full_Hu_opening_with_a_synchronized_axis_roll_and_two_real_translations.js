'use strict';
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const profile=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');
const knots=[[0,[0,31093,0,0]],[1,[10000,23000,-1500,800]],[2,[52000,22300,-3000,1600]],[3,[82000,23700,-4600,2700]],[4,[100375,24969,-6125,3844]],[8,[101188,24688,-7000,3937]],[12,[104062,24606,-9437,6375]],[16,[107541,24794,-12437,10313]],[20,[109750,23844,-8312,7969]],[28,[117063,24219,-5688,10781]],[36,[121750,22813,-6125,11625]],[44,[124250,19813,-4375,9562]],[52,[126750,16719,-3063,8156]],[60,[131810,14762,-2563,8531]],[68,[138750,13156,8313,-10031]],[76,[140500,7250,3500,-2063]],[80,[143955,6231,-63,-375]],[90,[143955,6231,-63,375]],[100,[143955,6231,-63,-469]]];
function encloseHuSynchronizedAxis(g,profile,clock,nt=8,ns=80){
 const {I,Q,k,one,zero,add,sub,mul,div,sq,scale,neg,root,expneg}=g;
 const {Jedge,C,B,W,trig,lowAngle}=profile(g,4000,8,10,86,true);
 const ds=Q(2,5*ns),a=Q(7,25),d=mul(k,a),half=Q(32,1000),u=Q(589,10000),zmax=add(u,half),R=Q(270259,1000000);
 const q=mul(u,lowAngle(div(add(u,mul(Q(65,1000),mul(Q(4,10),B))),W))),pad=[-q[1],q[1]];
 const hmax=mul(Q(31,500),mul(root(div(mul(k,I(6435)),mul(a,sq(sq(sq(W)))))),mul(sq(sq(u)),u)));
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 const ex=[[],[]];for(let side=0;side<2;side++)for(let i=0;i<=ns;i++){const e=expneg(scale(ds,6*i));ex[side].push(side?e:div(one,e));}
 function rad(p){const p2=sq(p),c=Q(123,1000);
  const sign=c=>{const jj=sub(I(C[0]),mul(d,c));return sub(mul(mul(c,jj),sub(sq(jj),p2)),mul(mul(d,p2),sub(one,sq(c))));};
  let l=0,h=c[1];if(sign(I(h))[0]<=0)throw Error('unbracketed');for(let i=0;i<38;i++){const m=(l+h)/2,w=sign(I(m));if(w[0]>0)h=m;else if(w[1]<0)l=m;else break;}
  const D=add(one,div(mul(C,I(h)),d));return div(root(sub(sq(Jedge),p2)),mul(k,root(D)))[0];}
 const val=(k,j)=>j===1&&k[0]===0?div(one,g.k):Q(k[1][j],100000);
 const rows=[];let worst=10,location=null;
 for(let n=1;n<clock.length;n++){let minimum=10;
  const prev=clock[n-1],cur=clock[n];for(let j=0;j<nt;j++){
   const t0=Q(prev[0]*nt+(cur[0]-prev[0])*j,80*nt),t1=Q(prev[0]*nt+(cur[0]-prev[0])*(j+1),80*nt);
   const t=[Math.min(1,Math.max(0,t0[0])),Math.min(1,Math.max(0,t1[1]))],mix=(x,y,m)=>div(add(scale(x,nt-m),scale(y,m)),I(nt)),
     basis=i=>hull(mix(val(prev,i),val(cur,i),j),mix(val(prev,i),val(cur,i),j+1));
   const A=basis(0),yc=basis(1),ca=trig(A,true),sa=trig(A,false),rfar=rad(mul(Q(4,5),I(t[1]))),z=[-zmax[1],zmax[1]];
   const upper=(x,y)=>root(add(sq(sub(mul(ca,x),mul(sa,z))),sq(sub(y,yc))))[1];
   let rnear=0;
   if(prev[0]>=80){rnear=upper(I(-.459,.459),I(-hmax[1],hmax[1]));}
   else for(let side=0;side<2;side++){
    let angle=zero,x=zero,y=zero;
    for(let i=0;i<ns;i++){
     const e=hull(ex[side][i],ex[side][i+1]),den=add(one,mul(t,sub(e,one)));
     const ff=div(mul(k,sub(one,t)),den),angle1=add(angle,mul(ff,ds)),beta=hull(angle,angle1),x1=add(x,mul(ds,trig(beta,true))),y1=add(y,mul(ds,trig(beta,false)));
     const X=hull(x,x1),Y=hull(y,y1);
     rnear=Math.max(rnear,upper(add(side?neg(X):X,pad),add(Y,pad)));angle=angle1;x=x1;y=y1;
    }
   }
   const delta=sub(I(rfar),I(rnear))[0];minimum=Math.min(minimum,delta);if(delta<worst){worst=delta;location=[n,j,t,rfar,rnear];}
  }rows.push(minimum);
 }return {timeSubintervals:nt*(clock.length-1),longitudinalCellsPerSide:ns,allTimeLower:worst,location,intervalMinimum:rows,radius:R};
}
module.exports={knots,encloseHuSynchronizedAxis};
if(require.main===module){const result=encloseHuSynchronizedAxis(geometry(100,0,true),profile,knots,12,96);if(result.allTimeLower<=.540519)throw Error("radius gap");console.log(JSON.stringify(result));}
