# A global physical shear prescribes a source second form and changes both ordered contacts

This result concerns the actual physical quadratic lifts used after the [five returned rolling bundles](../notes/2026-12-01-r938-five-changes-reduce-the-global-measured-metric-curvature-and-contact-peaks-of-the-translating-sphere.md). The earlier [material two-jet repair](R938-transverse-tangent-degree-and-compact-physical-two-jet-repairs.md) supplies arbitrary local jets in material variables. Here the change is one explicitly invertible map of all physical space. The [two normalized short-chord moments](R938-both-normalized-short-chord-moments-after-a-spatial-change-of-shape.md) continue to provide stable evaluation at close partners.

## 1. An exact ambient map with no amplitude restriction for injectivity

Let \(E:\mathbb R^3\to\mathbb R^2\) have rank two. Choose \(v\ne0\) with \(Ev=0\), a physical center \(c\), and a \(C^2\) function \(\phi:\mathbb R^2\to\mathbb R\). Define
\[
 \Psi(x)=x+v\phi(E(x-c)).
\]
It is a \(C^2\) diffeomorphism of all \(\mathbb R^3\), with
\[
 \Psi^{-1}(x)=x-v\phi(E(x-c)),\qquad
 D\Psi=I+v q^{T},\qquad q=E^{T}\nabla\phi(E(x-c)).
 \tag{1}
\]
Indeed \(E\Psi(x)=Ex\), so the displayed inverse is exact. Also \(q\cdot v=0\). The rank-one determinant identity gives \(\det D\Psi=1\), and
\[
 (D\Psi)^{-T}=I-qv^T.
 \tag{2}
\]
No smallness bound on \(\phi\) is needed for these assertions. They do not give a uniform prescribed reach.

A useful choice is
\[
 \phi(u)=\tfrac12u^THu\,\chi_1(u_1)\chi_2(u_2),
 \tag{3}
\]
where \(H=H^T\) and each \(C^2\) cutoff equals one near zero and vanishes outside a bounded interval. The map is supported in a physical cylinder, extends along its entire \(v\) fiber, and has bounded first and second derivatives. It has no artificial boundary on the closed material surface.

## 2. Prescribing the entire second form at a real source

Let \(F\) be a \(C^2\) immersion, let \(F(p)=c\), and let \(n\) be its chosen unit normal at \(p\). Write its two coordinate tangent vectors as the rows of a \(2\times3\) matrix \(T\), its metric as \(G=TT^T\), and its second form as \(b\). Suppose
\[
 n\cdot v\ne0.
\]
Then \(B=TE^T\) is invertible. In fact, a tangent vector annihilated by \(E\) would be a multiple of \(v\), which cannot lie in the tangent plane under this hypothesis.

For (3), \(\phi(0)=0\) and \(d\phi(0)=0\). Hence \(\Psi(c)=c\), \(D\Psi(c)=I\), and the source tangent vectors, metric and unit normal are exactly unchanged. The new second form is
\[
 b_{\rm new}=b+(n\cdot v) BHB^T.
 \tag{4}
\]
This follows by differentiating the actual composition \(\Psi\circ F\) twice. Consequently any prescribed symmetric \(b_*\) is realized exactly at the source by
\[
 H=\frac{B^{-1}(b_*-b)B^{-T}}{n\cdot v}.
 \tag{5}
\]
The formula allows \(v\) to be a stored dyadic direction which differs from the true normal.

For example, factor \(G=LL^T\), diagonalize
\[
 L^{-1}bL^{-T}=Q\,\operatorname{diag}(\kappa_1,\kappa_2)\,Q^T,
\]
and replace the two eigenvalues by any desired \(\widehat\kappa_1,\widehat\kappa_2\). In (5) take
\[
 b_*-b=LQ\,\operatorname{diag}
       (\widehat\kappa_1-\kappa_1,\widehat\kappa_2-\kappa_2)\,Q^TL^T.
\]
Both prescribed principal curvatures then hold at \(p\) after this finite map, with exactly the old source metric. If the map is scaled by a scalar \(\alpha\), the source second form is exactly \(b+\alpha(b_*-b)\). This statement is local to the specified source; the metric and curvature at other labels must be reevaluated.

## 3. The two ordered source-partner expressions are different

Let \(y=F(q)\ne c\), \(d=y-c\), \(u=Ed\), \(\beta=\phi(u)\), and let \(m\) be the original unit normal at \(y\). The transformed chord and its squared length are
\[
 d_* = d+v\beta,\qquad
 \ell_*^2=|d|^2+2\beta(d\cdot v)+\beta^2|v|^2.
 \tag{6}
\]
The normal at \(c\) is still \(n\). For any radius \(r>0\), the two signed ordered normal-ball expressions from \(c\) to \(y\) are therefore
\[
 \frac{\pm2r\{n\cdot d+(n\cdot v)\beta\}}{\ell_*^2}.
 \tag{7}
\]
Put \(a=E^T\nabla\phi(u)\). The transformed normal at the partner is
\[
 m_*=\frac{m-a(m\cdot v)}{|m-a(m\cdot v)|}.
\]
It is always defined because (2) is invertible. In the reverse order the numerator is
\[
 m_*\cdot(-d_*)=
 -\frac{m\cdot d+(m\cdot v)\{\beta-\nabla\phi(u)\cdot u\}}
        {|m-a(m\cdot v)|}.
 \tag{8}
\]
Thus one cannot reuse (7) with the labels interchanged while retaining the source normal.

If the partner lies in the constant part of both cutoffs, then
\(\beta=u^THu/2\) and \(\nabla\phi(u)\cdot u=2\beta\).
The braces in (8) reduce to \(-\beta\). A rank-one change of \(H\) can prescribe the scalar \(u^THu\) whenever \(u\ne0\). In particular,
\[
 u^THu=-\frac{2\,n\cdot d}{n\cdot v}
 \tag{9}
\]
annuls the source normal component of the transformed chord. The reverse expression and all other partners still have to be checked. Outside the cutoff core, (9) has to include the actual cutoff factor and its derivative; the core formula alone is only a proposal.

## 4. A conservative global normal-ball bound

For a separate global estimate, assume \(S=F(M)\) is a compact embedded \(C^2\) surface and that its actual pairs obey
\[
 |n_x\cdot(y-x)|\le\frac{|y-x|^2}{2\tau}
 \quad(x,y\in S,\ x\ne y)
 \tag{10}
\]
for some \(\tau>0\). Assume all-space derivative bounds
\[
 \|D\Psi\|\le M,\qquad \|D\Psi^{-1}\|\le M,\qquad
 \|D^2\Psi\|\le K.
\]
Then the transformed surface has the two-sided normal-ball bound with radius
\[
 r_*=\frac{1}{M^2(M/\tau+K)}.
 \tag{11}
\]
To prove it, write \(J=D\Psi(x)\), \(w=J^{-T}n_x/|J^{-T}n_x|\), and
\(\Psi(y)-\Psi(x)=J(y-x)+R\). Taylor's formula gives
\(|R|\le K|y-x|^2/2\). Since
\(1/|J^{-T}n_x|\le M\), (10) yields
\[
 |w\cdot(\Psi(y)-\Psi(x))|
 \le\tfrac12(M/\tau+K)|y-x|^2
 \le\tfrac12M^2(M/\tau+K)|\Psi(y)-\Psi(x)|^2.
\]
This proves (11).

For completeness this pair inequality also proves reach at least \(r_*\). If a point at distance \(\rho<r_*\) had two distinct nearest surface points \(x_*,y_*\), its displacement from \(x_*\) would be a normal of length \(\rho\). Equality of the two distances would imply
\[
 |y_*-x_*|^2
 =2(z-x_*)\cdot(y_*-x_*)
 \le(\rho/r_*)|y_*-x_*|^2,
\]
a contradiction. Nearest points exist by compactness.

Concrete admissible constants for (1) are
\[
 A=\sup_x |v|\,|E^T\nabla\phi(E(x-c))|,\qquad
 M=\frac{\sqrt{4+A^2}+A}{2},\qquad
 K=|v|\,\|E\|^2\sup_u\|D^2\phi(u)\|.
 \tag{12}
\]
For the first formula restrict \(I+vq^T\) to the orthogonal plane generated by \(v,q\). The two nontrivial singular values are
\((\sqrt{4+a^2}\pm a)/2\), with \(a=|v||q|\); the third is one. The inverse has the same maximal singular value. The Hessian formula gives the last bound. All constants used to certify a computed surface must be enclosed for the actual stored cutoffs and coefficients.

This lower bound can be much smaller than the actual reach. It neither repairs a parent without (10) nor establishes the required \(0.1D\) merely from an improved source curvature.

## 5. Time, actual endpoint witnesses and close chords

A continuous family of these maps in the \(C^2\) topology takes a \(C^2\)-continuous path of embeddings to another such path. In particular, a fixed spatial lift multiplied by a \(C^2\) time weight supported strictly inside \((0,1)\) fixes both full endpoint surfaces. Their actual initial diameter and any already proved terminal material and unlabelled image lower bounds are retained. This assertion concerns the same endpoints and labels; it does not transfer bounds from another candidate.

For the quintic lateral cutoff used by the actual script, (3) has total polynomial degree at most twelve on each physical cutoff region. Along a straight physical chord its directional Hessian has degree at most ten. The two integrated moments multiply it by a linear weight, so their degree is at most eleven after splitting at every cutoff crossing. Eight-point Gauss quadrature is sufficient algebraically on every such piece. Floating evaluation of this formula is still a floating evaluation, and does not by itself certify the continuum or arithmetic error. The actual inherited two moments and both true endpoint derivatives must be transported together.

The returned rolling geometry still has measured metric and normal-ball defects. The ambient inverse, the source jet prescription and the bounds above provide further physical directions and possible certificates, not a completed closed isometric family.
