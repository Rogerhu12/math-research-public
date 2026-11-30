'use strict';
// R351 retains the original R317 rigid frames at every phase of [0,1.15].
function calculate(hashRows){
 const P=prelim(4096,768),all=P.cmp.flat(),z=Math.max(...all.map(q=>q.r[1]));
 if(all.length!==1666||specs.some(a=>a[2]<=.23))throw Error('Wrong material arm sections');
 const oldRadius=dec(2.194),nonarmNorm=dec(1.707571),oldMixed=dec(3.634859);
 const B=dec(1.103406567),centralRho=plus(div(B,trig(div(pi,point(6)))[1]),dec(.020985));
 const centralNorm=root(plus(sq(centralRho),sq(dec(.771))));
 const centralMixed=root(plus(sq(plus(oldRadius,centralRho)),sq(plus(dec(.233),dec(.771)))));
 const innerRho=dec(.497),innerZ=dec(.96),innerNorm=root(plus(sq(innerRho),sq(innerZ)));
 const innerMixed=root(plus(sq(plus(oldRadius,innerRho)),sq(plus(dec(.233),innerZ))));
 if(Math.max(centralNorm[1],innerNorm[1],1.544347)>=nonarmNorm[0]||
    Math.max(centralMixed[1],innerMixed[1],3.570541)>=oldMixed[0])throw Error('A retained piece exceeds the stated envelope');
 const minLength=dec(3.4);
 if(trig(mul(pi,unit(7,144)))[0][0]<=div(mul(point(2),point(z)),minLength)[1])
   throw Error('The elevation coverage misses a long chord');
 let width=0,horizontal=0,direction=null;
 for(let j=0;j<192;j++){
  const e=pol(mul(mul(point(2),pi),unit(j,192)));
  for(let k=0;k<=7;k++){
   const [sin,cos]=trig(mul(pi,unit(k,144))),v=support(all,sv(e,cos),sin);
   const w=sub(point(v[1]),point(v[0]))[1];
   if(k===0)horizontal=Math.max(horizontal,v[1]);
   if(w>width){width=w;direction=[j,k]}
  }
 }
 const ca=trig(div(pi,point(192)))[1],gridCos=sub(plus(ca,trig(div(pi,point(288)))[1]),one);
 const armDiameter=Math.max(minLength[1],div(point(width),gridCos)[1]),rho=div(point(horizontal),ca);
 if(rho[1]>=oldRadius[0])throw Error('No transferrable reduction of the mixed envelope');
 const mixed=root(plus(sub(sq(oldMixed),sq(oldRadius)),sq(point(rho[1]))));
 const diameter=Math.max(armDiameter,2*nonarmNorm[1],mixed[1]);
 let separation=Infinity;
 for(let j=0;j<32;j++){
  const phase=mul(etaMax,cell(j,32));
  const parts=P.limbs.map((arm,i)=>spatial(arm.rows,frame2(P.cur,i,phase,P.f)));
  const a=support(parts[0],[one,zero],zero),b=support(parts[1],[one,zero],zero);
  separation=Math.min(separation,sub(point(a[0]),point(b[1]))[0]);
 }
 const p=pointInFrame(P.fr0[0],P.limbs[0].witness(19,-1)),q=pointInFrame(P.fr0[1],P.limbs[1].witness(72,-1));
 const expanded=mag(sminus(p,q))[0],u=pointInFrame(P.fr0[0],P.limbs[0].witness(59,-1));
 const carried=holdXY(u,P.fr0[1],P.fr1[1]),wr=mag(carried)[0];
 let heldArm=-Infinity,heldDirection=null;
 for(let j=32;j<=52;j++){
  const direction=pol(mul(pi,unit(j,72)));
  const mx=Math.max(...P.cmp.map(arm=>support(arm,direction,zero)[1]));
  const dist=div(sub(dot(carried,direction),point(mx)),mag(direction))[0];
  if(dist>heldArm){heldArm=dist;heldDirection=j}
 }
 const hold=Math.min(heldArm,sub(point(wr),nonarmNorm)[0]);
 const h=mul(plus(plus(plus(plus(dec(.115),dec(.24)),dec(.43)),dec(specs[1][2])),dec(.115)),trig(half(dec(1.45)))[1])[0];
 const ratio=a=>div(point(a),point(diameter))[0],quot=div(sub(point(expanded),point(diameter)),mul(point(2),point(diameter)))[0];
 const future=dec(.1062),current=dec(.115);
 const result={source_frame_k:kappa,phase:etaMax,lengths:specs.map(q=>q[2]),sections:all.length,section_table:hashRows(all),
   azimuths:192,elevations:8,phase_boxes:32,max_abs_z:z,maximum_width:width,worst_direction:direction,
   arm_diameter:armDiameter,arm_rho:rho[1],central_norm:centralNorm[1],central_mixed:centralMixed[1],
   inner_norm:innerNorm[1],inner_mixed:innerMixed[1],new_mixed:mixed[1],D_upper:diameter,
   all_phase_arm_separation:separation,H_diameter:h,expanded_distance:expanded,held_witness_radius:wr,
   held_direction_pi_over_72:heldDirection,held_minus_arms:heldArm,held_minus_all:hold,H_over_D:ratio(h),
   held_over_D:ratio(hold),quotient_over_D:quot,actual_reach_over_D:div(current,point(diameter))[0],
   future_reach_over_D:div(future,point(diameter))[0],future_curvature_times_reach:mul(future,dec(9.41))[1]};
 if(!(diameter<3.536597&&armDiameter<3.514280&&separation>1.018410&&result.future_reach_over_D>.03&&
     result.future_curvature_times_reach<1&&result.held_over_D>.23529287&&quot>.05087721&&result.H_over_D>.34))
   throw Error('The R351 phase/scaling/moving-arm proof did not pass');
 return result;
}

function build(original,hash){
 const sourceSHA=hash(original),split="if(typeof require==='function' && require.main===module){";
 const previous='const specs=[[1.45,true,1.15],[1.45,true,1.05]];';
 const next='const specs=[[1.45,true,.88],[1.45,true,.78]];';
 if(sourceSHA!=='045e7d5425d926a5ab8db3862def35bcf60fa73020f8a2becb5e3b92912a031e'||
    original.split(split).length!==2||original.split(previous).length!==2)throw Error('Different original R317 material/phase source');
 const core=original.split(split)[0].replace(previous,next);
 const check=new Function('hashRows',core+'\nreturn ('+calculate.toString()+')(hashRows);');
 const proof=check(rows=>hash(JSON.stringify(rows)));
 const metric={schema:'R351-short-terminal-arms-R369-closed-torus-metric-v1',phase_interval:['0','1.15'],held_initial_phase:'1.15',
   central:'R351 exact arc-length curvature and A*; R317 flattened shoulder patches',
   donor:'R358 gentle07 ds^2+f(s)^2du^2 on original cut at s=.7292',
   upper_bridge:'R369 fixed 181-angle 24/18 reference and its two end germs',
   nonarm_target:'a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275',
   reference_archive:'ea9ab70077db87f0fec4ad2b83ca194adde3abf8fd40f7ef3a0f34f7ca86c1bd',
   inner:'R365 noncircular isometric return cylinder, dz^2+(.45)^2du^2, z<=.96; reflection at z=0',
   arm_source:hash(core),terminal_straight_lengths:['0.88','0.78']};
 const metricSHA=hash(JSON.stringify(metric));
 const family={schema:'R351-short-terminal-arms-R369-actual-closed-family-v1',metric:metricSHA,
   donor:'5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90',
   toroidal_field:'8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76',
   toroidal_coefficient:'e1df6cff8acf9a581b14a879cac77349737686dca80017e92a283ef3e1d8c57b',
   fitted_packet:'b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498',
   whole_r369_geometry:'3a13af0b4561045287e44e99a93160c20775b1d270dd711adc4fddaf0c6d7f84',
   geometry_source:'0145ed0d23c27adf9488fdbf8f3e30ab9cdf0a4c8af39326fd8e0652decb1f17'};
 return {metric,metric_sha:metricSHA,family,family_sha:hash(JSON.stringify(family)),proof};
}

module.exports={build};

if(typeof require!=='undefined'&&require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const original=fs.readFileSync(path.join(__dirname,'2ecf-adjacent-low-ports-directed-geometry.cjs'),'utf8');
 console.log(JSON.stringify(build(original,b=>crypto.createHash('sha256').update(b).digest('hex'))));
}
