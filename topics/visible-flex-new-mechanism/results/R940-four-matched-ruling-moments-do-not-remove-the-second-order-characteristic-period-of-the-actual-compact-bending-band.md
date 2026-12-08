# Equal energy on every ruling leaves a separate second-order period on the actual compact bending band

**Proved.** On the [thick closed torus with the installed ruled annulus](R940-an-explicit-thick-closed-torus-supports-infinitely-many-exact-compact-first-bendings-and-a-continuum-of-isometric-images-with-distinct-volumes.md), matching four scalar moments suffices to match the entire ruling-energy function of two compact bending profiles. A continuous rotation between two explicit matched profiles connects the opposite first fields while preserving all those energies. One genuine period on a closed transverse characteristic still prevents the proposed rotation from satisfying the complete second-order equations. This rules out that two-parameter expansion with the specified first fields. It does not decide whether distinct embeddings of a particular single fixed metric admit a continuous path.

## All quadratic compatibility equations for a compact correction

Use the binormal coordinates and notation \(X_\sigma=wT-uB,\ X_u=n,\ w=v-\kappa u,\ \xi=\sqrt v/u-\omega,\ \omega_\sigma=\kappa_\sigma/(2\sqrt v)\) from the cited construction. Let the trial and reference have common spatial zero-order field \(X\), first fields \(Y\) and \(Y_*\) annihilating the metric first variation, and let \(W\) denote the difference of their accelerations. Write \(D_{ij}=\partial_iY_*\cdot\partial_jY_*-\partial_iY\cdot\partial_jY\). The required second-order equation is \(\partial_iX\cdot\partial_j W+\partial_jX\cdot\partial_i W=2D_{ij}\). All derivatives here are spatial apart from the original expansion in shape amplitude.

Write \(W=P T+Q B+S n,\ Z=wP-uQ\). The \(uu\) equation is \(S_u=D_{uu}\); a solution vanishing on both fixed collars requires \(\int D_{uu}\,du=0\) on every generator. Once this holds, take the primitive zero on the lower collar. The other two equations are
\[
 wP_\sigma-uQ_\sigma=D_{\sigma\sigma}+(\kappa w-u)S,\quad
 wP_u-uQ_u+\kappa P+Q=2D_{\sigma u}-S_\sigma .
\]
Solving algebraically gives
\[
 P=[Z+(u/2)(2D_{\sigma u}-S_\sigma-Z_u)]/v,\qquad Q=(wP-Z)/u .
\]
The sole remaining equation is the transport equation
\[
 \partial_\sigma|_\xi (Z/u^2)=
 \frac{D_{\sigma\sigma}+(\kappa w-u)S+
 [u w_\sigma/(2v)](2D_{\sigma u}-S_\sigma)}{u^2}.
\]
Here \(w_\sigma,S_\sigma\) on the right are differentiated at fixed \(u\), and \(u_\sigma|_\xi=u w_\sigma/(2v)\). The integral of the right side over one full binormal period must vanish for every \(\xi\). Conversely this and the ruling integrals suffice for a smooth compact correction when the supplied data have compact support in a common interior characteristic interval. Integrate the last equation from one fixed \(\sigma\) with zero initial function; the vanishing periods give a smooth periodic primitive equal to zero outside the interval, and the two algebraic formulas recover periodic \(P,Q\).

## A finite exact moment reduction

For a compact profile \(\phi\), set \(y=\xi+\omega,\ A=\phi-y\phi'+y^2\phi''/2,\ B_1=y\phi''-\phi'\). Differentiating the published field along the straight generator gives \(P_u=B_1/(2\sqrt v),\ Q_u=A-\kappa B_1/(2\sqrt v)\). Substitution \(du=-\sqrt v\,d\xi/y^2\) and integration by parts give
\[
 \int |(Y_\phi)_u|^2\,du=\frac{\sqrt v}{4}\int
 \left\{\left[(\xi+\omega-\kappa/\sqrt v)^2+1/v\right](\phi'')^2+2(\phi')^2\right\}d\xi.
\]
Indeed the integrals of \(A^2/y^2,AB_1/y^2,B_1^2/y^2\) simplify respectively to \(\int(y^2(\phi'')^2/4+(\phi')^2/2),\ \int y(\phi'')^2/2,\ \int(\phi'')^2\). Thus the energy depends only on the three moments of \((\phi'')^2\) through degree two and the integral of \((\phi')^2\).

Take translates of the same nonzero even bump of radius \(1/4\) at \(\xi=C+j\). Assign indices \(\{0,3,5,6\}\) to one profile and \(\{1,2,4,7\}\) to the other. These sets have the same cardinality, sum and sum of squares. Their supports are disjoint, and the four moments coincide exactly. For \(Y_\theta=\cos\theta\,Y_\phi+\sin\theta\,Y_\psi\) the generator energies equal those of \(Y_\phi\) for every \(\sigma,\theta\). It suffices to test the proposed quarter turn \(Y_\psi\) against \(Y_\phi\).

## A real nonzero period on the common gap

On the open gap before the highest bump, integrate from \(u=0\), corresponding to \(\xi=+\infty\). Only the last bump at \(b=C+7\) has been crossed. Up to one overall sign and the positive factor \(I_0=\int(f'')^2\), its partial primitive \(S\) is the complete energy of that bump. In this gap all local \(D_{ij}\) vanish, while
\[
 S=\frac{\sqrt v}4[(b+\omega-\kappa/\sqrt v)^2+I_2/I_0+1/v+2J/I_0]
\]
with \(I_2=\int z^2(f'')^2,\ J=\int(f')^2\) in centred bump coordinates. With \(y=\xi+\omega\), the required characteristic period divided by that same factor is the integral of
\[
 [\kappa y^2-(\kappa^2+1)y/\sqrt v]S
 -[v_\sigma y/(2v^{3/2})-\kappa_\sigma/(2v)]S_\sigma .
\]
At \(\xi=C+6.5\) it is a polynomial of degree at most four in \(C\). The degree-four coefficient vanishes by half-turn parity. Its degree-three coefficient equals one quarter of
\[
 \int\left[4\kappa\sqrt v\,\omega-3\kappa^2-1-\frac{v_\sigma^2}{4v^2}\right]d\sigma.
\]
For the actual spine the bracketed integral is strictly between \(-14.49\) and \(-11.80\). Thus the period is nonzero for every sufficiently large \(C\), including profiles entirely in the strictly installed band. This conclusion is independent of the detailed shape of the even bump and applies to \(C^\infty\) bumps. For the finite \(C^7\) bump \((1-16z^2)^8_+\), the direct polynomial at \(C=50\) is also certified negative, between \(-894400\) and \(-301700\). That separate finite-offset test does not assume the installation extends to this width.

Even allowing a nonzero unknown \(W\) on the two collars does not change this gap contradiction for the specified compact first fields. Any alternative primitive is \(S+S_0(\sigma)\). Its contribution to the period is one common polynomial in \(\xi\) of degree at most two on every gap. On the outer open interval above all eight sources the required period already vanishes there for the zero primitive. Hence that polynomial must vanish identically. This argument leaves the first fields fixed; a different first field involving the surrounding closed surface is a different input.

[Directed computation](../scripts/r940_price_the_full_closed_characteristic_obstruction_after_matching_all_ruling_energies_in_the_thick_compact_bending_band.py). The final 32768 closed quadrant intervals use the analytic spine, both half-turn signs and both derivative reversals. The leading integral is fully enclosed. Direct interval evaluations at \(C=300,2400\) remained undecided, whereas the highest power with nonzero coefficient determines all sufficiently large offsets. Native 47957044685, job 147109538742, artifact 16121661353, 649 bytes, SHA-256 c7d4b633929eb028a9407a287d01ab5667edcfb6d3112e40a7781d179a805dd9.
