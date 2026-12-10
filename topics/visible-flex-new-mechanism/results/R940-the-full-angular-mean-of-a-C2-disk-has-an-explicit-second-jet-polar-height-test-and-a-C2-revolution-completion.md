# R940: the full angular mean has an exact second-jet polar height test and a C² rotational completion

## Status and scope

This is a local theorem about the actual angular mean of one C² Cartesian immersion. It proves the missing regularity implication at a pole when a definite second-jet scalar is positive. It does not prove positivity on an entire annulus, a whole reference reach bound, a common-metric movie, or the required macroscopic motion. The theorem was independently checked by the root and cap-metric branches during the shared connector backoff.

The relevant actual construction and immutable input identities are in [the complete material-disk and mean-reference record](../notes/2026-12-10-a-positive-complete-material-disk-retains-the-actual-chiral-image-and-its-two-jet-while-pricing-the-variable-full-mean-metric.md). Its sampled height-root ratio is not promoted to a directed coefficient enclosure here.

## Statement

Let \(X\) be a C² immersion on a Cartesian neighborhood of the origin and write
\[
 X(t,u)=X(t\cos u,t\sin u),\qquad P=X(0).
\]
Angular brackets denote normalized integration over \(0\leq u<2\pi\). The Cartesian Taylor polynomial has the form
\[
 X(t,u)=P+tA(u)+\tfrac12t^2B(u)+o(t^2),
 \qquad
 B(u)=B_0+B_c\cos(2u)+B_s\sin(2u).
\]
Here \(A\) has only first harmonics. Equivalently, with Cartesian second derivatives at the origin,
\[
 B_0=(X_{xx}+X_{yy})/2,\quad B_c=(X_{xx}-X_{yy})/2,\quad B_s=X_{xy}.
\]
Here and below these are ambient vectors. Put
\[
 a_0=\langle |A|^2\rangle>0,\qquad
 c_* = |B_0|^2-|B_c|^2-|B_s|^2.
\]
Define the complete angular mean coefficients
\[
 E=\langle |X_t|^2\rangle,\quad
 F=\langle X_t,X_u\rangle,\quad
 G=\langle |X_u|^2\rangle,
\]
and, for \(t>0\),
\[
 R=\sqrt G,\qquad
 Q=E-\frac{F^2}{G}-\frac{G_t^2}{4G}.
\]
Then
\[
 \frac{Q(t)}{t^2}\longrightarrow c_*,
 \qquad
 \frac{Q_t(t)}{t}\longrightarrow 2c_*,
 \qquad
 R_t\longrightarrow\sqrt{a_0},\quad R_{tt}\longrightarrow0.
\]
The derivatives on the punctured disk are classical; the identities below obtain them from second position derivatives only. The scalar also has the particularly simple Cartesian expression
\[
 c_* = X_{xx}\cdot X_{yy}-|X_{xy}|^2.
\]

If \(c_*>0\), then \(Q>0\) on a sufficiently small fixed punctured disk. The exact integrals
\[
 Z_t=-\sqrt Q,\qquad \alpha_t=F/G
\]
give a C² immersion across the pole:
\[
 Y(t,u)=\bigl(R(t)\cos(u+\alpha(t)),\
                 R(t)\sin(u+\alpha(t)),\
                 Z(t)\bigr).
\]
Its first fundamental form on the punctured chart is exactly
\(E\,dt^2+2F\,dt\,du+G\,du^2\). In radius coordinates, its height satisfies
\[
 Z_{RR}(0)=-\frac{\sqrt{c_*}}{a_0}.
\]
In particular the two principal curvatures at the pole agree, with this signed value for the upward graph convention.

If \(c_*<0\), this particular mean metric has no real rotational height root on any sufficiently small punctured disk. The case \(c_*=0\) is not decided by the second jet.

## Proof using only C² data

Use the real Hilbert inner product \(\langle V,W\rangle\), with its angular average, and set
\[
 U=(X-P)/t,\qquad
 \mathcal E(V,W)=\langle V,W\rangle-\langle V_u,W_u\rangle .
\]
Let
\[
 a=\langle |U_u|^2\rangle,\qquad
 b_1=\langle U_u,U_{ut}\rangle,\qquad
 b_2=\langle U_t,U_u\rangle .
\]
For every periodic \(W\) for which the expressions make sense,
\[
 \mathcal E(A,W)=0
\]
because \(A_{uu}=-A\). Direct substitution of \(X=P+tU\), together with
\(\langle U,U_u\rangle=0\), yields the exact identity
\[
 Q=\mathcal E(U,U)+2t\mathcal E(U,U_t)+t^2 L,\qquad
 L=\langle |U_t|^2\rangle-\frac{b_1^2+b_2^2}{a}.
\]
No asymptotic third derivative has been used.

The Cartesian C² Taylor theorem gives, uniformly in the angle,
\[
 U=A+\tfrac12tB+o(t)\quad\hbox{with two angular derivatives},\qquad
 U_t=\tfrac12B+o(1)\quad\hbox{with one angular derivative}.
\]
Also
\[
 tU_{tt}=X_{tt}-2U_t\longrightarrow0.
\]
The first-harmonic versus zeroth-and-second-harmonic orthogonality gives
\(b_1,b_2\to0\) and \(a\to a_0\). Therefore
\[
 \frac{Q}{t^2}\longrightarrow
 \tfrac34\mathcal E(B,B)+\tfrac14\langle |B|^2\rangle
 =\langle |B|^2\rangle-\tfrac34\langle |B_u|^2\rangle
 =c_*.
\]

The derivative limit follows from the same identity. Integration by parts gives
\[
 \mathcal E(U,U_{tt})=\langle U+U_{uu},U_{tt}\rangle=o(1)
\]
since \(U+U_{uu}=O(t)\) and \(tU_{tt}\to0\). In addition,
\[
 (b_1)_t=\langle |U_{ut}|^2\rangle-\langle U_{uu},U_{tt}\rangle,
 \qquad
 (b_2)_t=\langle U_{tt},U_u\rangle+\langle U_t,U_{ut}\rangle.
\]
Consequently \(t(b_1)_t,t(b_2)_t\to0\), and \(tL_t\to0\). Differentiating the exact expression for \(Q\) now gives
\[
 Q_t=4\mathcal E(U,U_t)+2t\mathcal E(U_t,U_t)
       +2t\mathcal E(U,U_{tt})+2tL+t^2L_t,
\]
so \(Q_t/t\to2c_*\).

For merely C² \(X\), the integration-by-parts derivative identities can first be verified after Cartesian smoothing on any compact punctured annulus. All expressions on their displayed right sides converge continuously under C² approximation. Their distributional identities therefore pass to classical derivatives with those continuous right sides. This justifies the preceding differentiation without assuming a third position derivative.

Since \(a_t=2b_1\),
\[
 R=t\sqrt a,\quad
 R_t=\sqrt a+\frac{tb_1}{\sqrt a},\quad
 R_{tt}=\frac{2b_1+t(b_1)_t}{\sqrt a}
              -\frac{tb_1^2}{a^{3/2}}.
\]
This proves \(R_t\to\sqrt{a_0}\), \(R_{tt}\to0\), and
\((R_t-R/t)/t=b_1/\sqrt a\to0\).

If \(c_*>0\), the already proved limits imply
\[
 Z_t/t\to-\sqrt{c_*},\qquad
 Z_{tt}=-Q_t/(2\sqrt Q)\to-\sqrt{c_*}.
\]
The inverse radius coordinate is valid near the pole because \(R_t>0\). Thus
\[
 Z_R/R\to-\sqrt{c_*}/a_0,\qquad
 Z_{RR}=(Z_{tt}R_t-Z_tR_{tt})/R_t^3
       \to-\sqrt{c_*}/a_0.
\]
These are exactly the radial graph conditions giving a continuous Cartesian Hessian at the pole.

Finally \(F=t^2b_2\) and \(G=t^2a\), hence
\[
 \alpha_t=b_2/a\to0,\qquad t\alpha_{tt}\to0.
\]
Together with the two displayed radius limits, these show that
\((R/t)\operatorname{Rot}(\alpha(t))(x,y)\) is C² in the original Cartesian disk, with zero horizontal second derivative at the origin. The graph argument for \(Z\) therefore proves the C² assertion for the full original-material parametrization, including its twist. Its metric identity follows by direct differentiation.


## A useful symmetry corollary

Suppose the actual immersion has the exact half-turn symmetry
\[
 X_h(-x,-y)=-X_h(x,y),\qquad X_z(-x,-y)=X_z(x,y)
\]
after centering the horizontal pole. Then the horizontal Hessian and
vertical first derivative vanish at the origin. All three Hessian
vectors are normal there, so the Gauss equation gives
\[
 c_* = K(0)\det(g(0)).
\]
Therefore strictly positive actual polar Gauss curvature proves the
positive-height test for this symmetric chart. This corollary still
requires the actual symmetry and curvature hypotheses; a curvature
bound for a different physical surface is not transferable.

## Fixed height changes and actual material maps

For a fixed C¹ multiplier \(h(t)\) with \(h(0)>0\), replacing \(Z_t\) by
\(-h(t)\sqrt Q\) retains a C² pole and changes the signed polar curvature to
\[
 -h(0)\sqrt{c_*}/a_0.
\]
The resulting fixed reference coefficient is
\[
 E_{\rm new}=R_t^2+h^2Q+F^2/G,
\]
with \(F,G\) unchanged. The already declared quintic height compressions satisfy these hypotheses. This is a choice of a new construction metric and does not identify it with a previously frozen metric.

A material map whose Cartesian two-jet at the pole is the identity leaves
\(A,B_0,B_c,B_s\) unchanged. In particular the three already certified
\(O(r^5)\) Cartesian material displacements in the actual 82e97f10 chain
do not change this polar test. Their actual coefficient \(c_*\) still has
to be evaluated and enclosed from the literal 2e7b42d1 two-jet before
using this theorem as its numerical pole certificate.

The lemma also applies when the radial coordinate is \(\sin t\), as in
the actual cap: the change \(\sin t=t+O(t^3)\) has the identity first and
second Cartesian radial jets and does not alter \(A\) or \(B\).

## Remaining obligations

For the actual new reference, this theorem reduces the pole obligation
to a finite second-jet scalar enclosure. Positivity of \(Q\) away from
the pole, the exact full meridian integration, continuous diameter and
normal-pair bounds, the rest of the closed initial surface, and the
same fixed metric for the entire motion remain separate obligations.


## The literal 2e7b cap now passes the directed polar test

Native run **48476015896**, job **148911661441**, was completed from
trigger **7dfcacd1b7902e92951e012403926934b61c9619** and source
**bd12cb09ab17e0b19d0ecf81e2bf0dd19cc8bc50**:
[the actual coefficient evaluator](../scripts/r940_enclose_the_actual_chiral_polar_second_jet_and_its_full_mean_height_coefficient.py)
with [its fixed configuration](../computations/20261210-actual-chiral-polar-second-jet-and-mean-height-coefficient.json).
Artifact **16367749999** is 5304 bytes and has ZIP SHA256
**191ec5cbe4e541e143fb66af82873d59d7f846a75f49b2e5b60395b11df82fbc**.
The source run took 5.11081805 seconds; its enclosing runner receipt is
5.633202126 seconds. This was a new polar calculation, without another
optimization step or reconstruction of an old nonlinear history.

The immutable members are the actual 6047883f angular primitive, the
63ec1ad3 original short cap, the **2e7b42d1** physical endpoint, and the
**82e97f10** three-map chain. The latter three material maps have the
already certified identity Cartesian two-jet at the pole.

The calculation does not fit a limiting coefficient from nearby samples.
For every literal paired, trace and physical spline bank it reads only
the constant, first and second angular harmonics. Every stored binary
coefficient and the actual binary spline knots is converted exactly to
a rational before 192-bit Arb arithmetic. The outer spectral replacement
is identically the original position for \(y\ge .985\); the installed
waist correction is identically zero there. The remaining higher
angular terms vanish to at least third Cartesian order. Thus these
low-order coefficients are the actual Cartesian two-jet.

With \(A(u)=A_x\cos u+A_y\sin u\), the horizontal first-derivative
matrix is approximately
\[
 [A_x\ A_y]_h =
 \begin{pmatrix}
 7.163589681596139& .872325343376797\\
 -.856939509323813&7.006893013724722
 \end{pmatrix}.
\]
All Hessian vectors are vertical. Their zeroth, cosine and sine
coefficients \(B_0,B_c,B_s\), in the convention of the theorem, are
approximately
\[
 (-24.481736361741019,\;-12.890708160590837,\;-2.023376121641451).
\]
The directed output, with endpoints widened for readability, proves
\[
\begin{aligned}
 50.95443182969628&<a_0<50.95443182969630,\\
 2595.0910873409626&<\det g(0)<2595.0910873409628,\\
 429.0910074746403&<c_*<429.0910074746405,\\
 .16534718552569&<K_{\rm actual}(0)<.16534718552570,\\
 .4065301340436&<|\kappa_{\rm mean}(0)|<.4065301340438,\\
 .1162676183364&<.286|\kappa_{\rm mean}(0)|<.1162676183366.
\end{aligned}
\]

The actual position interface was also evaluated directly at the pole
at five angles. Its first-jet and second-jet differences from the
coefficient formulas were respectively \(1.777\cdot10^{-15}\) and
\(5.330\cdot10^{-15}\), and the pole position spread was zero. These
floating-point checks confirm the interface labels; the directed
inequalities come from the literal coefficients, not these checks.
Independent nearby values of \(Q/t^2\) at
\(t=2^{-5},2^{-7},2^{-9},2^{-11}\) were
\(430.3510504,429.2041363,429.0982216,429.0914589\).
They remain finite consistency diagnostics.

The theorem therefore proves that the complete mean metric of this
specific physical cap, including the three accepted material maps,
has a genuine C² rotational pole. It also proves C² poles for the
declared fixed height multipliers \(h\), with the stated changed
curvature. It does not by itself locate a uniform positive-height
neighborhood, close the rest of the reference meridian, supply a whole
normal tube or produce the fixed-metric closed movie.

## Free the linear polar material jet without changing the physical image

For this exact physical cap, write \(G_0=A^{\mathsf T}A\).
Its complete angular mean at the pole is \(a_0 I\).
A material change with identity Cartesian first derivative leaves \(G_0\)
unchanged. Hence any chain of the former \(O(r^5)\) maps has the exact
polar relative error
\[
 \varepsilon_{\rm pole}
 =\sqrt{1-\frac{\det G_0}{a_0^2}},
 \qquad
 .0220559545264<\varepsilon_{\rm pole}<.0220559545266.
\]
These bounds follow by exact rational comparisons of the widened
directed \(a_0,\det G_0\) endpoints above. They exclude one ppm for this
fixed physical image under that restricted material-jet class. They do
not exclude changing the physical first jet or using the following
larger material class.

Let \(d=\sqrt{\det G_0}\) and
\[
 L=\sqrt d\,G_0^{-1/2},\qquad M=L-I.
\]
Then \(\det L=1\) and \(L^{\mathsf T}G_0L=dI\).
For a fixed \(0<\eta<1\), in the complete Cartesian material disk put
\[
 \rho=|q|^2,\qquad
 \chi(\rho)=(1-\rho/\eta)_+^3,\qquad
 \Phi(q)=(I+\chi(\rho)M)q .
\]
The disk radius here is normalized to one. The same formula, set to
the identity outside its support, is C² on the entire plane. Its
differential satisfies
\[
 \|D\Phi-I\|
 \le \|M\|\,(\chi+2\rho|\chi'|)
 \le\frac{32}{25}\|M\|.
\]
Indeed, on \(s=\rho/\eta\in[0,1]\), the middle scalar is
\((1-s)^2(1+5s)\), with maximum \(32/25\) at \(s=1/5\).
This bound is independent of the chosen fixed support radius.

For the actual polar error above, the larger eigenvalue of \(L\) is
\(((1+\varepsilon_{\rm pole})/(1-\varepsilon_{\rm pole}))^{1/4}<1.012\);
the other is its reciprocal. Therefore \(\|M\|<.012\) and
\(\|D\Phi-I\|<.01536<1\). Integrating this differential bound on line
segments proves global injectivity and a uniform lower distance
bound. The map is the identity off a compact disk, so it is onto the
plane and preserves orientation. Since it fixes a whole neighborhood
of the unit circle, it maps the closed material disk onto itself and
preserves every boundary jet.

At the pole, \(\Phi(q)=Lq+O(|q|^3)\): its first derivative is \(L\) and
its second derivative is zero. Composing the actual position with
this genuine positive material map changes the polar first metric to
\(dI\), while the physical image, all its curvatures and all global
normal contacts are exactly unchanged. The original latitude chart
\(q=\sin(t)(\cos u,\sin u)/\sqrt{s_b}\) has the required Cartesian
first and second radial jets; the same linear \(L\) acts on the
\(t\)-Cartesian polar jet. The Hessian transforms by the ordinary
bilinear pullback. Thus \(c_*\) is multiplied by \((\det L)^2=1\),
and the new mean pole curvature is \(-\sqrt{K_{\rm actual}(0)}\).

This construction removes the particular polar material restriction.
It does not assert an improvement of the complete angular metric:
every chosen fixed support and its actual six position jets must
still be evaluated on the whole disk. A finite binary matrix used
in computation must receive its own directed residual and positivity
check, rather than being identified silently with the exact matrix
\(L\).

## Three complete actual polar maps and the selected fourth material layer

The general Cartesian construction has now been evaluated on the literal
2e7b/82e97 image and map chain, with every first and second position
derivative. Source **65cbc1ed756556ab0cfe6ed0ade0bacacfd68c6f** ran as
**48477757372 / J148917418122**, trigger
**295bcb794e85e0340f4c18965fa217e5c6b3e634**.
Artifact **16369367790** is 8299 bytes, ZIP SHA256
**8a4616a51b0f8f51defa5395681ce97623cc057b8cb06be307c7c25e71ce9aa8**.
The source elapsed time was 161.831107852 seconds.

The exact binary matrix used by the position evaluator is
\[
 M=\begin{pmatrix}
 -.010704974896038166&-.0023996144719065035\\
 -.0023996144719065035&.010826631868007697
 \end{pmatrix}.
\]
A new directed calculation on these binary entries proves
\[
\begin{aligned}
 1.00000000000000007808
 &<\det(I+M)<1.00000000000000007809,\\
 \|D\Phi-I\|&<.019966717676066,\\
 \varepsilon_{\rm new\ pole}&<1.9479812836730\,10^{-17}.
\end{aligned}
\]
The derivative bound here deliberately uses the Frobenius norm of the
actual rounded matrix; it is not the sharper bound for the ideal
unrounded \(L\). The new material map is consequently an orientation
preserving C² diffeomorphism on the whole disk. It is the identity
on a full boundary neighborhood and changes no physical image point set.

All three fixed supports \(\eta=.025,.05,.1\) passed the complete
position-jet difference checks (maximum relative difference
\(1.5060\,10^{-7}\)) and preserved the full work and guard maxima:
respectively .20871156170778749 at 7749 points and
.20957744450706017 at 21733 points. For the selected \(\eta=.025\),
the near-pole guard ring at \(x=1-10^{-6}\) improved from
.022074695216825146 to .000021801231792739628.
The corresponding values for the two larger supports were
.000020095866387848105 and .000019245437900217155.

The independent 58975-point comparison gives exactly the same complete
peak .20942309371357393 for the parent and the selected map. Its
near-pole ring improves from .022074695222155993 to
.000021801490349915298. This is not an enclosure of the continuous
whole-disk metric error; the prior denser peak .209640924 remains
part of the record. The fixed physical image and its full boundary
Dirichlet energies have not changed.

The selected added layer is
**actual-polar-map-support-0p025.npz**, 1081 bytes, SHA256
**bdb9608fabeb6b00dc5d6ab2968fc16ab22df0ef3ff7a008d6452c9cf1922898**.
It is composed after the three actual 82e97f10 material layers, using
the displayed matrix and fixed support. The other two actual candidates
are retained in the same artifact, not silently substituted for it.
[The complete six-jet source](../scripts/r940_release_the_actual_polar_linear_material_jet_by_a_positive_cartesian_disk_map.py)
and [its exact input configuration](../computations/20261210-positive-cartesian-polar-material-map.json)
reproduce the map. Future physical changes must recompute their own
polar first metric; this matrix is tied to the current 2e7b image.
