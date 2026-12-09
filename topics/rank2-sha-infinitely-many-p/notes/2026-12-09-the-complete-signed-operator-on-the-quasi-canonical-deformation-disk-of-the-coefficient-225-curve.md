# The complete signed operator on the quasi-canonical deformation disk of the coefficient-225 curve

Let \(E\) and \(R\) be the curves \(y^2=x^3+225\) and \(y^2=x^3+5625\), respectively. Put \(K=\mathbf Q(\sqrt{-3})\) and fix a sufficiently large prime \(p\equiv-1\bmod 90\). Both curves have root number \(+1\) and primitive CM conductor \(\mathfrak f=(90)\). At two their odd square coefficients are sixth powers in \(\mathbf Q_2\), since cubing is an isomorphism on the units there. At three their defining cubic twists \(15,75\) have valuation one and conductor exponent four over the ramified quadratic field. At five the cubic twists have valuations one and two, giving both nontrivial tame characters. The finite characters at the complete conductor remain marked separately.

For \(D=E,R\), write \(\psi_D\) for its arithmetic Hecke character, \(\Omega_D\mathcal O_K\) for the period lattice of its Néron differential \(\omega_D\), and \(\mathcal A_D\) for the complete orbit of \(\Omega_D/90\) under the kernel of its finite character. Each orbit has 648 points. Use one fixed split smoothing ideal \(\mathfrak l=(\lambda)\) of norm \(s\) prime to \(90p\). Put \(f_{\mathfrak l}\) equal to the inverse Robert function, so that the sign convention below is translation sum minus \(s\) copies of the original Eisenstein function. Define
\[
  J_D(Z)=\sum_{A\in\mathcal A_D}
               (d\log f_{\mathfrak l}/\omega_D)(A+Z).
\]
The same differential and marking are used in each of the following finite sums. The weight-one value at the unshifted point is \(J_D(O)\). The rank-zero reference has \(J_R(O)\) a unit away from finitely many primes, by its nonzero algebraic primitive central value and the fixed smoothing factor. The value \(J_E(O)\) is zero. The local period and parameter choices will be synchronized before comparing the power series.

## Finite marked traces

Let \(K_\infty^-/K\) be the anticyclotomic \(\mathbf Z_p\)-extension. Write \(D_{m-1}\) for its layer of degree \(p^{m-1}\), for \(m\ge1\), and \(\sigma\) for a compatible generator of \(\Gamma=\operatorname{Gal}(K_\infty^-/K)\). For a cyclic subgroup \(C\) of order \(p^m\), its label \(j(C)\bmod p^{m-1}\) is obtained by identifying the primitive torsion points with \((\mathcal O_K/p^m)^\times\) using the chosen CM generator and dividing out by \((\mathbf Z/p^m)^\times\mu_{p^2-1}\). Write \(j(x)\) for the same label on a unit. Changing a generator requires transporting the label on every layer.

On either curve define the full and primitive sums
\[
 A_{m,j}=\sum_{j(C)=j}\ \sum_{T\in C}J_D(T),\qquad
 X_{m,j}=\sum_{j(C)=j}\ \sum_{\langle T\rangle=C}J_D(T).
\]
The superscript \(D\) is suppressed in this calculation. Each label has \(p+1\) cyclic subgroups, permuted transitively by the tame roots. Given a parent group, each lift of its label specifies exactly one child group. Hence \(X_{m,j}=A_{m,j}-A_{m-1,j_0}\) for \(m\ge2\), where \(j_0\) is the label reduced by one level. Summing the primitive traces over the \(p\) lifts of \(j_0\) takes the complete preimage under \([p]\) of each primitive parent point. The norm compatibility of \(f_{\mathfrak l}\) under \([p]\), the factor \(p\) on pulling back the differential, and \([p]\mathcal A_D=-\mathcal A_D\) give
\[
 \sum_{j\mapsto j_0}X_{m,j}=-p X_{m-1,j_0}.
\]
Here the logarithmic derivative of the even Robert function is odd. This also gives
\(A_{1,0}=\sum_{T\in D[p]}J_D(T)+pJ_D(O)=0\), including for the reference.

For a finite character \(\chi\) of \(\operatorname{Gal}(D_{m-1}/K)\), keep the Fourier convention \(\widehat X_m(\chi)=\sum_j\chi(\sigma)^j X_{m,j}\). Let its ideal character be \(\chi(I)=\chi(\sigma)^{j(\psi_D(I))}\) on ideals prime to \(90p\). The ambiguous global sixth roots, as well as every rational \(p\)-adic unit, are killed. Then
\[
 \widehat X_m^D(\chi)=(-p)^m\,\frac{90}{\Omega_D}
       \big(\psi_D(\mathfrak l)\chi(\mathfrak l)^{-1}-s\big)
          L^{(90p)}(\bar\psi_D\chi,1).                                      \tag{1}
\]
To verify (1), write a point \(A+T\) with numerator \(y=p^m a+90x\) modulo \(90p^m\), with \(a\) in the complete old orbit and \(x\) any unit modulo \(p^m\). Each ideal prime to \(90p\) has exactly one generator in the class \(p^m\mathcal A_D\) of the old coordinate. It is \((-1)^m\psi_D(I)\), and the \(p\)-slot of \(y\) has the same label as \(x\). Thus the unsmoothed weight-one sum is \((-p)^m(90/\Omega_D)L^{(90p)}(\bar\psi_D\chi,1)\). The sum over the smoothing kernel uses the enlarged lattice \(\lambda^{-1}\Omega_D\mathcal O_K\). Rescaling to the old lattice contributes \(\psi_D(\mathfrak l)\) on the old mark and \(\chi(\mathfrak l)^{-1}\) on the \(p\)-weight. Subtracting \(s\) copies of the unsmoothed sum proves (1). The Eisenstein summation can be made first with a norm-power parameter for absolute convergence and then continued to zero, as in the [actual marked first-layer trace](2026-12-09-a-full-angular-trace-of-weight-one-in-the-first-anticyclotomic-field-of-the-coefficient-225-curve.md). The Euler factor at \(p\) is omitted also for the trivial character and for characters inflated from any lower layer.

For a primitive character of \(p\)-conductor \(p^m\) with \(m>1\) odd, the sign at the center is \(-1\) for both curves. This is the inert root-number computation for an anticyclotomic twist of a type-\((1,0)\) character with sign \(+1\) at the trivial twist. See [Agboola and Howard, proof of Proposition 3.1](https://arxiv.org/pdf/math/0401124) and [Burungale, Kobayashi and Ota, (1.5)](https://doi.org/10.1017/S147474802300021X). By (1) and finite Fourier inversion, \(X_{m,j}\) is constant across the lifts of a fixed \(j_0\) at these odd levels. The trace relation gives \(X_{m,j}=-X_{m-1,j_0}\) there. The parent identity gives \(A_{m,j}=A_{m-2,j_{00}}\), and \(A_{1,0}=0\). Thus
\[
              A_{m,j}=0\quad(m\text{ odd}),\qquad
              A_{m,j}=X_{m,j}\quad(m\text{ even}).                         \tag{2}
\]

## A single bounded comparison

Write \(\mathscr L_E,\mathscr L_R\) for the original signed Rubin series, using a common integral generator \(v_+\) of the local signed line in the Honda model for \(-p\). Fix compatible division generators. On the positive-sign branch the specialization formula, including the trivial character, is
\[
 \mathscr L_D(\vartheta)=
 \frac{L^{(90p)}(\overline{\psi_D\vartheta},1)}
      {\Omega_D\,\delta_{\vartheta^{-1}}(v_+)} .
\]
The reference series \(\mathscr L_R\) is a unit in the integral Iwasawa algebra for all sufficiently large \(p\), by the signed primitive rank-zero comparison for \(E_{5625}\) and its nonzero algebraic central value. A change of division generator by a local CM unit contributes one scalar and one group translation: \(d(g([a]T))/\omega=a((dg/\omega)([a]T))\). With the common generator the signed local factors are identical. Both smoothing factors have unit augmentation for all sufficiently large \(p\), since \(\psi_D(\mathfrak l)-s\ne0\) by its complex absolute value.

In the convention of (1), an action of \(\sigma\) on \(X_m=X_{m,0}\) multiplies its transform by \(\chi(\sigma)^{-1}\). Therefore the ratio in (1) is the value at \(\chi^{-1}\) of the bounded Iwasawa element
\[
 P=\frac{\mathscr L_E}{\mathscr L_R}\,
       \frac{\psi_E(\mathfrak l)[\mathfrak l]-s}
            {\psi_R(\mathfrak l)[\mathfrak l]-s},                           \tag{3}
\]
in the matched normalization. Here \([\mathfrak l]\) has value \(\chi(\mathfrak l)^{-1}\) at \(\chi^{-1}\). Any fixed unit change of the mark or differential must be included on the corresponding side. At an odd primitive conductor both sides of the multiplication identity are zero by (1). Fourier inversion on each finite group proves \(X_m^E=P(\sigma-1)X_m^R\) for every \(m\); the notation \(P(t)\) uses \(t=\sigma-1\). No division by any individual character value is used. In particular the order of \(P\) at the augmentation, and the valuation of its first nonzero coefficient, equal those of the original \(E\)-series with the fixed integral normalization.

## The action on the full projected disk

Identify the two special \(p\)-divisible groups and the compatible division generators using a unit \(r_0\) with \(r_0^3=5\) in the unramified quadratic local field. The map \(\iota:E\longrightarrow R\) is \((x,y)\mapsto(r_0^2x,r_0^3y)\). Use \(\omega_R'=r_0\omega_R\), so \(\iota^*\omega_R'=\omega_E\), along with the dual de Rham basis scaled by \(r_0^{-1}\). Use this common framing on the whole deformation disk. Relative to native Néron coordinates the weight-\((2n+1)\) contribution for the reference is multiplied by \(r_0^{-(2n+1)}\); at the initial weight one this is just the fixed unit \(r_0^{-1}\). Equivalently absorb this initial constant into (3) when comparing with its two native Néron normalizations. This coordinate choice retains both actual prime-to-\(p\) markings and both smoothing subgroups.

Let \(W\) be the unramified coefficient ring and \(W[[u]]\) the integral height-two deformation ring. Denote by \(F_D(u)\) the marked weight-one value in its framed differential and put \(F_D^+(u)=\sum_{p+1\mid i} f_{D,i}u^i\). For even \(m\) the quotient by \(C\) specializes to the isogeny \([-p]^{m/2}\); it fixes the level-\(90\) points and preserves the smoothing subgroup. Let \(u_C\) be its quasi-canonical parameter, and \(\lambda_C\) the multiplier of the isogeny on the framed differentials. With the matched source differentials this multiplier is common to the two comparisons and is nonzero. The norm relation for the logarithmic derivative along \(C\) gives \(\sum_{T\in C}J_D(T)=\lambda_C F_D(u_C)\). Summation over the tame translates of \(C\) projects to
\[
               A_{m,j}^D=(p+1)\lambda_C F_D^+(u_C).
\]
Gross's quasi-canonical calculation for the order \(\mathbf Z_p+p^m\mathcal O_{K_p}\) gives \(v_p(u_C)=1/((p+1)p^{m-1})\).

For \(a\in\mathcal O_{K_p}^\times\), let \(u\mapsto\tau_a(u)\) be the change of framing and \(k_a(u)\) its actual multiplier on the differential, with \(k_a(0)=a\). At each even level conjugation by the special isogeny \([-p]^{m/2}\) is trivial on these units. The square of the source action by \(a\) and the quotient action gives \(\lambda_{aC}/\lambda_C=k_a(u_C)/a\). Thus the action on the series is
\[
                  U_a F(u)=\frac{k_a(u)}a F(\tau_a(u)).
\]
Rational units act trivially. For a tame root \(z\), one has \(k_z=z\) and \(\tau_z(u)=z^{1-p}u\). On the invariant disk \(W[[u^{p+1}]]\) the action factors through \(\Gamma\). Take \(a\in1+p\mathcal O_{K_p}\) representing the above generator \(\sigma\). The operator \(U_a-1\) is topologically nilpotent for \((p,u)\): its reduction modulo \(p\) strictly raises the \(u\)-adic filtration because the tangent multiplier is one. This also gives nilpotence on each finite \((p,u)\)-adic quotient. The completed operator \(P(U_a-1)\) is consequently defined over \(W\).

Equation (2) and all the finite identities give the following integral equality at \(u_C\) for every even \(m\):
\[
                      F_E^+=P(U_a-1)F_R^+ .                               \tag{4}
\]
It holds as a power series. In fact, if the difference were nonzero, divide it by its least coefficient valuation and take the first index with unit coefficient. At every parameter of sufficiently small positive valuation this term is the unique term of least valuation. This contradicts the infinitely many evaluations at \(u_C\) with the stated valuations tending to zero.

## Triangular recovery of the signed series

Use the Gross–Hopkins horizontal frame \(\Phi_0,\Phi_1\), with period coordinate \(w\), as in the [horizontal comparison at the marked curve](2026-12-09-two-characteristic-zero-horizontal-coefficients-for-the-first-quadratic-robert-residue.md). The CM action on the horizontal de Rham lines is \(a,\bar a\). Therefore
\[
 w(\tau_a(u))=\rho w(u),\qquad
 \frac{k_a(u)}a=\frac{\Phi_0(\tau_a(u))}{\Phi_0(u)},\qquad
 \rho=\frac a{\bar a}.
\]
Indeed the pullback of \(\Phi_0(\tau)(e_0+w(\tau)e_1)\) is \(a\Phi_0(\tau)(e_0+(\bar a/a)w(\tau)e_1)\), and equals \(k_a\Phi_0(u)(e_0+w(u)e_1)\). Thus (4) gives \(h_{E,n}=P(\rho^n-1)h_{R,n}\) in the common chart for every \(n\) divisible by \(r=p+1\). Inverting the reciprocity convention would invert both actions together.

Write \(v=u^r\), \(d=(\rho-1)/p\bmod p\), with \(d\ne0\) for a generator. The horizontal formulas \(\Phi_0=1-v/p+O(v^2)\), \(w=(u/c_p)(1+v/p+O(v^2))\) give
\[
 \tau_a(u)=\rho u+\frac{\rho-\rho^{r+1}}p u^{r+1}+O(u^{2r+1}),
 \qquad
 \frac{k_a(u)}a=1+\frac{1-\rho^r}{p}v+O(v^2).
\]
Hence, for every \(j\ge0\), reduction modulo \(p\) gives
\[
 (U_a-1)\big(hv^j+O(v^{j+1})\big)
   =-(j+1)d\,h\,v^{j+1}+O(v^{j+2}).
\]
The first \(p\) vectors \((U_a-1)^j F_R^+\), \(0\le j<p\), have distinct initial orders \(j\), with leading coefficient \((-d)^j j! F_R^+(0)\). All higher powers belong to \((v^p)\). Writing \(k=W/pW\), one obtains an isomorphism of filtered \(k\)-vector spaces
\[
 k[t]/(t^p)\ \longrightarrow\ k[v]/(v^p),\qquad
 C(t)\longmapsto C(U_a-1)F_R^+ .
\]
It recovers \(P\bmod(p,t^p)\) recursively from \(f_{E,jr}\) for \(0\le j<p\). If \(P\in t^h W[[t]]\) with \(h\le p\), all the corresponding lower original angular coefficients vanish modulo \(p\). The index \(j=2\) is the unit test on the original quadratic specialization. The higher indices supply tests for higher order of the same signed series; the factor \(j+1\) accounts for the first failure of this triangular calculation. Nonvanishing of the native quadratic coefficient at infinitely many study primes remains open.
