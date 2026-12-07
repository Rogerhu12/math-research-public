'use strict';
// A positive-width interval is exactly Euclidean. For v=(t-a)/(b-a),
// the normalized bump and every derivative vanish at either open endpoint.
function gate(t,a=.045,b=.31){
 if(t<=a)return [0,0,0];if(t>=b)return [1,0,0];
 const z=(t-a)/(b-a),s=1-z,U=-1/z+1/s,V=1/(z*z)+1/(s*s),Z=-2/(z*z*z)+2/(s*s*s),L=b-a;
 const e=Math.exp(-Math.abs(U));if(e===0)return [U>0?1:0,0,0];
 const w=U>=0?1/(1+e):e/(1+e),v=e/(1+e)**2;
 return [w,v*V/L,v*((1-2*w)*V*V+Z)/(L*L)];
}
module.exports={gate};

