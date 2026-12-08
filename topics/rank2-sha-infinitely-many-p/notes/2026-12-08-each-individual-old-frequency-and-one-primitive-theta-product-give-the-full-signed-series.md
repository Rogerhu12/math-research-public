# Every nonzero individual old Fourier coefficient recovers the full physical signed series

Fix either of the two ordered tables \(W(x,y)\) for \((225,25)\) and \((-1800,-200)\) in the [finite ray-frequency decomposition](2026-12-08-the-fixed-toric-factor-of-every-ray-frequency-and-the-full-wild-weight-two-shell.md). Let \(f=f_{75}^B\), \(\Omega\), \(H\subset H'\), \(\Gamma\subset\Gamma'\) and \(P_{75}\) have their normalizations in [the single companion projection](2026-12-08-recovering-the-original-signed-series-from-one-fixed-companion-toric-character.md). We use its algebraic model and one complex embedding for the inner products below. Enlarge its fixed field to contain all finite character values. This note identifies the coefficient for each pair of old characters on each individual pair of gcd strata. It also isolates a single product of primitive CM forms at two fixed degeneracy indices.

Let \(\mathscr O=\prod_{\ell\mid M}(\mathcal O_{K,\ell}+j\mathcal O_{K,\ell})\) with its probability additive Haar measure \(dz\), and let \(D\) be its subset of old-unit reduced norm. Thus for \(z=x+jy\) we have \(W(z)=-f(\bar z)\) on \(D\), and \(W=0\) on its complement. The old table is defined on a fixed finite congruence quotient. Integrals may all be computed by counts on a sufficiently deep fixed quotient. Both coordinates in this note are ordered. There is no interchange of the coordinates in forming the finite Fourier coefficient.

## The single stratum as a genuine definite class function

Let \(S\) be the product of two exact gcd strata from the decomposition. Write \(x=a u,\ y=b v\) with generators of the gcd ideals of the shape \(2^h\delta^k5^\ell\), \(\delta=\sqrt{-3}\). The residues of \(u,v\) run independently through the units modulo the two remaining old ideals, with the uniform measures. Given a pair of old finite characters trivial on the global units, put
\[
 h(z)=\mathbf1_S(z)\chi(u)\chi'(v),\qquad
 A_h=\frac{1}{\operatorname{vol}(S)}\int_{\mathscr O}W(z)\overline{h(z)}\,dz .
                                                                    \tag{1}
\]
These are the actual coefficients prior to introducing the restriction to \(p\)-units at the study prime. Throughout suppose \(A_h\ne0\). In the residue notation of the decomposition, left multiplication \(z\mapsto t z\) by old field units sends \((x,y)\mapsto(tx,\bar t y)\). Accordingly
\[
          h(tz)=\chi(t)\chi'(\bar t)h(z)
                        =\Omega_{\rm old}(\bar t)^{-1}h(z).         \tag{2}
\]
Indeed the first multiplier is a character and the coefficient integral against \(W(tz)=\Omega_{\rm old}(\bar t)^{-1}W(z)\) is nonzero. In particular \(h\) is invariant under multiplication by central old rational units. Extend it by zero when necessary to a function on the whole additive order.

Restrict \(-h(z)\) to \(z\in D\) and use the argument \(g=\bar z\) to regard it as a function on \(H\). Taking the quotient by central units makes this well-defined by (2). Average that function on the left over \(\Gamma\), obtaining a function \(u_h\) on \(\Gamma\backslash H\). The corresponding operation on \(h\) averages the changes of variable \(z\mapsto z\epsilon\) by order units. This leaves the wild theta series of \(\mathbf1_D h\) unchanged at every coefficient. For \(\epsilon\in\mu_6\) the slope \(y/x\) is unchanged, and for \(\epsilon=j\) it becomes \(-1/\overline{y/x}\). Thus \(l(y)-l(x)\), both \(p\)-unit restrictions and \(X^{\sigma(x)-\sigma(y)}\) all survive this averaging. Here \(\sigma(x)=\log_p(x/\bar x)/(2\log_p\gamma)\) and \(\gamma\) is the specified anticyclotomic generator. The right character (2) of \(u_h\) is unchanged by a left average.

The full ramified torus at 3 also acts with its required character. For this it is important to use the global \(\delta\) and its components at all old primes. Conjugation by \(\delta\) acts by \((x,y)\mapsto (x,-y)\), so preserves \(h\) by \(\chi'((-1))=1\). It normalizes the group of order units. Thus \(u_h\) is invariant under conjugation by \(\delta_{\rm old}\). On extending from \(\Gamma\backslash H\) to \(\Gamma'\backslash H'\) by left \(\delta_{\rm old}\)-invariance, this implies right invariance under that same element. The required product \(\Omega_{\rm old}(\delta_{\rm old})\) is one: \(\delta\) is principal, the infinity character is trivial, and at every other prime \(\delta\) is an unramified unit. Equation (2) has already specified all unit components, in particular those at 2 and 5. Consequently it fixes the individual eigencharacter on the local uniformizer at 3 as well. These arguments apply to either dyadic row, without interchanging the two characters there.

It follows from \(H'\)-equivariance that \(P_{75}u_h\) lies on the specified full right torus line in the \(\pi_{75}\)-space, hence is proportional to \(f\). At the good places both vectors are spherical and at infinity they have weight zero. At each of \(2,3,5\) local toric multiplicity one gives dimension at most one with the full right character, while \(f\) shows that the dimension is one. Choose a single normal congruence kernel on \(H'\) for the finitely many \(h\)'s. The fixed rational polynomial in good Hecke operators realizing \(P_{75}\) may be chosen on this enlarged finite class space.

## The multiplier with every old norm condition retained

Haar probability on \(H\) is the pushforward of \(\mathbf1_D\,dz/\operatorname{vol}(D)\). Indeed left or right multiplication by a local order unit acts by an additive automorphism of the integral quaternion lattice with determinant a unit; the restriction to \(D\) is invariant. Conjugation \(z\mapsto\bar z\) preserves it. The quotient class space has this same probability law. Since \(f\) is already invariant under the left order units, averaging in the inner product against \(f\) can be omitted. With Hermitian product linear in its first variable, (1) gives
\[
 \langle u_h,f\rangle
    =\frac1{\operatorname{vol}(D)}\int_D h(z)\overline{W(z)}\,dz
    =\frac{\operatorname{vol}(S)}{\operatorname{vol}(D)}\overline{A_h}.
\]
Orthogonal projection to the right eigenspace therefore gives the explicit equality
\[
 P_{75}(A_h u_h)=c_h f,\qquad
 c_h=\frac{\operatorname{vol}(S)|A_h|^2}
              {\int_{\mathscr O}|W(z)|^2\,dz}>0 .                 \tag{3}
\]
This is a fixed nonzero algebraic number. All its defining volumes are rational and all the inner products are finite sums. The conjugations in (1)–(3) are in the fixed complex model, prior to the chosen physical embedding. In particular \(c_h\) is a unit at all sufficiently large study primes. This formula does not require the separate \(h\)'s to be orthogonal after restriction to \(D\). At 5 the reduced norm of two unit coordinates can be a nonunit; the extension of \(W\) by zero is precisely what gives the second equality in the inner-product formula.

Let \(\mathrm{dep}_M\) on an output \(q\)-series keep just the indices prime to \(M\), equivalently apply \(\prod_{\ell\mid M}(1-V_\ell U_\ell)\). Let \({\cal B}_h\) denote the full angular sum with coefficient \(h\), including the individual \(p\)-unit restrictions. Then
\[
 \mathrm{dep}_M{\cal B}_h={\cal B}_{u_h},\qquad
 \lim_{m\to\infty}(-p)^{-m} U^{2m}P_{75}^{\,q}
         \mathrm{dep}_M\big(A_h{\cal B}_h(X;q)\big)
  =-\frac{12}{p}c_h D_p^+(X)\,{\cal N}_{ij}(X-1)\,f_{75}^{[M]} . \tag{4}
\]
The first equality is coefficientwise, since \(n=Nx+Ny=\operatorname{nrd}z\). The second is the single-companion note's general ancestor intertwining, valid for every class function on this finite class set, followed by (3). Its convergence is uniform coefficientwise on every closed subdisk of \(|X-1|<1\). The old output restriction cannot in general be removed for a single basis element. The fixed good Hecke polynomial and \(U_p\) preserve this restriction because their primes are outside \(M\). This also shows that any one nonzero actual frequency on any one pair of old strata suffices. Its two unary forms are cuspidal by the fixed toric-factor theorem.

## Two fixed primitive theta degeneracies

For a primitive ideal character define
\[
 G_\chi(X;q)=\sum_{(\mathfrak a,p\mathfrak f_\chi)=1}
           \chi(\mathfrak a)X^{\sigma(a)}q^{N\mathfrak a},
                         \qquad (a)=\mathfrak a .
\]
The sum is over nonzero integral ideals, and the angular coordinate is independent of the generator. With the previously specified old operators \(P_{\chi,a}\) and \(P_{\chi',b}\) one has
\[
 {\cal B}_h(X;q)=36\,(P_{\chi,a}G_\chi(X;q))\,
                        (P_{\chi',b}G_{\chi'}(X^{-1};q)).          \tag{5}
\]
Every removed old Euler factor has the form \(1-\chi(\mathfrak l)V_{N\mathfrak l}\); each generator of the relevant prime ideals has zero angular logarithm. Expand the two finite operators in (5). Each resulting term, including its constant coefficient and the factor \(36\) when desired, is a product of two individually \(p\)-depleted primitive theta series with fixed dilations \(V_{Nd_1},V_{Nd_2}\). For each such term the preceding descent to the class space still applies after the output restriction. More explicitly its array, without fixed scalars, is the product of the two divisibility conditions \(d_i\mid x_i\), of the two primitive restrictions \((x_i/d_i,\mathfrak f_{\chi_i})=1\), and of \(\chi_1(x/d_1)\chi_2(y/d_2)\) on these domains. Each factor is a function modulo a fixed old modulus, including when an old nonconductor prime divides \(x_i/d_i\). It obeys (2), is invariant under the same \(\delta\)-conjugation, and all \(d_i\) have zero angular logarithm. Hence the \(\Gamma\)-averaged array gives, after \(P_{75}\), a fixed scalar multiple of \(f\). One may compute the multiplier for an array \(k\) including its own scalar by
\[
               \frac{\int_D k(z)\overline{W(z)}\,dz}
                    {\int_D|W(z)|^2\,dz}.                         \tag{6}
\]
Individual multipliers after expanding the two Euler polynomials need not be positive. Their sum, with \(A_h\) and the same generator normalizations throughout, is (3) by linearity. Thus at least one single pair of dilations for this fixed pair of primitive characters has nonzero multiplier. A pair can be selected by the finite old calculation (6), independently of \(p\). The positive result (3) is stronger when keeping the original full Euler operators intact.

On the set of primes allowing the genuine fixed-weight logarithmic realization, differentiating (4) gives the nearly overconvergent finite-slope identity for the ordered difference \(G_\chi H_{\chi'}-H_\chi G_{\chi'}\) with the same old operations: its projected \(U^2=-p\) term is \(24c_h(\log_p\gamma/p)\mathcal N_{ij}'(0)f_{75}^{[M]}\) if the original coefficient \(A_h\) and the full two operators of (5) are retained. A single primitive dilation with nonzero multiplier gives the same formula with its multiplier from (6). The fixed nonzero factors remove cancellations between different old frequencies as an independent obstruction. A proof that a physical derivative is nonzero for infinitely many study primes remains open.
