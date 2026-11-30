'use strict';
// R366 contains the entire high turning crown and both reflected halves.
// This changes the terminal straight lengths of exactly the two original R317 arms.
const originalSHA='045e7d5425d926a5ab8db3862def35bcf60fa73020f8a2becb5e3b92912a031e';
const armSHA='95072cb3268916763907b2f705629b66aaab79dc1413460a38e16836114be389';
const originalProof='3767cc70449e1fe2f3e07fa1afd6de696ec7e7695fd55116710a39b08cb8d079';
const prior={base:'c4b3713f461de59034b6744fb7197f5af6de70c003b0f6a045341896adf3a36d',
base_coefficient:'3d2731f7418ef866c1a3429dcd56e4c3b8da7c49bea1af7037ab2f997a865587',
increment:'97ee90654c9fb86399956ab7e970631eadfc8aa340d5d8247b7eae7e88a61942',
coefficient:'1aa1cc0d39dbecaefcc85c11790453e2d1f43f88c9183aacbbbab6018810f38e',
target:'a1b9686566539dd1d595ff96608057b969af516f55af9f0efa0e5b16e7da36e0',
metric_upper:.031579263213909484,bridge_norm:1.6850921535,bridge_mixed:3.597438915};
function single(text,old,val){
 if(text.split(old).length!==2)throw Error('An authenticated R317 source replacement changed');
 return text.replace(old,val);
}
function crown(){
 const S=q=>mul(mul(sq(q),q),plus(point(10),mul(q,sub(mul(point(6),q),point(15)))));
 const r=q=>plus(dec(.45),mul(dec(.6),S(q)));
 const g=q=>{const x=mul(q,sub(one,q));return plus(dec(1.25),plus(x,sq(x)))};
 let norm=0,mixed=0;
 for(let j=0;j<16384;j++){
    const l=point(j/16384),h=point((j+1)/16384);
    // S5 increases. q(1-q) increases to 1/2 and decreases afterwards;
    // 1/2 is an exact panel boundary.
    const rho=r(h)[1],z=Math.max(g(l)[1],g(h)[1]);
    norm=Math.max(norm,root(plus(sq(point(rho)),sq(point(z))))[1]);
    mixed=Math.max(mixed,root(plus(sq(plus(dec(2.194),point(rho))),sq(plus(dec(.233),point(z)))))[1]);
 }
 const q=point(11/16),chord=mul(point(2),root(plus(sq(r(q)),sq(g(q)))));
 return {panels:16384,norm,mixed,retained_reflected_diameter_lower:chord[0]};
}
function build(original,reduced,hash){
 if(hash(original)!==originalSHA||hash(reduced)!==armSHA)throw Error('The genuine full R317 arm source is missing');
 const canonical=original.split("if(typeof require==='function' && require.main===module){");
 if(canonical.length!==2)throw Error('Missing canonical interval arithmetic');
 const armCore=single(canonical[0],'const specs=[[1.45,true,1.15],[1.45,true,1.05]];','const specs=[[1.45,true,.92],[1.45,true,.82]];');
 const initial=reduced.indexOf('function calculate(hashRows){'),next=reduced.indexOf('\nfunction build(',initial);
 if(initial<0||next<0)throw Error('Missing authenticated full support sweep');
 let sweep=reduced.slice(initial,next);
 sweep=single(sweep,'nonarmNorm=dec(1.707571)','nonarmNorm=dec(1.78068)');
 sweep=single(sweep,'innerRho=dec(.497),innerZ=dec(.96)','innerRho=dec(.45),innerZ=dec(1.25)');
 sweep=single(sweep,'future=dec(.1062)','future=dec(.107)');
 sweep=single(sweep,'mul(future,dec(9.41))','mul(future,dec(9.34))');
 const k=sweep.indexOf(' if(!(diameter<3.536597'),end=sweep.indexOf(' return result;',k);
 if(k<0||end<0)throw Error('Missing old geometry budget');
 sweep=sweep.slice(0,k)+sweep.slice(end);
 const calculate=new Function('sectionHash',armCore+'\nreturn {arms:('+sweep+')(sectionHash),crown:('+crown.toString()+')()};');
 const out=calculate(rows=>hash(JSON.stringify(rows))),a=out.arms,c=out.crown;
 if(!(a.sections===1666&&a.section_table==='9f9586fb6d43bde9de4f2fe511ae2570e84710c39621f0d3aad88e37aba684fe'&&
      c.norm<1.78068&&c.mixed<3.634859&&c.retained_reflected_diameter_lower>3.56117&&
      prior.bridge_norm<1.78068&&prior.bridge_mixed<3.634859&&a.arm_diameter<3.545445&&a.new_mixed<3.549769&&
      a.D_upper<3.561361&&a.all_phase_arm_separation>.99257&&a.held_over_D>.23365&&a.quotient_over_D>.05410&&
      a.H_over_D>.36149&&a.actual_reach_over_D>.03229&&a.future_reach_over_D>.03004&&a.future_curvature_times_reach<1))
      throw Error('Actual R366 turning crown and the middle-length R317 arms do not share the claimed diameter and geometry budgets');
 const metric={schema:'R351-R317-92-82-R366-ascending-complete-metric-v1',phase:['0','1.15'],tight_held_phase:'1.15',
   original_R351_curve:'true D3 R351 moment curve and original R311 shoulders',arm_source:hash(armCore),
   terminal_straights:['0.92','0.82'],native_field:'5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90',
   native_manifest:'7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e',
   donor_cut:'0x1.b333333333333p-1',physical_length:'0x1.a2c71376e98dfp-2',
   right_cut:'0x1.1eb851eb851ecp-4',crown_B:'21/20',crown_H:'5/4',inner:'9/20',core_radius:'3/5',
   metric:'R366-3 g_asc,0; 181 exact angular means of the bare bridge, physical end window 1/5000, both exact germs',
   numerical_observer:prior.target,lower:'fixed reflection z=0 and reversal of material meridian'};
 const target=hash(JSON.stringify(metric));
 const family={schema:'R366-middle-arms-c4b3-plus-97ee-actual-positions-v1',complete_metric:target,
    base:prior.base,base_coefficient:prior.base_coefficient,increment:prior.increment,coefficient:prior.coefficient};
 const familySHA=hash(JSON.stringify(family));
 return {complete_metric:metric,complete_metric_sha256:target,actual_family:family,actual_family_sha256:familySHA,
      section_source:armSHA,geometry:out,original_R373:originalProof,own_gram_upper:prior.metric_upper,
      current_radius:.115,prospective_radius:.107,prospective_curvature_cap:9.34};
}
module.exports={build};
if(typeof require!=='undefined'&&require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const read=p=>fs.readFileSync(path.join(__dirname,p),'utf8');
 console.log(JSON.stringify(build(read('2ecf-adjacent-low-ports-directed-geometry.cjs'),read('3f95_short_r351_reduced_torus_arms.cjs'),
                                 s=>crypto.createHash('sha256').update(s).digest('hex'))));
}
