/* The R487 compact log-radius column, with all required time jets.
 * T is local conformal time measured from the true southern w=1 join.
 * The center below is a fixed dyadic number; its physical center differs
 * from 5.482363676240343 by less than 2e-14 using the certified join interval.
 * Its support is strictly inside [.133,1.568], and the same |h''|<43 bound
 * used by the R487 full two-control rectangle is unchanged by translation. */
export const bumpCenter=0.8505963599276036;
export const bumpRadius=.717374442700289;
export function logBumpJet(T){
 const x=(T-bumpCenter)/bumpRadius;if(Math.abs(x)>=1)return [0,0,0,0,0];
 const y=1/(1-x*x),h=Math.exp(1-y),r=bumpRadius,
  a=-2*x*y*y/r,b=-2*(1+3*x*x)*y**3/(r*r),
  c=-24*x*(1+x*x)*y**4/r**3,d=-24*(1+10*x*x+5*x**4)*y**5/r**4;
 return [h,h*a,h*(a*a+b),h*(a**3+3*a*b+c),h*(a**4+6*a*a*b+3*b*b+4*a*c+d)];
}
export const logBump=T=>logBumpJet(T).slice(0,3);
