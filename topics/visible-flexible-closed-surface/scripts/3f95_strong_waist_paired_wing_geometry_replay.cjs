'use strict';
const P=require('./3f95_strong_waist_paired_wing_live.cjs'),R=require('./3f95_strong_waist_paired_wing_refinement.cjs'),
 T=require('./3f95_strong_waist_paired_wing_chebyshev.cjs'),Q=require('./3f95_strong_waist_paired_wing_geometry_exchange.cjs');
const grids=[[12,25,7,.211,.487],[15,31,9,.631,.219],[19,39,13,.423,.795]];
function options(temporal,steps){return {generator:temporal.produce,compact:true,nr:4,mu:7,temporal:3,steps,grids};}
function firstStage(){
 const low=P.run({steps:8,compact:true});
 return R.run({steps:10,compact:true},{nr:2,mu:4,c:low.coefficients});
}
function finiteStage(parent,temporal){return R.run(options(temporal,3),parent);}
function constrainedStage(parent,temporal,steps=4){return R.run({...options(temporal,steps),
  diameterTest:Q.diameterTest,extraContacts:g=>Q.geometryContacts(g)},parent);}
function replay(steps=4){
 const temporal=T.spectral(8),old=firstStage(),a=finiteStage(old,temporal);
 const b=constrainedStage(a,temporal,steps);return {old,a,b,temporal};
}
module.exports={grids,options,firstStage,finiteStage,constrainedStage,replay};
