# A short exact-core lift is a continuously feasible planar backup

状态：**已证明的解析备份初值定义域；未解BVP，未用于替代当前原参考窗。**

For the R120 profile with actual baseline delta .0645, on the physical interval from 0 to .04 write the inlet material coordinate as u=ψ−.096 sin(3ψ)/3 and the actual coordinate as u+w=ψ−e(s)sin(3ψ)/3. If the lift and its represented low modes use the same continuous weight b in [0,1], their unit-scaled planar latitude is
```
P(u)+E(u) = (1−b) exp(iu)+b Gamma(u) + exp(i(u+w))−exp(iu).
```
The curvature calculation fixes s; no derivative of b occurs. Write φ for the positive outward normal azimuth of Gamma, t for the positive planar tangent, and R for the physical curvature radius, so Gamma'=i exp(iφ) and φ'=1/R. Period three and the two adjacent reflection axes imply that u and φ lie in the same interval of length π/3. Directly expanding the oriented determinant gives
```
det(P',P'') = (1−b)²+b²/R+b(1−b)(1+1/R)cos(φ−u).
```
If m=1/Rmax≤1/3, its lower bound (1−b)²+m b²+(1+m)b(1−b)/2 is decreasing on [0,1]. Indeed its derivative is affine increasing with value (3m−1)/2 at b=1. Hence det(P',P'')≥m. Also |P'|≤1 and |P''|≤max(1,1/Rmin).

Let ε bound |e−.096| and set d=1−.096 cos(3ψ)≥.904. Differentiation with respect to u gives w'=−(e−.096)cos(3ψ)/d and w''=3(e−.096)sin(3ψ)/d³. The mean-value bound on the unit complex exponential then gives
```
|E'| ≤ A=1.440 ε,
|E''| ≤ B=6.61 ε+1.225 ε².
```
The second bound uses |w|+2|w'|+|w'|²+|w''|. Thus the actual signed curvature of this unit-scaled latitude is bounded below by
```
[m−A max(1,1/Rmin)−(1+A) B]/(1+A)³ .
```
A positive determinant also proves regularity.

The native 65-node chart from workflow 46279038895/job 141396779929 is the clamped cubic S on x=s/1.5024539658400866 with h=1/64, its published endpoint slopes, and e=.096 S(x) before the cutoff. The tridiagonal matrix for the second derivatives has diagonal 2 at each end and 4 in the interior, and unit adjacent entries. The right sides are 6[(y1−y0)/h²−slope0/h], 6[y(i−1)−2y(i)+y(i+1)]/h² and 6[slope64/h−(y64−y63)/h²]. At an index of maximal absolute second derivative, diagonal dominance bounds all second derivatives by max_i |rhs_i|/(diagonal_i−offsum_i). Direct substitution from the complete recorded binary chart gives 255.6834001852 as an upper bound, below 256. The first three ordinates are 1.0000000000000002, .9914931219075893 and .9621786754407384. Since .04/end<2/64, the scalar linear-interpolation remainder is ≤256 h²/8=.0078125. Thus ε<.096(.038+.0078125)<.0044<.005. The true pre-.04 first-ramp speed obeys |a'|<.06 directly from R120's explicit monotone formula.

Use ε=.005. R119 B has Rmin>.1047 and Rmax<4.882, which supplies a unit curvature lower bound above .100. R116 has Rmin>.1505 and Rmax<5.939, yielding a lower bound above .085. The physical latitude is scaled by a; in the original Frenet condition a*kappa is exactly this unit curvature. Both therefore have a strictly positive physical margin through .04. If b falls smoothly to zero by .04, every remaining latitude is the round revolution background whose margin is 1−a'² wherever |a'|<1. No join derivative enters this planar curvature assertion. Changing the original lift window changes the finite Galerkin reference. This argument concerns the backup short lift, reconstructs its material chart and proves its planar initial domain; it does not establish a BVP solution or a closed flex.
