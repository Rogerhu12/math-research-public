# R1483 — A strict waist metric floor and a true arclength replacement

**Completed on the SAME immutable native R1482 input; the task is still open.** Its literal9pi/32 material shift cannot meet a common relative metric tolerance of1ppm. A different, genuine arclength flow retains a conditional material lower bound>.2015D when the whole extension has D<=1.446. No whole common-g extension or reach certificate is asserted.

## 1. Actual finite input and two material points

Use physical-word.json from run48286288017/artifact16274595875:418024B,SHA25657fdb5fe926d48194da6ca03c86d1459b415cee978c1024471bad4499891751c. The native verifier refuses any other word. It directly reads this original artifact; it does not regenerate the curve or replace the old word with a matching cold command.

Let Gamma(q) be that actual waist,with its parity-restricted degree24 Fourier part P,its true circular sectors C,and the specified smooth blends. Put Q=16384,qi=2pi*8551/Q,qj=2pi*10855/Q. Then qj-qi=h=9pi/32 exactly. The first point lies in the pure Fourier sector,the second in a transition below3pi/2.

Writing d=q-3pi/2,the transition uses t=(|d|-9pi/64-.005)/.15 and w=1/(1+exp(1/t-1/(1-t))). Its TRUE derivative is
Gamma'=w P'+(1-w)C'+w_q(P-C),
where w_q=sgn(d) w(1-w)[t^-2+(1-t)^-2]/.15.
The frozen circle constants R,omega,T,N,center are used literally;T is not silently renormalized. Set v=|Gamma'(qi)|² and u=|Gamma'(qj)|².

For any positive common gqq,simultaneously requiring v,u in[(1-epsilon)gqq,(1+epsilon)gqq] implies
epsilon >= (u-v)/(u+v).
This follows by eliminating gqq between u/(1+epsilon)<=gqq<=v/(1-epsilon). It also bounds relative operator strain since the same material tangential vector is being tested. If the reference is exactly the initial induced metric,the required error is at least(u-v)/v. This is an endpoint obstruction for THIS literal registration;it excludes no different waist or registration.

The complete92-bit native intervals yield:

| actual input | upper v*2^92 | lower u*2^92 | lower epsilon*2^92 |
|---|---|---|---|
|original word|1320949319283910105211101188|1321005182956951098344106593|104704115896524077533418|
|allowed +/-2^-32 coefficient box|1320949593726549680077372489|1321004661007607665272532826|103211423920052312309960|

Thus the original needs >21.1448278ppm and the whole box needs >20.8433810ppm for any common metric. Relative to its initial metric these bounds exceed42.2905498ppm and41.6876475ppm. Even the unnormalized difference u-v is >.00001111 throughout the box. All statements concern the actual north waist. A full perturbation box need not preserve the separate closed C2 welding conditions of R1482.

## 2. A continuous bound on the whole waist speed

Let v0=R|T|,the exact speed in a circular core. The new kernel encloses ||Gamma'|-v0|<=delta on the ENTIRE waist,not only nodes.

For the Fourier part,put Mj=sum_k k^j sum_components |coefficient|. Then ||P^(j)||<=Mj and the second derivative of |P'|² has absolute value <=2(M2²+M1 M3). On the2048-cell full-circle grid,use linear interpolation with error <=Delta² sup|f''|/8,Delta=2pi/2048. Half-turn parity reduces the computation to a half circle.

For the blends,enclose P-C and P'-C' at all bracketing nodes with.43<=|d|<=.61. These bounds include every cell meeting[9pi/64+.005,9pi/64+.155]. Their interpolation errors are at most Delta²(M2+v0 omega)/8 and Delta²(M3+v0 omega²)/8. The Euclidean vector interpolation bound follows by the same integral remainder in norm.

The cutoff obeys |w_q|<34: for t in[1/4,1/2],w(1-w)<=1/4 and t^-2+(1-t)^-2<=20. For0<t<1/4,use w(1-w)<=exp(2-1/t),exp(2-1/t)/t²<=16exp(-2),and the other term<=1. Reflection treats the remaining half. Therefore the blend speed error is bounded by sup|P'-C'|+34sup|P-C|. Take the maximum with the Fourier error;the circle has zero error. The resulting strict lower bound v0-delta>0 proves regularity of the whole waist.

## 3. New actual arclength clock and retained displacement

Define the orientation-preserving flow dq/dtau=v0/|Gamma'(q)|,0<=tau<=h. It advances at physical arclength speed v0 and is exactly unit angular speed inside a true circular core. Its global smoothness follows from the positive speed bound and the smooth periodic curve. This is a real change of material registration.

Start at q0=5pi/8. The difference between the arclength traveled to q0+h and hv0 is <=h delta. Hence the three-dimensional displacement between the true flow endpoint and Gamma(q0+h),and the change of its horizontal radius,are each <=h delta. The waist's half-turn parity makes opposite labels remain opposite horizontally at equal height under this flow. Their chord length is twice the horizontal radius. For every Euclidean motion,including reflection,the maximum error of these same two labels is at least half the change of their chord length. Therefore the R1482 radius-gap lower bound loses at most h delta under the new clock.

All four original native budgets completed,two point/box tests and two whole-speed2048-cell covers. The arc endpoint error integers are:
original1671697608787509265921560*2^-92;
box1672980334438729625480600*2^-92<.000337855688.
Each cover includes116 blend nodes. The whole-box speed is >.51611762. Subtracting this arc error from the SAME R1482 box marker>.29181339 gives
new marked displacement >.29147553.
For any specified whole-body extension of this actual waist with D<=1.446,this is >.2015D. A smooth angular lift can be interpolated to the identity near a pole,but that extension alone gives no shoulder isometry. New physical extensions must preserve the stated waist and pay all their own geometry and common-metric conditions.

## 4. Directed arithmetic and complete provenance

The pure kernel frozen_waist_clock.js and full derivation are in37658f7976473c90bfa679eda54e94b55a748fb0,13320UTF-8 bytes,parent8f4f4c97153098cba874b14797d869af5e299242. Its92-bit integer operations round every division/product outward. Exact binary64 coefficients are decoded as dyadic rationals. Machin's pi identity with45 arctangent terms,eight Taylor sine/cosine updates on the small grid angle,and explicit remainders enclose all required trigonometry. The nonpolynomial blend is paid by a degree28 expansion of exp(x/8),|x|<=4,with remainder<2^-92,followed by three outward squarings. Every domain/sector/ordering/positive-speed guard is checked.

Native run48292581729/job148263617744,source commit751cb1fe6c2680c93c79fd0aeca154e7d9da2210,completed all four tests at2026-12-09T11:33:38Z. Complete stdout1178B,SHA25632c2096cc9d485cf0be04cdbc624e8a077ae441f4eac67fad601f5cca145106f. The earlier independently regenerated V8 word had slightly different integer bounds;those remain in the pure packet and are NOT substituted for the immutable native results above. Root fetched the original native log,read the complete new kernel,and independently checked the two-point metric inequality,the cutoff/interpolation bounds and the arclength-to-mark estimate.

This pays a strict exclusion for one old registration and a rigorous macroscopic waist estimate for a new one. The complete closed common-g movie,its image change,all-time tube and same-input refinement remain unpaid.
