# R917. A quantitative two-tangent length obstruction on the R914 first connector

## 1. The original phase family and the two prescribed tangents

The R914 first connector has marked material length \(L=43/40\). The two adjoining open pieces in the fully inserted world are genuine Enneper surfaces in their specified placements. The original hard disk extends by arclength \(a=1/200\) past parameter radius \(3/4\). Its endpoint parameter \(r_0\) solves \(r_0+r_0^3/3=3/4+(3/4)^3/3+a\), and \( .753<r_0<.754\) by substitution. At the far boundary the tilted Enneper annulus starts at \(r_-=63/2048\). It has width \(>.03749\), scale \(\lambda=(6/5)/(R+R^3)\), \(R=1/32\), height \(H=4/25\) and rotation about \(e_y\) with \(c=(1-R^2)/(1+R^2)\), \(d=2R/(1+R^2)\). At the marked angle \(\pi/2\) the \(y,z\) coordinates of the two actual endpoints are
\[
 (A_y,A_z)=(r_0-r_0^3/3,-r_0^2),\qquad
 (B_y,B_z)=(\lambda(r_--r_-^3/3),H-c\lambda r_-^2).
\]
The unit tangents \(T_0,T_1\) corresponding to increasing material arclength have respective \(y,z\) components
\[
 \left(\frac{1-r_0^2}{1+r_0^2},\frac{-2r_0}{1+r_0^2}\right),\qquad
 \left(\frac{1-r_-^2}{1+r_-^2},\frac{-2cr_-}{1+r_-^2}\right).
\]
The tilt also has a true \(x\) component. Take the unit test vector \(e=(0,5,12)/13\). Substitution of the rational endpoint bounds gives
\[
 .565<B_y-A_y<.572,\quad .689<B_z-A_z<.695,\quad
 -.79<e\cdot T_0<-.77,\quad .32<e\cdot T_1<.34,\quad e\cdot(B-A)>.85.
\]
The last inequality also follows directly from the two lower component bounds. The result applies after the simultaneous axial rotation and material relabeling at every phase by rotating \(e\) and selecting the same physical meridian in the rotated frame. Its proof is independent of the two positive cone amplitudes.

If a unit-speed curve of length \(l\) has spatial curvature bounded by \(1/\tau\), its tangent moves on the unit sphere by at most \(v/\tau\) during any subarc of length \(v\). With end angles \(\theta_i=\arccos(e\cdot T_i)\), the integral of \(1-e\cdot T\) over the first \(\tau\theta_0\) is at least \(\tau(\theta_0-\sin\theta_0)\). The same statement holds at the last \(\tau\theta_1\). When those subarcs are disjoint,
\[
 l\ \ge\ e\cdot(B-A)+\tau\sum_{i=0}^1(\theta_i-\sin\theta_i).
\]
For \(\tau=.12\) any arc of length \(>.76\) has room for both, since \(2\pi\tau<.755\). Here \(\theta_0>2.44,\ \sin\theta_0<.64,\ \theta_1>1.20,\ \sin\theta_1\le1\); the cosine comparisons follow for example by the alternating cosine series to degree 12 with the next-term error. Thus the right-hand side is \(>.85+.12(1.80+.20)=1.09\).

In the exact rotational metric \(ds^2+D(s)^2d\phi^2\), a fixed-\(\phi\) meridian is a unit-speed geodesic. A \(C^2\) embedded shell of reach at least \(\tau\) has \(\max_i|\kappa_i|\le1/\tau\), also obtained by expanding the two ordered tangent-ball inequalities. A unit-speed surface geodesic has only its normal curvature in space. The required length \(L=1.075\) violates this bound at the full R914 insertion.

## 2. A numerical Gram threshold with genuinely retained open end pieces

The following argument keeps the two open pieces as the actual specified spatial surfaces, with their exact marked metrics. Assume every other part of a complete closed \(C^2\) embedded candidate has pointwise relative Gram error at most \(\eta=10^{-6}\) or less, measured by the spectral norm with respect to the single registered metric. Assume its reach is at least \(.12\). These are continuous hypotheses. Finite grid values or two pointwise endpoint jets alone do not supply them.

Set the first connector coordinates to \(0\le s\le L\), and continue the same true meridional arclength in each fixed piece. Extend the scalar \(s_c=\max(-h,\min(s,L+h))\), \(h=1/50\), by its two constant values on the complementary pieces past these circles. This is globally Lipschitz in the material metric, with metric gradient of norm at most one almost everywhere. Its induced spatial-surface Lipschitz bound is \(k=(1-\eta)^{-1/2}\). Let \(\widehat A,\widehat B\) be the true material points \((-h,\pi/2),(L+h,\pi/2)\). The second lies strictly inside the tilted ring. There is a shortest path on the compact smooth surface between them, parameterized by actual arclength. Existence and the local Euler–Lagrange equation for the positive \(C^1\) metric give a \(C^2\) geodesic, regardless of uniqueness. Writing \(l\) for its length and using the marked meridian as a competing path gives
\[
 Q=\int_0^l(k-s_c')\,dv=kl-(L+2h)
 \le (L+2h)\left(\sqrt{(1+\eta)/(1-\eta)}-1\right)<1.2\,10^{-6}.
\]
The integrand is nonnegative. Split the path at its first crossing of \(s=0\) and last crossing of \(s=L\). Its first and last pieces each have length at most \((h+Q)/k<.020002\). They stay in the respective known Enneper patches: the inward hard piece contains a much greater depth, while exiting the tilted ring past its outer edge would require reaching \(s=L+.03749\) from \(s=L\) before returning to \(\widehat B\). Their radius functions satisfy \(1.1<D<1.25\), directly from \(D=r+r^3\) or \(D=\lambda(r+r^3)\) and the radial arclength just bounded. Each of these pieces has at least \(h\) arclength where the radial function is not clamped, by its net increase \(h\). The total clamped arclength on each piece is at most \(Q/k\).

On either known patch Clairaut's integral \(p=D^2\phi'\) is constant along the spatial geodesic. On the unclamped subset the exact arclength identity gives \((p/D)^2=1-(s')^2\le2(1-s')\). In particular \(|p|\le 1.25\sqrt{2Q/h}\). The tangent's angular component at the connector is at most \((1.25/1.1)\sqrt{2Q/h}<.0125\). Its radial component has the positive sign because the net change is positive and a zero radial velocity anywhere on these pieces would require \(|p|/D=1\). The integral of \(|\phi'|\) on each piece is bounded by
\[
 \big(\sqrt{2Q(.020002)}+Q\big)/1.1<.0003.
\]
Here Cauchy–Schwarz applies on the unclamped portion and \(|\phi'|\le1/D\) on the rest. Thus the two actual crossing positions are each within \(.000375\) of their specified endpoint. In both prescribed worlds \(|\partial_\phi T_i|<4\); differentiating the Enneper radial unit vector bounds this derivative by \((1+3r^2+4r)/(1+r^2)<4\) on these collars. At each crossing the actual unit tangent therefore makes angle less than \(\arcsin(.0125)+4(.0003)<.015\) with the corresponding \(T_i\).

The intervening geodesic has length at most \(\sqrt{1+\eta}(L+2h)-2h<1.075001\) and at least \(L/k>1.074\). The two tangent-angle subarcs used in §1 are disjoint. The function \(\theta-\sin\theta\) is 2-Lipschitz. Using the two genuine crossing positions and tangents in §1 forces intervening length
\[
 >1.09-2(.000375)-.12(2)(2)(.015)>1.082 .
\]
This excludes the fully inserted, actually retained open R914 end pieces even at the specified continuous numerical Gram tolerance, for the fixed reach test \(.12\). The proof uses preservation of both open Enneper end pieces. In the particular ideal R914 blending formulas the transported retained field and the inserted field both equal the same hard disk below its cut and the same tilted annulus throughout its prescribed open band. Their convex blend therefore also has this obstruction at every blend value for which the two actual physical open patches are retained. A partial insertion that actually changes either end patch, a readout with uncontrolled representation errors there, and the smaller required radius \(.03D_{\rm ref}\) are outside this deduction.

## 3. A distinct longer material and its remaining physical checks

A replacement registered input uses \(L_1'=47/40\) with the same two complete Enneper fields, their actual boundary positions and all six arclength jets. Use the two original endpoint triples in the R914 §2 quintic Bernstein rule with the new length throughout. At the first connector's right side its third-to-last control exceeds \(1.18-2(47/40)(1.003)/5>.708\); the \(L^2A/20\) term there is positive. At the hard end \(D_l>1.17\) and \(U_l,A_l>0\); the remaining endpoint controls also exceed .708. The second connector and the short cone, outgoing turn, exterior and all held material remain as prescribed. The positive five-cell clock uses the new total mass, larger by \(1/10\), and the original positive common-coefficient mass weight, adjusting that coefficient accordingly. Its fixed end controls and hard jets are preserved. This is a different metric and registration. At the same marked endpoint angle the tested necessary right-hand side is less than \(1.15<47/40\): use \(e\cdot(B-A)<.87\), \(\theta_0<2.50,\sin\theta_0>.60,\theta_1<1.26,\sin\theta_1>.93\) in the displayed formula. This removes that particular obstruction and leaves the full spatial boundary-value problem.

Under the same complete Gram premise let \(c_0=1.000001\). The two-rim triangle inequality bounds every first-connector point's distance from a stationary point by \((3.376+3.425+c_0(47/40))/2<3.989\). The second and third connector use the original bounds with lengths .65 and less than .410. For clarity the unrefined R914 bounds on the radius of points on the second connector give \((1.254+1.466+c_0(.65))/2<1.686\), and therefore \(3.372\) for the active-to-active diameter. These two numbers correct the corresponding intermediate bounds \(1.663\) and \(3.326\) in the initial R914 text. The new first connector has radius at most \((.897+1.254+c_0(47/40))/2<1.664\); the last connector is smaller. Stationary-to-stationary is under \(3.21\). Consequently \(D_{\rm ref}<3.99\) for a solution of the longer input, so the fixed \(.12\) radius would suffice. All of these estimates hold at every phase. The fixed negative ring, cone, marks, held disk and their already proved individual or mixed checks keep their geometry. The three true connectors and every pair involving their interiors still require the new whole-shell metric and physical measurements. The prior 217-source design template and actual scientific ancestors keep their separate identities.
