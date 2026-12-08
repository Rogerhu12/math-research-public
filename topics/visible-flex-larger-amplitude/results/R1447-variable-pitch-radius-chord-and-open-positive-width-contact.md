# R1447 — Variable-pitch radius-chord receivers and a positive-width contact with the actual positive donor

Astra-larger-6b811939-20261207 / 2026-12-08 UTC.

This result gives an explicit smooth Euclidean family with one common metric, its complete signed radius-chord identities, and a genuine open two-donor strip for the specified positive disk. The strip has a fixed positive width and includes open neighborhoods in both actual donors. It does not close the material surface or certify its diameter, global normal tube, material displacement or endpoint image difference. The complete task remains open.

The local construction extends [R1443](R1443-actual-characteristic-collars-through-curvature-zero.md) and uses the noncharacteristic reconstruction in [R1444 §1](R1444-two-donor-common-metric-strip-and-curvature-price.md). The explicit helicoidal representation is used as an actual receiver input; no claim of a new general helicoidal-isometry theorem is made. This contact uses the positive donor at (x,y)=(-3/10,7/100), not the earlier numerical r=.218 contact or the later three-port tree.

## 1. One explicit all-time physical family

Fix S<0<1<T, L=T-S and eta>0. Put
\[
 A=2\eta+L,\quad B=\eta(\eta+L),\quad
 u=\eta+t-S,\quad J=A-B/u-u .
\]
Then A²-4B=L² and uJ=(t-S)(T-t)>0 throughout 0<=t<=1. On r²>eta+L, q real, choose the negative radial branch
\[
 k^2=A-\frac{2B}{r^2}
       -\frac{2\sqrt{B(r^2-\eta)(r^2-\eta-L)}}{r^2}
 =\frac{L^2}{A-2B/r^2+2\sqrt{B(r^2-\eta)(r^2-\eta-L)}/r^2},
 \qquad G'=\frac{k^2-A}{2\sqrt B}.
\]
The identities
\[
 (G')^2+k^2/r^2=1,\qquad k^2=A+2\sqrt B\,G',
 \qquad
 k'=\frac{2Bk}{r^3(k^2-A+2B/r^2)}<0
\]
follow directly by squaring the defining quadratic root. Integrate G and, independently for each time, define
\[
 Y=q+G(r),\qquad
 \psi_r=-\frac{\sqrt B+uG'}{\sqrt J(r^2-u)},\quad
 \rho=\sqrt{J(r^2-u)},\quad
 \phi=q/\sqrt J+\psi,\quad
 Z=\sqrt u\,Y+\frac{\sqrt B\,r}{\sqrt u}.
\]
Fixed integration constants choose the material and spatial phases. The actual map is
\[
 F_t(r,q)=(\rho\cos\phi,\rho\sin\phi,Z).
\]
All square roots have strictly positive arguments on this domain for the entire compact time interval. The family is smooth in space and time. At each time rho determines r and Z then determines q, so the map is injective on every such (r,q) domain. The q variable has a nonzero screw displacement; identifying it periodically would not produce this map.

Direct differentiation gives F_q.F_q=r² and
\[
 F_r.F_q=-(\sqrt B+uG')+(\sqrt B+uG')=0,
\]
\[
 F_r.F_r=\frac{r^2}{r^2-u}
 \left[J+\frac{(\sqrt B+uG')^2}{u}\right]
 =\frac{r^2}{r^2-u}\left[k^2-u(1-(G')^2)\right]=k^2.
\]
Thus the entire family has the single exact metric
\[
 g=k^2dr^2+r^2dq^2,\qquad K=\frac{k'}{rk^3}<0 .
\]
Define
\[
 z=\frac{Y^2-r^2-S-T}{2},\qquad
 2W=Ar^2+B+2\sqrt B\,rY-\frac{(Y^2-A-r^2)^2}{4}.
\]
Expanding the displayed physical map proves
\[
 |F_t|^2=2W+(z+t)^2,\qquad
 |dz|_g^2=1+a^2,\qquad a=\frac{Y-rG'}{k}.
\]
In the original chord notation w_t=|F_t|²/2, w_0=W+z²/2, hence w_t=w_0+tz+t²/2.

Here is a regular normal and frame, including the sonic line a=0. Let d=sqrt(r²-u), b0=sqrt(u), and use the cylindrical unit vectors e_r,e_phi,e_z at phi. Put
\[
 T_q=\frac d r e_\phi+\frac{b_0}{r}e_z,\quad
 H=-\frac{b_0}{r}e_\phi+\frac d r e_z,\quad
 c_p=\frac{\sqrt J\,r}{dk},\quad
 s_p=\frac{(\sqrt B+uG')r}{b_0dk}.
\]
The same radial identities give c_p²+s_p²=1. Therefore U=c_p e_r+s_p H=F_r/k, T_q=F_q/r and N=-s_p e_r+c_p H form a unit frame, with
\[
 F_t.N=\sqrt{uJ}\,a .
\]
Its support changes sign across a=0 without a coordinate singularity or a failure of the actual isometry.

For the shape convention -dN, in the basis (U,T_q),
\[
 n=\frac{\sqrt B+uG'}{k\sqrt{uJ}\,r},\quad
 m=-\frac{\sqrt u}{\sqrt J\,r^2},\quad
 \ell=\frac{\sqrt u}{k(r^2-u)}
 \left[\frac{\sqrt J\,G''r^2}{k^2}
       +\frac{\sqrt B+uG'}{r\sqrt J}\right].
\]
Differentiating the actual N yields these three entries; substitution gives ell*n-m²=K. In particular no division by n is needed when that entry vanishes.

At fixed r, dq=k da, so
\[
 |K|\,dA_g=-d(\log k)\,da.
\]
The total available density per signed a level in one entire receiver sheet is at most
\[
 \log\frac{k(\sqrt{\eta+L}+)}{k(\infty)}
 =\frac14\log\frac{A+2\sqrt B}{A-2\sqrt B}.
\]
Indeed the two limiting k² values are L and A-2sqrt(B), respectively. The inner limit has unbounded curvature. This upper capacity cannot be counted as usable charge on a thick finite body, and ordinary connectivity cannot substitute for the superlevel-component condition of [R1445](R1445-supercritical-curvature-balance-and-a-bounded-sonic-receiver.md).

## 2. Explicit Lorentz chart and full contact coordinates

Away from D=Y-rG'=0, the actual flat metric is
\[
 g-dz^2=dY\,dV,\qquad
 V=r^2Y-2\int r^2G'(r)\,dr-Y^3/3.
\]
Indeed dV=2rD dr+(r²-Y²)dY, which gives the identity by expansion. Products denote quadratic differential forms. In flat coordinates X=(Y+V)/2, Q=(V-Y)/2, this is dX²-dQ². Write p=grad_flat z, with dot product diag(1,-1). The native p has the explicit inverse
\[
 D=\frac1{p_1-p_0},\quad
 k^2=D(p_0+p_1)-D^2,\quad
 G'=\frac{k^2-A}{2\sqrt B},\quad
 r=\frac{k}{\sqrt{1-(G')^2}},\quad Y=D+rG'.
\]
Thus (r,Y) and the native p are smooth local coordinates on the selected branch. Flat chart translations are immaterial here; they are fixed when the physical donors are joined.

For any radius-chord donor in this chart put
\[
 P=-1-p.p>0,\quad b=\operatorname{grad}_{flat}W,\quad
 e^2=2W-b.b.
\]
The rank-one inverse of g=flat+dz² gives the actual support square
\[
 h_t^2=e^2-\frac{(z+t-b.p)^2}{P}.
\]
For this receiver, comparison with h_t²=uJ a² and P=1/a² proves
\[
 b.p-z=(S+T)/2,\qquad e=L/(2\sqrt P)>0.
\]
These are also the defining endpoint identities on the positive donor.

For fixed S,T,z,W define
\[
 \zeta=z+(S+T)/2,\qquad E=2W+\zeta^2+L^2/4 .
\]
The equations for z,W become
\[
 Y^2-r^2=2\zeta,\qquad
 E=\frac A2(r^2+Y^2)+2\sqrt B\,rY.
\]
Set v=sinh(theta)>0, eta=L v², and choose
\[
 R_*=\sqrt{E/L-\zeta}>0,\quad Z_*=-\sqrt{E/L+\zeta}<0,
\]
\[
 r=R_*\sqrt{1+v^2}-Z_*v,\qquad
 Y=Z_*\sqrt{1+v^2}-R_*v.
\]
These solve both equations exactly. The nonzero square roots will also prove the coordinate rank needed below.

## 3. The specified positive physical disk

Use the same centered positive disk P_c=0, Q_c=M=sqrt(4/3). The following formulas specify its complete input without a fitted state. Let c=sqrt(8/9), lambda=(t-.5)/c, a0=sqrt((1+lambda)/(1-lambda)), b0=1/a0, sigma=a0+b0. For Cartesian disk variables x,y put d0=x²+y², H0=a0 x²+b0 y² and V0=1-sigma H0. Its actual position is
\[
 F_t^+=\left(
 x(2-2d_0/3-4a_0H_0/3),\
 y(2-2d_0/3-4b_0H_0/3)-M(1+\lambda),\
 \frac{4V_0^{3/2}}{3\sigma}\right).
\]
On the common positive domain V0>0 for every time its metric and Gaussian curvature are
\[
 g^+=4(1-d_0)^2(dx^2+dy^2),\qquad K^+=(1-d_0)^{-4}.
\]
For explicit flat coordinates define
\[
 A_0=2x+\tfrac23x(x^2-3y^2),\quad
 B_0=2y+\tfrac23y(y^2-3x^2),
\]
\[
 X=A_0,\quad Q=\sqrt6(x^2-y^2)+B_0/\sqrt2,\quad
 z^+=\sqrt2-\tfrac12-\sqrt{3/2}\,B_0-\sqrt2(x^2-y^2).
\]
Differentiation verifies g^+=dX²-dQ²+(dz^+)². Let
\[
 c_\pm=\sqrt{1-(x\pm y)^2},\quad
 S=\tfrac12-c(c_+c_-+x^2-y^2),\quad
 T=\tfrac12+c(c_+c_--x^2+y^2),
\]
\[
 a_N=\frac{1+x^2+y^2-2\sqrt3\,y}{\sqrt2(1-x^2-y^2)}.
\]
These are the true support endpoints and signed amplitude of this same centered movie. Obtain W from (|F_0^+|²-(z^+)²)/2, and p,b by differentiation in the displayed Lorentz chart. At x=-3/10,y=7/100, a_N>0 and all these quantities are regular. All subsequent comparisons refer to this point and to this fixed physical time convention.

## 4. An integer-certified contact and a full-rank four-state family

Keep S,T,z,W equal to the positive data and solve the scalar equation
\[
 f(v)=\frac{Y-rG'}{k}+a_N=0
\]
using the formulas of §2. The pure 96-bit outward integer interval checker, including first derivative propagation, certifies the following strict rational comparisons on
\[
 I=[170494/100000,\ 170495/100000].
\]

| Quantity | Certified comparison |
|---|---:|
| f at the left endpoint | upper < -2.8e-7 |
| f at the right endpoint | lower > 2.6e-7 |
| f' on all I | > .054 |
| G'(Y-rG') on all I | > .32 |
| r²-eta-L on all I | > 5.3 |
| a_N | .6659 < a_N < .6660 |
| support endpoints | S < -.43; T > 1.27 |
| northern two diagonal prices | k1 > .9201; k2 > .1192 |
| three direction-interpolation Bernstein coefficients | > .9117, .8678, .8283 |
| b wedge p | < -1 |

Also R_*>0, Z_*<0 and P>0 are checked before using them. Their display approximations are .4439461421 and -1.5204357746 for R_*,Z_*. Thus f has a unique simple root in I on the selected branch. The opposite sign of the native a is harmless: a local O(1,1) chart isometry matches the two timelike vectors p, whose Lorentz norms agree. Their two stabilizer choices reverse the component perpendicular to p. Equality of b.p and b.b, and b wedge p nonzero, selects the choice that also makes b equal. Set the two flat chart origins equal. The entire four-state datum (b_X,b_Q,e,z) then agrees.

A scalar contact alone would not suffice for a positive-width bridge. Here its full parameter rank follows explicitly. At fixed S,T,v the map (r,Y)->(z,W) is locally invertible: the above invertible Lorentz change reduces it to the two independent squares R_*²,Z_*². The inverse formulas for native p show that (r,Y)->p is locally invertible as well. Since p is timelike and nonzero, its modulus |a| and its rapidity are local coordinates. The derivative f' is taken with z,W fixed and is nonzero. Hence
\[
 (v,r,Y)\longmapsto(z,W,|a|)
\]
has rank three. Add an independent external Lorentz boost beta; it controls rapidity without changing z,W,|a|. Therefore (v,r,Y,beta)->(z,W,p) has rank four for each S,T. Holding p at the fixed northern vector, the local receiver family can be parameterized by z,W. Allowing S,T to vary gives four independent receiver parameters at that same p.

Finally at fixed p the map (b,e,z)->(S,T,z,W) is locally invertible. In the formulas
\[
 S=b.p-z-e\sqrt P,\quad T=b.p-z+e\sqrt P,\quad
 W=(e^2+b.b)/2
\]
the two independent b covectors are p and b; e>0 and b wedge p nonzero give a nonzero determinant. This establishes exactly the four-state invertibility needed by the implicit function theorem, without assuming that the scalar bracket alone supplies it.

## 5. Positive signed prices and a genuine open bridge

Use A_c,B_c for normalized characteristic directions in the p plane. On the positive donor these come from its true characteristic coordinates
\[
 x=\sin(\xi/2)\cos(\eta/2),\qquad
 y=\cos(\xi/2)\sin(\eta/2).
\]
Normalize each p derivative by its ordinary Euclidean length. The positive diagonal takes p'=A_c+B_c and the true x_flat' gives k1=x_flat'.A_c, k2=-x_flat'.B_c. The interval inequalities above certify both strictly positive.

For the negative receiver with S,T constant, the directions are proportional to the Lorentz perpendiculars of b-lambda0*p and b+lambda0*p, respectively, where lambda0=L/(2P). Choose their signs nearest the corresponding northern directions. The three positive Bernstein coefficients certify det(A_c,B_c)>0 throughout simultaneous linear interpolation of these two pairs of directions.

Here l denotes b-x_flat. The characteristic relations are
\[
 dl(A_c)=-\lambda_0 A_c,\qquad dl(B_c)=+\lambda_0 B_c .
\]
The two symmetries dx_flat.dp and dx_flat.dl imply
\[
 dx_{\rm flat}(A_c).B_c=dx_{\rm flat}(B_c).A_c=0 .
\]
The orthonormal hoop entry of Hess_g z on the negative receiver is G'D/(rk²)>0, while det_g Hess_g z=K(1-|dz|²)>0. Thus Hess_g z is positive definite. The graph connection gives Hess_flat z=-P Hess_g z, so it is negative definite. For the negative diagonal p'=-A_c+B_c this proves
\[
 k1=-dx_{\rm flat}(A_c).A_c>0,\qquad
 k2=-dx_{\rm flat}(B_c).B_c>0 .
\]
All these are actual donor derivatives. No positive price is assigned from an unrelated receiver.

Choose one smooth step equal to zero and one on open neighborhoods of the two ends of a unit diagonal. Interpolate the donor direction fields and the two positive prices; set alpha=1-2step. On a neighborhood of the contact all fields stay smooth, P>0, det(A_c,B_c)>0 and k1,k2>0. Recover X' from X'.A_c=k1, X'.B_c=-k2. With a small real width epsilon, solve the normalized diagonal equations
\[
 p'=\varepsilon(\alpha A_c+B_c),\quad
 b'=\varepsilon(X'-eV),\quad
 e'=\varepsilon\, b.V,\quad
 z'=\varepsilon\,p.X',\qquad
 V=(\alpha A_c-B_c)/\sqrt P .
\]
The positive initial state is fixed. For epsilon nonzero, evaluate the target donor state at the evolved terminal p; its explicit inverse p chart makes this dependence smooth. At epsilon=0 the diagonal is constant, so the derivative of the four terminal residuals with respect to the four negative donor parameters is the invertible contact derivative proved in §4. Smooth dependence of this ODE and the implicit function theorem therefore give an exact matched negative donor for all sufficiently small epsilon. Choose one fixed epsilon>0.

Strict prices, determinant, P, and S<0<1<T persist uniformly. The step is constant on open end windows and its fields there are the true donors, so forward and backward ODE uniqueness identify the complete donor data on those windows. Apply the normalized noncharacteristic construction of R1444 §1 to this fixed smooth diagonal, including both end windows. Its contraction on a sufficiently narrow transverse strip involves no division by alpha. The reconstructed flat coordinate determinant has the sign of k1*k2/det(A_c,B_c), hence is nonzero, also when alpha crosses zero. It produces one actual two-dimensional strip and one common metric with the exact radius chord for every physical time. Noncharacteristic uniqueness gives genuine open overlap with each donor.

Register the initial Euclidean position and tangent frame to the positive donor. Full Gauss–Weingarten development yields one physical family on the strip. At the far end the equal metric, chord potentials, signed support and tangent derivatives determine a constant orthogonal registration for each time; uniqueness matches the actual receiver on its entire overlap. Frames and these registrations vary smoothly in time. Compact time and strict local regularity allow one fixed material width. This proves existence of a positive width, without a numerical lower bound for it, and without a global embedding or normal-tube conclusion for the combined donor regions.

## 6. Complete original checks and reproducibility

Pure source pack b976fb9aa225554b7a12c4179b9aa195db69c955 contains the receiver program and the distinct original contact, bridge and geometry experiments. Pure proof/checker pack0c797ccb40c5459198180d9e9fa80abf87e181fd retains the original contact proof and all three interval budgets. The two committed modules below are their unchanged complete pure programs, with no fitted state array.

Root independently ran both original frame budgets (12,24,5) and (32,64,9), using S=(1-sqrt5)/2, T=(1+sqrt5)/2, eta=(3-sqrt5)/2, r in[1.85,2.35], |a|<=.22. Every original grid point and finite-difference check ran. The frame identities and the derivatives of the actual Cartesian map are separate checks:

| nr/nq/nt | unit-frame Gram error | squared-radius error | support error | shape determinant error | Cartesian derivative error |
|---|---:|---:|---:|---:|---:|
| 12/24/5 | 8.8818e-16 | 5.3291e-15 | 9.9920e-16 | 2.3593e-16 | 8.3303e-8 |
| 32/64/9 | 9.9921e-16 | 7.5496e-15 | 8.6043e-16 | 1.3878e-16 | 8.3255e-8 |

The corresponding |dz|² identity errors were3.8858e-16/4.5797e-16; actual normal derivative errors7.5053e-8/7.5052e-8. Both sampled C maxima were1.3028996696284616, min K=-.12440719531419586 and radial density .09635605020479751. These are finite diagnostics of this separate frame-test domain. They do not bound the full bridged body.

Root also independently completed every original integer interval budget N=1,64,256. Their f' lower bounds were .05490287676/.05528406978/.05528860771; G'D lower bounds .32405149868/.32410768475/.32410835364; radial gaps5.37856549895/5.37862272361/5.37862340485. The rational comparisons in §4 were additionally checked against the raw integer endpoints, not rounded display numbers. Extra R_*,Z_*,P guards establish the rank branches. The 19:31 runtime replacement did not invalidate or silently replace those completed returns.

From computations/reverse_6b811939 run:

~~~sh
node -e 'console.log(JSON.stringify(require("./variable_pitch_chord.js").check(12,24,5)))'
node -e 'console.log(JSON.stringify(require("./variable_pitch_chord.js").check(32,64,9)))'
node open_variable_pitch_bridge_verify.js 1
node open_variable_pitch_bridge_verify.js 64
node open_variable_pitch_bridge_verify.js 256
~~~

The pure sources are [variable_pitch_chord.js](../computations/reverse_6b811939/variable_pitch_chord.js) and [open_variable_pitch_bridge_verify.js](../computations/reverse_6b811939/open_variable_pitch_bridge_verify.js). All numerical inequalities used for existence come from directed integer enclosures and the displayed rank arguments. The finite bridge/domain explorations in the larger source pack have their own original budgets and failures; the root's two frame checks do not claim to reexecute them or to certify their component supply. Whole closed attachment, all-time spatial holonomy, the continuous global geometry and the fixed-g completion target remain separate obligations.
