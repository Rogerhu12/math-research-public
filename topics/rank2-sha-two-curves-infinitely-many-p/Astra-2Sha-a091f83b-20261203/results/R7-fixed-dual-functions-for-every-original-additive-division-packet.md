# R7 — A fixed algebraic Fourier transform of the full marked divisor on every inert division grid

Let $E=E_1$ with $dz=\omega=dx/(2y)$ and $\Lambda=\beta\mathbf Z[i]$ as in [the fixed marked unit](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). Take $f=(d\log R_*)/\omega$. There is a finite list of rational functions on the *fixed* curve $E$ whose algebraic evaluations give every nontrivial finite additive Fourier packet of $f$, at every sufficiently large inert prime and every division level. The first nonzero coefficient at $O$ of each dual function determines the exact individual packet valuation. The needed multiplicative logarithmic moments still involve cancellation between many such values.

## Dual marked divisor and fixed function

Choose a rational integer $M$ annihilating every zero and pole of $R_*$. For $T\in E[M]$ let $r_T=\operatorname{res}_T(f\,dz)$, setting it to zero outside the support. Then $r_O=0,\ \sum_T r_T=0$, and $r_{-T}=-r_T$. The last equality follows from $R_*(-P)=R_*(P)^{-1}$. At least one $r_T$ is nonzero: the nonempty marked 137 orbit is not affected by either 219 factor. Write $T=\beta(x_T+iy_T)$ with $x_T,y_T\in M^{-1}\mathbf Z/\mathbf Z$. Define, for $s=s_1+is_2\bmod M$,
$
 R^\vee(s)=\sum_{T\in E[M]}r_T
                  \exp(-2\pi i(s_1x_T+s_2y_T)).
$
This is a finite algebraic transform. Its coefficients are odd under $s\mapsto-s$, with $R^\vee(0)=0$ and $\sum_{s\bmod M}R^\vee(s)=M^2r_O=0$. Finite Fourier inversion shows some coefficient is nonzero. For $c\in(\mathbf Z/M)^\times$ put
$
 H_c(Z)=\frac1{iM}\sum_{s\bmod M}R^\vee(cs)\,
                E_1^*(Z+\beta s/M;\Lambda),\qquad Z\in\mathbf C/\Lambda.
 \tag{1}
$
Here the completed square-lattice zeta function is $E_1^*(Z;\Lambda)=\zeta_\Lambda(Z)-\pi\overline Z/\beta^2$. The sum of the coefficients is zero, so $H_c$ is meromorphic and elliptic, with simple poles at the points $-\beta s/M$ whose coefficients are nonzero. It is even and regular at $O$. The value $E_1^*(S;\Lambda)$ at any nonzero $M$-torsion point is algebraic in the invariant frame. For a direct proof take a lift $S$ and any $h\equiv1\bmod M$, $h>1$. The zeta multiplication formula
$\zeta(hZ)-h\zeta(Z)$ is a rational function in $\wp_\Lambda,\wp_\Lambda'$ over the field of the model: it is elliptic and follows also by iterating the zeta addition law (or differentiating the division function). The completed expression has the identical rational difference since $h$ is an integer. Evaluate at $S$, where $hS=S$ as a point of the torus, to get $(1-h)E_1^*(S)$. All poles in this identity are away from $S$. Then the completed zeta addition law gives algebraic coefficients for $H_c$, since the term involving $E_1^*(Z)$ cancels. Thus (1) defines an actual rational function on $E$ over a fixed number field, nonzero for each $c$.

## Exact finite transform

For a positive integer $m$ coprime to $M$, label additive frequencies by $\ell=\ell_1+i\ell_2\bmod m$. Put
$
 B_m(\ell)=m^{-2}\sum_{j_1,j_2\bmod m}
     f\bigl(\beta(j_1+ij_2)/m\bigr)
     \exp\!\left(-2\pi i(\ell_1j_1+\ell_2j_2)/m\right).
$
Let $u_m M\equiv1\bmod m$, $c=m\bmod M$. For every $\ell\ne0\bmod m$ one has the equality of algebraic numbers
$
                 m B_m(\ell)=H_c\bigl(\beta u_m\ell/m\bigr).                \tag{2}
$
For $\ell=0$ the equality is instead $B_m(0)=\langle f\rangle+m^{-1}H_c(O)$, with $\langle f\rangle=\int_{[0,1]^2} f(\beta(x+iy))\,dx\,dy$. Simple poles are integrable for this area integral.

Here is the proof with the summation specified. On the unit square torus let $F(w)=f(\beta w)$. In the sense of distributions
$
 \partial_{\bar w}F=(\pi/\beta)\sum_T r_T\delta_{T/\beta}.
$
Indeed $\partial_{\bar w}(1/w)=\pi\delta_0$. On the mode $\exp(2\pi i(l_1x+l_2y))$, $\partial_{\bar w}$ acts by $\pi i l$, $l=l_1+i l_2$. Hence the continuous $l$-coefficient of $F$ is $R^\vee(l)/(i\beta l)$ for $l\ne0$. For $\epsilon>0$ multiply Fourier coefficients by $\exp(-\epsilon |l|^2)$. The resulting Gaussian convolution tends to $F$ at every one of the finitely many $m$-division points: the grid is disjoint from the poles since $(m,M)=1$ and $r_O=0$. Discrete orthogonality now identifies the nonzero-frequency packet with
$
 \lim_{\epsilon\downarrow0}
 \frac1{i\beta}\sum_{j\in\mathbf Z[i]}
  \frac{R^\vee(\ell+mj)}{\ell+mj}e^{-\epsilon|\ell+mj|^2}.
 \tag{3}
$
For zero frequency add $\langle f\rangle$ and omit $l=0$.

Write $j=j_0+Mh$, $j_0\bmod M$. Within that class take $a=(\ell/m+j_0)/M$. The normalized heat sums satisfy
$
 \lim_{\delta\downarrow0}\sum_{h\in\mathbf Z[i]}
            \frac{e^{-\delta|h+a|^2}}{h+a}
    = E_1^*(a;\mathbf Z[i])=\beta E_1^*(\beta a;\Lambda)
$
off the lattice. To verify the limit, the $\partial_{\bar a}$ derivative of the sum on the torus is $\pi\delta_0-\delta\sum_h e^{-\delta|h+a|^2}$. By the Gaussian Fourier formula the second term converges to $\pi$ with all derivatives, with exponentially decaying error coefficients at all nonzero modes. The difference from the stated completed zeta has mean zero by oddness; dividing these nonzero error coefficients by $\pi i l$ shows that the difference tends uniformly to zero off the pole (indeed its difference after subtracting principal parts is smooth). If $\ell=0$, the only omitted singular class has coefficient $R^\vee(0)=0$.

Set $s=j_0+((1-Mu_m)/m)\ell\bmod M$. Then $ms\equiv mj_0+\ell\bmod M$ and $a\equiv u_m\ell/m+s/M$ on the unit torus. Extracting $1/(mM)$ from (3) gives exactly (2) with the displayed $i,M,\beta$ factors. In particular no infinite Fourier period enters this identity.

Under any complex embedding the finite grid can instead be labeled by the Weil pairing, since the dot product on the square grid differs from the alternating pairing by an invertible quarter-turn. At an inert prime, a primitive generator of the Cartier-dual Tate module identifies $\mathcal O/p^n$ with the character group of $E[p^n]$. Under the principal polarization this is a choice of generator and Gaussian transpose acting on the same Weil-pairing labels. These are finite $\mathcal O/p^n$-module identifications, up to Gaussian conjugation. In particular unit labels give precisely the points of exact order $p^n$ on the right of (2), and automorphisms preserve their orders. Thus with $m=p^n$, (2) computes the actual mass $\mu_f(1_{a+p^n\mathcal O})$ for the Schneider–Teitelbaum distribution of the unaveraged $f$, after that finite relabeling. For the original Mellin moments the unit test is invariant under the tame scalars, so using the unaveraged $f$ retains the same moment.

## Exact denominator, uniformly in level

The central vanishing of both original curves gives $f(O)=0$ by the fixed-unit formula, or its weight-one continuation. The norm identity $\operatorname{Norm}_{[-p]}R_*=R_*$ gives $\sum_{t\in E[p]} f(P+t)=-p f([-p]P)$ on differentiating in the invariant frame. Iterating and evaluating at $O$ gives $B_{p^n}(0)=0$. For fixed $p$ each $c=p^n\bmod M$ recurs for infinitely many $n$, whence the zero-frequency identity yields
$
                         \langle f\rangle=H_c(O)=0
$
for every $c$ so attained. Put $\nu_c=\operatorname{ord}_O H_c$, an even positive integer. The finitely many $H_c$ have integral formal expansions and unit coefficients in degree $\nu_c$ outside a single finite set of rational primes (all conjugate places included). At a good supersingular $p$, a point of exact order $p^n$ has parameter valuation $1/((p^2-1)p^{2(n-1)})$, as follows at level one from a strict Lubin–Tate coordinate and at succeeding levels from its division polynomial. All higher integral terms of $H_c$ have strictly larger valuation. Therefore at each such $p$, all $n\ge1$, and each primitive label $a$, one has
$
 v_p\bigl(\mu_f(1_{a+p^n\mathcal O})\bigr)
        =-n+\frac{\nu_{p^n\bmod M}}{(p^2-1)p^{2(n-1)}}.                    \tag{4}
$
This proves nonvanishing of *every individual primitive packet* and gives its exact denominator. The same argument with the actual order of the point applies to a nonzero imprimitive frequency in (2).

There is also a uniform absolute Weil-height bound $h(m B_m(\ell))=O_{R_*}(1)$, independent of $m$ and $\ell\ne0$. Indeed the right side of (2) is one of finitely many fixed rational functions at a torsion point where it is regular. For clarity such values have bounded height: the usual $x$-height of torsion is bounded, by the height comparison with the canonical height on the fixed elliptic curve. The defining Weierstrass equation bounds the $y$-height as well. Evaluating any one of the fixed rational functions in the coordinates gives the height bound away from its finitely many exceptional points; these are handled directly. Thus the identity strengthens an averaged complex bound and the local trace denominator at once.

For the needed arithmetic evaluation, the weights remain powers of the *multiplicative* principal-unit logarithm on the unit labels, and a locally analytic distribution also has local derivative moments. The nonzero values in (2) and the equality of their valuations in (4) do not prevent their sums with those weights from vanishing. In particular the original second and third coefficients of the single norm-compatible $R_*$ have not been shown jointly nonzero for infinitely many $p$.
