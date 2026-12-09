# R1479. One material meridian obstruction and a physical change of its endpoint

This result concerns one identified finite position map and one explicit material path. It is an application of the elementary chord-versus-intrinsic-length obstruction, with a complete directed evaluation on the actual map. It does not exclude a different initial metric, a different final marker direction, or a different relative cap pose.

## Exact input and the metric obstruction

Use the Fourier/quintic reference word ec8ae7a309781e0736afce87a8365aac32e7d510821e7d14dd30db693e08ab30 and its540 added physical cubic coefficients. Their combined fingerprint is783020fa4ab3c462806ba5e6449edd0e84c7546d8c887c4d7aa414081060e6da: SHA256 of the11819 ASCII bytes
JSON.stringify(['exact-binary-s4-marked-meridian-v1',referenceHash,phys540]) followed by one LF. Every stored binary64 parameter and coefficient denotes its exact dyadic value. The angular functions have mathematical angle q. The analytic cap uses the exact real formula sigma=1/[2R(1-R²)], with R the fixed dyadic cut; sigma is not silently replaced by a separately rounded number. At the two endpoint times the cap parameter is exactly1/amax or amax.

Write t=s/L for the cap-to-cap material fraction, and fix p=(15/64,pi/2), b=(0,pi/2). In the initial map take the stated meridian q=pi/2,0<=t<=15/64. Its actual length U and the final Euclidean chord d between these same two points obey
\[
 U<.976844940,\qquad d>.984094453.                 \tag{1}
\]
No claim that this path is shortest is needed.

Suppose any new motion preserves the initial path metric and the two final positions up to one common Euclidean isometry. If its final metric is at most(1+epsilon)I0 on this path, then
d<=sqrt(1+epsilon)U. If both endpoint metrics instead satisfy
(1-epsilon)g<=I_i<=(1+epsilon)g for any common positive definite g, then
d<=sqrt((1+epsilon)/(1-epsilon))U. Consequently
\[
 \epsilon>.01489778\quad\hbox{for fixed }I_0,\qquad
 \epsilon>.00739381\quad\hbox{for a free common }g. \tag{2}
\]
These conclusions allow arbitrary shoulder changes and interior re-registration preserving the stated metric/endpoint premises. They are relative quadratic-form, equivalently operator, bounds. Entrywise bounds in a g-orthonormal frame imply an operator bound at most twice as large; a different three-entry normalization needs its own explicit norm conversion.

## Complete directed evaluation

The kernel has112 fractional bits. It decodes every binary64 sign, exponent and mantissa exactly, uses rational breakpoints, directed signed integer division, and integer-bracketed square roots. The partition consists of the original knots, their reflected knots L-s, the cubic knots iL/12, and the two path endpoints. It has28 pieces. On each open piece the actual meridian position is a vector polynomial of degree at most five.

At q=pi/2 and its four S4 translates, all Fourier sines/cosines are exactly0 or±1. Nonconstant Fourier coefficients have factor2 except at Nyquist. The integer node coefficients have denominator2^44. Each radial position/first/second derivative is evaluated from this table, with the true analytic cap jets at the two ends. In the parent's convention J(x,y,z)=(-x,-z,y), the average uses four maps with alternating s and L-s, angular shifts by pi/2, and the corresponding J powers. Reflection reverses the first radial derivative. The540 actual cubic additions are also included: at q=pi/2 their nonzero angular weights are1/6,4/6,1/6, their paired axial coefficient has its prescribed sign, and their two transverse directions are(0,0,1) and(0,-1,0). Thus this is the full position map, not the uncorrected reference.

For clarity, the analytic cap evaluation at y=.105 is also part of the interval kernel. Put a=1/amax or amax and, on each axial angle, e=a or1/a. With
B=(a+1/a)e, W=1-B y²>0 and H=4sigma/[3(a+1/a)], its axial coordinate is
height+h stroke+H(W^(3/2)-1). The other two coordinates are
2sigma y d[1-y²(1+2ke)/3], with(d,k)=(cos q,a) or(sin q,1/a).
Differentiate twice in y and convert with
ds/dy=2sigma(1-y²),d²s/dy²=-4sigma y.
The lower cap is the stated S4 transform. All square roots are enclosed.

Let a,b be the interval endpoints of a polynomial piece, D=b-a, and let X_a,X'_a,X''_a and X_b,X'_b,X''_b be its true endpoint jets. Its quintic Bernstein control points are
\[
\begin{split}
 B_0&=X_a,& B_1&=X_a+DX'_a/5,&
 B_2&=X_a+2DX'_a/5+D^2X''_a/20,\\
 B_3&=X_b-2DX'_b/5+D^2X''_b/20,&
 B_4&=X_b-DX'_b/5,& B_5&=X_b .
\end{split}
\]
Four midpoint de Casteljau levels produce448 leaves. On a leaf parametrized by[0,1],
X'=5 sum_{i=0}^4(B_{i+1}-B_i)B_i^4, and each quartic Bernstein basis has integral1/5. Its arc length is therefore bounded above by the five control-polygon edge lengths. Evaluate their norms outward and sum all leaves. Evaluate the final two actual positions separately and bound their chord from below.

With S=2^112, the complete return gives
\[
 U\le5072068911663247180050151657755785/S,
\]
\[
 d\in[5109710539667165239960261225496174,
       5109710539667165239960261225496249]/S .
\]
The lower numerator for(d/U)^2-1 is77353738399222838335349373846038.
The stated strict decimal bounds follow by integer cross-multiplication.
All28 pieces/448 leaves completed. The earlier numerical path search and Simpson lengths only discovered this meridian; none of their coordinates or error estimates enters this proof.

## An explicit neighboring position family

The same initial map and both true cap germs can be retained while clearing this particular obstruction. This supplies actual Cartesian positions, without claiming that the new whole family already satisfies immersion, embedding, thickness or common metric.

At the chosen point p write X_h(p)=(x,y,z). Set
\[
 d_h=h^2(3-2h)/256,\quad c_h=(1-d_h^2)/(1+d_h^2),
 \quad v_h=2d_h/(1+d_h^2),
\]
and A_h=c_h x+v_h z-x, B_h=c_h z-v_h x-z.
Put u=1-2t,w=(1-u²)^3, with u_*,w_* evaluated at t*=15/64. Define on the complete shoulder
\[
 Y_h(t,q)=X_h(t,q)
 +A_h\,{u w\over u_*w_*}(1,0,0)
 +B_h\,{w\over w_*}(0,\cos q,\sin q).             \tag{3}
\]
Both profiles and their first two radial derivatives vanish at both ends, so the same cap germs join in spatial C2. Their odd/even parity gives exactly the parent's S4 identification. The coefficients vary continuously in time, so(3) is continuous in the spatial C2 norm. At h=0 both additions vanish identically. At h=1 the chosen point undergoes the exact Cayley rotation of parameter1/256 in its x-z plane, preserving its radius; the cap boundary point is unchanged.

The28 partition breakpoints give an inscribed polygon on the unchanged initial meridian, hence a rigorous lower bound for U. The same integer kernel bounds the new final chord d_new above. It gives
\[
 U\ge5070461191154825590524228238131711/S>.97653530,
\]
\[
 d_{\rm new}\le5043773517715644223691807534698771/S<.97139545.
\]
Thus d_new<U. This removes the obstruction from this one path and these two endpoint points; it does not verify other paths or the metric equations.

For a four-point S4 material orbit, its centroid is zero. If rho_i=hypot(y_i,z_i), its cross-covariance has singular values |x0 x1|,rho0 rho1/2,rho0 rho1/2. Orthogonal Procrustes, including reflections, gives RMS lower bound
\[
 \sqrt{(|x_1|-|x_0|)^2+(\rho_1-\rho_0)^2}.
\]
An axial sign and a transverse rotation attain this same error at all four points, so it is their minimax value. For(3) the directed lower numerator is
5198912755978100030163623158738287, giving an absolute material witness>1.00127417. The original numerator was5170174054666627323473095457730484. No diameter estimate or old reach certificate is transferred to(3).

## Sources, reconstruction and limits

Complete original proof and integer kernel:e14657831db4656e78991d8169e1ef710043cd41. Complete correction formula, independent directed addition and its installation script:a619f3abb1d2ae0fa409b2f5f5831a6a42e18658. Expand the67 source modules from951f811cec6a3891abb9c72e65c55a255ccf6cc1, add the original two kernel files, and expose the already generated co table by replacing the unique return in c2_s4_frozen_time_cap_movie.js with the same return plus co. No fitting or coefficient production changes. The cold entry checks both full fingerprints; a differing runtime word must be identified and certified separately. The reference source is in7741c2b8494ced023bee9c9f1c1a7eb42598f1fa and the physical cubic basis in3e45f2a36a3d5bc83409e071ce199657defca8fb;both were independently checked against the interval evaluator.

The original complete runtime object currently remains in V8 memory:1487283 ASCII bytes,SHA2564251592a0ba4b8c3793f67d3cf5341ee48feaeb5c9ef6511c93a6bf1dcd8603b. No downloadable Actions artifact of that exact object is currently claimed. Host failure prevents its direct file transfer. Native reconstruction must retain a distinct identity if its generated dyadics differ. No runtime coefficient arrays are placed in Git. These source/availability limits do not turn either one-path result into a completed closed common-metric movie.
