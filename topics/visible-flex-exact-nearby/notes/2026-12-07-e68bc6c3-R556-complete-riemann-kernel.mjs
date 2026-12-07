// Actual R556 data from the directed impulse, signed-radial and first-phase enclosures.
const L=1.561,B=.385,W=.627,w=1.725,ell=2.74,F=.00061;
const dz=3.281e-6*5.156,regular=1.882200054+.765534753;
const e1=Math.exp(.015657),e2=Math.exp(.385036),za=.96;
const d1=.5*(L*.0011+23*dz+L*.00024)+ell*e1*dz;
const d0=.5*L*.0011+2*e2/ell*(dz/B+za*L*1.3e-6/B**2)
   +3*e2*w*w*F*5.156/(ell*B*W);
const edge=2*.000102*(.5*13.2+.5*23*.05+ell*e1*.05+2*e2*.05/(ell*B));
const rate=regular+d0+d1+edge;
const south=(1.867241+.000080)/2,north=(.695801+.004401)/2;
const curvature=Math.max(za*Math.exp(south),za*Math.exp(north),.396*Math.exp(south+north));
const C=.5*curvature*Math.sqrt(7.04/W)*Math.exp(rate);
if(rate>=2.715||C>=62)throw Error('complete impulse');
console.log(JSON.stringify({dz,d1,d0,edge,rate,south,north,curvature,C}));
