"use strict";
// Integer comparisons for the bottom support contact of the R414 endpoint sets.
function verify(){
 const scale=100000n,x=84000n,y=7760n,z=442n;
 const areaSquared=(x*y)**2n+(x*z)**2n+(y*z)**2n;
 if(1000n**2n*areaSquared>=66n**2n*scale**4n)throw Error("active plane contact area");
 if(850n*80n<=66000n)throw Error("static rectangle contact area");
 const a=425n,b=659n,L2=a*a+b*b;
 if(4n*(b*b-a*a)**2n>=690n**2n*L2)throw Error("second normal-measure moment");
 if(3n*b*b<=a*a)throw Error("third normal-measure moment");
 // Physical y=.005 lies in the projected grip at both endpoints, even after worst drift.
 if(500000n<=465000n+855n || 500000n>=505000n-855n)throw Error("common grip ordinate");
 return {activeAreaUpper:".066",bottomAreaLower:".068",secondFourierSign:-1,thirdFourierImaginarySign:1};
}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={verify};
