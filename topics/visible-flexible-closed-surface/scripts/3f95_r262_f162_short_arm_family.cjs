'use strict';
// Actual R372 receiving surface with the shortened R351/R317 arms.
const P=Object.freeze({
 target:'62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5',
 reference:'47288f91a8b1eff60e6d494eb6cb38f351eef6f3e3f82f590d0ec8d15d4dd8a9',
 reference_coef:'80f2e6cca5de968b81836ad104a5dcb2f7e208c4e32a323625b2d77bd103d19f',
 donor:'5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90',
 fitted:'c180c003f043eb3539ab78d845521fefb3998dcf1ee59dc4092e13f37125fe1d',
 spectral:'0f85cb34f401b396c9322db52e4006ef47459e8be40091dc283eedcfdd11e0a0',
 spectral_coef:'b9276130840044f3dbdfdd961ae3909611fc6d6c618c7269ceadcf0ebf927733',
 native:'1b98090e5af219c3588736bf4b0f5d91c3d95b62c882677b20d6ff92be7ab681',
 local:'210b6cdeceaa2a1dbbea9dee90330e7400e16041d0869dadca48aad44f7252ed',
 field:'f16276fb8eaf6106aab1e0607330b2cff547a45009b52b5c635aeee6ac366352',
 coefficient:'5564ed20b06d856577d886676c6c5309ab1ab6515f27c41bced61f04443b2f85',
 packet:'0931d278dc6f08473a9e97ad25643895ffedb1c3af8e10f56f330efe519c9fff',
 proof:'ae1b0dfe83805823148462f50ffdde2052c454e1569690e631347c634f3ef23e'
});
const original='045e7d5425d926a5ab8db3862def35bcf60fa73020f8a2becb5e3b92912a031e';
const shortSource='95072cb3268916763907b2f705629b66aaab79dc1413460a38e16836114be389';
const actual={area:.0837755671344621,rho:.4481453681637695,z:.7256485833512586,W:.14606244448470876,
 norm:1.7003572540827008,mixed:3.6336779812378994,sylvester:2.1483122350489804e-7,offset:.025570251243538178};
function bounds(arms,b){
 const arm=point(arms.arm_diameter),rho=point(arms.arm_rho),R=dec(2.194);
 const norm=Math.max(b.norm,arms.central_norm,arms.inner_norm,dec(1.544347)[1]);
 const mix=Math.max(b.mixed,arms.central_mixed,arms.inner_mixed,dec(3.570541)[1]);
 const mixed=root(plus(sub(sq(point(mix)),sq(R)),sq(rho)))[1];
 const D=Math.max(arm[1],mul(point(2),point(norm))[1],mixed);
 const h=Math.min(arms.held_minus_arms,sub(point(arms.held_witness_radius),point(norm))[0]);
 const quotient=div(sub(point(arms.expanded_distance),point(D)),mul(point(2),point(D)))[0];
 const ratio=q=>div(point(q),point(D))[0];
 return {nonarm_norm_upper:norm,nonarm_mixed_upper:mix,arm_to_nonarm_upper:mixed,initial_D_upper:D,
    H_over_D:ratio(arms.H_diameter),held_over_D:ratio(h),quotient_over_D:quotient,
    current_reach_over_D:div(dec(.115),point(D))[0],future_reach_over_D:div(dec(.1062),point(D))[0],
    future_rK:mul(dec(.1062),dec(9.41))[1]};
}
function build(arm,orig,hash){
 if(hash(arm)!==shortSource||hash(orig)!==original)throw Error('Wrong original R317 or shortened physical arm source');
 const module={exports:{}};
 new Function('module','require',arm)(module,undefined);
 const old=module.exports.build(orig,hash);
 if(old.proof.section_table!=='632f32c1e83f1fed796437725e1bff013aa26548bacc6159ed2049872b03fdd5'||
    old.metric_sha!=='05d2302afeb9a76423a3d0d2fb7af97669cfd930af70fe346113ffae66c76dd8')throw Error('Different authentic arm section table');
 const metric={schema:'R351-short-terminal-arms-R372-marked-torus-metric-v1',
   phase_interval:['0','1.15'],held_initial_phase:'1.15',arm_source:old.metric.arm_source,terminal_lengths:['0.88','0.78'],
   central:old.metric.central,donor:old.metric.donor,donor_cut:'0.7292',bare_bridge_target:P.target,reference_archive:P.reference,
   reference_coefficient:P.reference_coef,reference_shape:[-.006056192172431481,.00013272562962934228],
   width:.0001,bridge_length:1.4679531693636219,mean_angles:181,inner_metric:'dz^2+(.45)^2du^2 with reflected inner seam'};
 const metricSHA=hash(JSON.stringify(metric));
 const fixed={native:P.native,local:P.local,fitted:P.fitted,spectral:P.spectral,spectral_coefficient:P.spectral_coef,
    donor:P.donor,actual_receiver_shape:[-.006131324937858399,.000041020180411833825]};
 const family={schema:'R351-short-terminal-arms-actual-composite-pairs-family-v1',complete_metric:metricSHA,...fixed,
    physical:P.field,coefficient:P.coefficient};
 const core=orig.split("if(typeof require==='function' && require.main===module){")[0];
 const use=new Function('arms','b',core+'\nreturn ('+bounds.toString()+')(arms,b);');
 const mount=use(old.proof,actual);
 if(!(actual.area>.015&&actual.rho-.115>.3&&actual.z>.348&&actual.W>.115&&actual.sylvester>0&&actual.offset<1&&
       mount.initial_D_upper<3.536597&&mount.held_over_D>.2&&mount.quotient_over_D>.05&&mount.future_rK<1&&mount.future_reach_over_D>.03))
    throw Error('The R372 full-domain geometry fails the shortened physical arms');
 return {metric,metric_sha:metricSHA,family,family_sha:hash(JSON.stringify(family)),fixed_image:fixed,
     exact_R372_coverage:{field:P.field,coefficient:P.coefficient,source_packet:P.packet,proof:P.proof,
       leaves:20131840,finest_units:20480,remaining:0,gram_upper:.0009992229019305542,
       gram_lower:.0007359029607845159,original_96_same_target_lower:.001074254706013308,
       curvature_bound:8.65,absolute_reach:.115,...actual},
     current_short_arms:mount,arm_sections:old.proof.section_table,
     continuation_geometry:{absolute_reach:.1062,curvature:9.41,support:.1062,min_height:.348,
       max_nonarm_norm:1.707571,max_mixed_at_2_194:3.634859,
       diameter_upper:old.proof.D_upper,reach_over_D:old.proof.future_reach_over_D,curvature_times_reach:old.proof.future_curvature_times_reach}};
}
function repository(){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const read=name=>fs.readFileSync(path.join(__dirname,name),'utf8');
 return build(read('3f95_short_r351_reduced_torus_arms.cjs'),read('2ecf-adjacent-low-ports-directed-geometry.cjs'),
             x=>crypto.createHash('sha256').update(x).digest('hex'));
}
module.exports={P,build,repository};
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(repository()));
