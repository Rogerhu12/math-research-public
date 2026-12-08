# A complete signed Bour branch and the remaining metric on planar cross sections

For the rational coefficients of the previously constructed exact ribbon, the signed square root in the immersion has one consistent analytic choice throughout \(|v|\le .18\). Define \(S=d^2 f^2/[(d^2+w^2)(f^2-v^2)]\), where \(d=f'\), \(w=z_0'\). At its maximum \(S\ge S(0)\ge1\); hence \(|w|\sqrt{f^2-v^2}\le |vd|\). Here \(w=-\sin u[1+3h_3(3-4\sin^2u)]\), so upon choosing the central half circle every maximizer is in \(|u|<.225\). The directed computation gives \(S_{uu}<-4.7489932\) on that whole interval for every pitch. There is exactly one maximizing representative \(u_*(v)\), analytic in \(v^2\). Locally its double zero gives
\[
S(u_*,v)-S(u,v)=-(u-u_*)^2\int_0^1(1-b)S_{uu}(u_*+b(u-u_*),v)\,db.
\]
The integral has a strict positive lower bound after changing its sign. Taking the signed factor \(u-u_*\) there and continuing it antiperiodically defines the smooth hard height for the full pitch interval. Thus the corrected lift does not depend on a finite set of sampled pitches.

## The rejected material pair

The two labels used by the earlier terminal-chord optimizer are \((5\pi/6,\pi/3),(11\pi/12,-\pi)\). On the reference tube, first travel at a fixed canonical spine foot to the side \(w=\pi\), then follow \(C+2RN\) to the second longitude. The circular segment costs at most \(\pi R\). The clock at the first label satisfies \(w\ge\pi/3-\pi\bar h/(1-\bar h)>.8\). This follows by integrating the positive bump derivative on the positive half circle, where the primitive of \(h-\bar h\) is between zero and \(\pi\bar h\). The foot longitude drift is bounded by
\[
|\alpha\sin w|\exp((\cos w-1)/\nu^2)\le (R/.35)\exp((\cos(.8)-1)/.12^2)<.5\,10^{-6}.
\]
Indeed the velocity decomposition gives \(|\alpha|\le R/m\), and \(m>.35\) globally by separating the cases \(|\sin u|\ge .4\) and its complement. The clock slope \(b\) is positive on the whole circle, \(b\le1.5164565\), and \(\bar h b<1\). The inverse foot at \(w\ge.8\) stays close to the first longitude. For \(q\le .4\) there its angle would be at most \(.4+\pi\bar h/(1-\bar h)<.8\). Thus the entire path lies on the actual soft tube past the compact splice. The directed speed on the longitude segment is at most \(2.0590210\). The initial material path costs at most **1.5232704**. For two states within one part per million of one common metric, both possible positive chord lengths are at most the path bound times \(1.000002\). Their half-difference is at most **.7616368**. This excludes the imposed .875 chord target on this specific fixed reference and pair, independently of the optimizer.

Run **48000909712**, job **147255501199**, used 1,536 joint longitude/pitch-squared intervals and the separate path checks. Artifact **16141337462**, 426 bytes, SHA-256 `62fbf40acca6601936a26ad623f2c2338d9ae628167f532b5ecfa85d3e166cc2`. Source commit `5eea552b4f334664fbb3eee94abacc6279b409d9`, trigger `ba9dff959cb7acbecee5e638c1b5dc7107a02592`.

## The exact reduced system for the whole soft region

Let the physical section be \(X(s,q)=\Gamma(s)+E(s)z(s,q)\) in an oriented normal frame of a regular spine, with both material coordinates periodic. Write \(\Gamma_s=hT,\ T_s=E p,\ E_s=-Tp^\top+\omega EJ\), where \(J\) rotates planar coordinates by \(\pi/2\). Suppose \(z_q=P(s)t,\ t=(\cos\psi,\sin\psi)\), \(\psi_q=P k\), \(k>0\). Decompose \(z_s+\omega Jz=A t+B Jt\). The exact three metric components are
\[
G_{qq}=P^2,\qquad G_{sq}=PA,\qquad G_{ss}=(h-p\cdot z)^2+A^2+B^2 .
\]
If \(P,A,G_{ss}\) are shared over time then
\[
B=\frac{A_q-P_s}{Pk},\qquad
\partial_s(Pk)=\partial_q(Ak+B_q/P).
\]
On the branch \(H=h-p\cdot z>0\), \(H=\sqrt{G_{ss}-A^2-B^2}\) is the affine projection of the section. Equivalently,
\[
\partial_q\!\left(\frac{H_{qq}}{Pk}\right)+Pk\,H_q=0 .
\]
Indeed \((H_q/P)t+[H_{qq}/(P^2k)]Jt\) then has zero \(q\)-derivative. Its value is \(-p\). To reconstruct a candidate, fix the normal-frame gauge and one initial section point and angle. Integrate \(\psi_s+\omega=Ak+B_q/P\) and \(z_s+\omega Jz=At+BJt\) at \(q=0\), then integrate \(\psi_q=Pk,\ z_q=Pt\). Recover \(h=H+p\cdot z>0\) and integrate the actual Euclidean frame and spine. One must check \(2\pi\) total section turning, zero section translation over one circle, and closure over the other cycle including normal-frame holonomy and section labels. Embeddedness, normal radius and marked movement remain independent. This derivation allows the initial circumference function \(P(s)\) and all underlying shapes to be chosen freely once.

## A restriction on rotating the same noncircular convex section

Fix \(s\), and suppose a centrally symmetric, strictly convex, unit-turn section is congruent at every time with constant-speed material coordinate \(q+\gamma(s,t)\). Other longitudes may have their own section. Choose the center as origin for its planar parametrization \(a(s,q)\), set \(t=a_q/P\), and let \(l=Ja\cdot t\). After pulling the physical velocities into this moving planar frame, the common mixed metric requires
\[
 A(s,q-\gamma)-a_s(s,q)\cdot t(s,q)\ \in\ {\rm span}_{\mathbb R}\{1,t_x,t_y,l\}.
\]
The constant term includes \(P\gamma_s\). The tangent terms include the in-plane center velocity. This identity follows by differentiating the rotated, translated parametrization.

If the contact phase ranges over an interval, all translated differences of \(A\) lie in the zero-mean part of that space, of dimension at most three. The translated differences of a real smooth function having \(m\) positive Fourier frequencies span at least \(2m\) dimensions: project to those frequencies and use independence of the complex exponentials on the parameter interval, including the constant exponential. Hence \(A\) has at most one nonzero frequency pair. When that pair is even, its cosine and sine are both even under the half-period; the zero-mean even subspace above has dimension at most one, since \(t\) is odd and \(l\) is even. For an odd pair, both modes must lie in \({\rm span}(t_x,t_y)\). The two tangent components are then a single sine-cosine pair. Constant unit length forces an orthogonal coefficient matrix, and turning number one forces frequency one. Its integrated section is a circle. Consequently for a noncircular section the common \(A\) is constant around that circle. The odd part of the displayed equation also forces zero in-plane center velocity because \(a_s\cdot t\) is even. This result concerns fixed per-longitude congruence and this arclength registration. A genuine change of the curvature density of a fixed-perimeter section, or a general Cartesian soft surface, is free of that assumption.
