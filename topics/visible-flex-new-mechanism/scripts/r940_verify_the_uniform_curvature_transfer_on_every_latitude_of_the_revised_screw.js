'use strict';
const {verifyPorts}=require('./r940_control_flat_material_ports_on_asymptotic_screw_edges_by_two_successive_changes_of_intrinsic_curvature.js');

// Terminal latitude in hundredths of pi, two tangent angles in half degrees, and curvature fraction in thousandths.
// Each row starts at the preceding row's terminal latitude. A fraction 1000 uses the same direction for direct flattening.
const latitudeDirections=[
  [1, 80, 1000, 80], [2, 340, 1000, 340], [59, 10, 1000, 10], [69, 20, 1000, 20], [75, 30, 1000, 30],
  [80, 40, 1000, 40], [81, 130, 1000, 130], [94, 120, 1000, 120], [97, 110, 1000, 110], [98, 130, 1000, 130],
  [99, 60, 1000, 60], [100, 0, 1000, 0], [103, 270, 1000, 270], [113, 280, 1000, 280], [119, 290, 1000, 290],
  [120, 300, 1000, 300], [121, 120, 985, 310], [123, 120, 930, 330], [132, 120, 930, 320], [137, 130, 930, 320],
  [139, 140, 930, 320], [140, 150, 985, 320], [141, 320, 1000, 320], [142, 140, 1000, 140], [143, 330, 930, 140],
  [144, 330, 550, 320], [145, 320, 550, 330], [147, 120, 930, 330], [148, 130, 930, 330], [149, 140, 930, 330],
  [153, 330, 1000, 330], [154, 330, 120, 340], [155, 340, 750, 150], [158, 340, 750, 330], [161, 330, 350, 340],
  [162, 340, 550, 330], [164, 320, 750, 340], [171, 350, 750, 330], [185, 340, 1000, 340], [188, 350, 550, 140],
  [189, 350, 550, 130], [190, 350, 550, 120], [191, 340, 550, 170], [192, 340, 550, 180], [193, 340, 550, 210],
  [194, 340, 750, 160], [199, 180, 1000, 180], [200, 170, 1000, 170], [201, 50, 1000, 50], [202, 20, 1000, 20],
  [259, 350, 1000, 350], [269, 340, 1000, 340], [275, 330, 1000, 330], [279, 320, 1000, 320], [280, 310, 1000, 310],
  [281, 230, 1000, 230], [284, 225, 1000, 225], [285, 250, 1000, 250], [294, 240, 1000, 240], [297, 250, 1000, 250],
  [299, 280, 1000, 280], [300, 0, 1000, 0], [302, 70, 1000, 70], [308, 90, 1000, 90], [313, 80, 1000, 80],
  [320, 60, 1000, 60], [321, 240, 985, 50], [323, 240, 930, 30], [332, 240, 930, 40], [337, 230, 930, 40],
  [339, 220, 930, 40], [340, 210, 985, 40], [341, 40, 1000, 40], [342, 220, 1000, 220], [343, 30, 930, 220],
  [344, 30, 550, 40], [345, 40, 550, 30], [347, 240, 930, 30], [349, 230, 930, 30], [353, 30, 1000, 30],
  [354, 30, 120, 20], [355, 20, 750, 210], [358, 20, 750, 30], [361, 30, 350, 20], [362, 20, 550, 30],
  [364, 40, 750, 20], [371, 10, 750, 30], [385, 20, 1000, 20], [388, 10, 550, 220], [389, 10, 550, 230],
  [390, 10, 550, 240], [391, 20, 550, 190], [392, 20, 550, 180], [393, 20, 550, 150], [394, 20, 750, 200],
  [399, 180, 1000, 180], [400, 170, 1000, 170],
];

function verify(){
  let previous=0;
  const cases=latitudeDirections.map(([last,first,f,second])=>{
    if(last<=previous||last>400||f<=0||f>1000)throw Error('invalid interval or fraction');
    const row=[previous,last,first,f,second];
    previous=last;
    return row;
  });
  if(previous!==400)throw Error('a part of the material meridian is missing');
  const results=verifyPorts(cases,12,true);
  if(results.some(x=>x.failed||x.minFirst<=0||x.minSecond<=0||x.minTransverse<=0||x.maxIntermediate>=1.13||x.maxFlat>=1.13))throw Error('a transfer could not be certified');
  return {intervals:results.length,oneStage:results.filter(x=>x.frac===1000).length,
    visits:results.reduce((n,x)=>n+x.visits,0),leaves:results.reduce((n,x)=>n+x.leaves,0),
    minFirst:Math.min(...results.map(x=>x.minFirst)),minSecond:Math.min(...results.map(x=>x.minSecond)),
    transversality:Math.min(...results.map(x=>x.minTransverse)),intermediate:Math.max(...results.map(x=>x.maxIntermediate)),
    flat:Math.max(...results.map(x=>x.maxFlat)),results};
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={verify,latitudeDirections};