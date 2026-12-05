export function shiftedCurvatureBounds(fixed,profileFour,y,s,A,halfwidth){
 const {S,interval:I,add,sub,mul,div,square,absMax}=fixed;
 const [base,j]=profileFour(y,I(0),s),step=I(".005"),sixth=div(mul(step,square(step)),6),frequency=I("5.3");
 const k3=add(mul(sixth,base[3]),mul(A[3],j[0]));
 const z=mul(y,frequency),leadCap=z[0]>I("3.193")[1]?0:z[1]<I("3.09")[0]?1:63733;
 const lead4=mul(2*leadCap,mul(frequency,square(frequency)));
 const floorInterior=y[1]>=I(".00499999999")[0]&&y[0]<=I(".40000000001")[1];
 const cut=[".005",".4"].some(a=>y[0]<=add(I(a),I(".00000000001"))[1]&&y[1]>=sub(I(a),I(".00000000001"))[0]);
 // The quintic floor is C². At a seam, Lipschitz continuity of its second derivative
 // bounds the interpolation error for K_y using the second parameter derivative.
 const floorBound=!floorInterior?I(0):cut?div(mul(75,square(step)),halfwidth):mul(372,sixth);
 const kp=add(add(mul(sixth,lead4),floorBound),[0n,absMax(mul(A[3],j[1]))]);
 if(!(kp[1]>=0n&&S>0n))throw Error("invalid shifted metric bound");
 return [absMax(k3),kp[1]];
}
