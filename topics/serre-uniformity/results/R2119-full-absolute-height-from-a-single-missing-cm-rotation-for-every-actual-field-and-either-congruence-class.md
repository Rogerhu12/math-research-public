# Full absolute height from a single missing CM rotation, for every actual field and either congruence class

**Proved.** Let $J=j(E)$ for a non-CM elliptic curve over $\mathbf Q$ with actual exceptional prime $p>37$. Use the following systems with precisely their original markings.

* For $p\equiv3\bmod4$ take [the Gross family](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) of level $p^2$, or separately its level $4p^2$ family when $p\equiv3\bmod8$. The allowed orders are all divisors of $p+1$ except four.
* For $p\equiv1\bmod4$ take [the three-pairing family](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md) of level $9p^2$. Every divisor of $p+1$ is allowed.

If **any** allowed order is absent from the indicated actual marked support, then the full logarithmic height satisfies
$$
                      h(J)\ll_\epsilon p^{1+\epsilon}.               \tag{1}
$$
Here $h(a/b)=\log\max(|a|,b)$ in lowest terms. This includes integral invariants. The large-prime threshold is ineffective. As usual one can absorb the fixed smaller primes by finiteness of rational points on the nonsplit normalizer curve, or use the argument below with the principal ideal alone for each fixed prime.

In particular for **every** actual quotient field $K$ of class number one and sufficiently large $p$, **all** allowed orders occur on **each** of these systems, at every embedding. Indeed [R2065, (11)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $1+h(J)\gg p^{4/3}$ for these nine fields, even without integrality. The full-height assertion (1) has no restriction on $K$.

## 1. Torsion on the CM quotient

Write $w=p,2p,3p$ respectively and $N=w^2$. Let $A$ be the optimal quotient of $J_0(N)$ at the indicated rational orbit, so that its quotient kernel is connected. The orbit assertions are proved in the two linked theorems. For any field $F$ of degree at most a fixed power of $p$, every torsion point in $A(F)$ has order at most a fixed power of $p$, uniformly including the dimension of $A$.

Indeed let $k$ be the inducing field and $\rho$ one inducing character. For each rational prime $\ell$, the rational Tate module restricted to $G_k$, after scalar extension, is the sum of the $\ell$-adic avatars of the inducing characters and their conjugates over the coefficient embeddings. This standard CM description also follows from the matching Euler polynomials of the induced representations and the theta series at primes away from $N\ell$, Chebotarev, Brauer–Nesbitt and semisimplicity for the abelian variety (G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, 1983).

For $u\in\widehat{\mathbf Z}^{\times}$ with $u\equiv1\bmod N$ take its scalar finite idele in $k$, with infinite component one. Under reciprocity its action on the $\ell$-adic module is multiplication by $u_\ell^{-1}$ in the arithmetic convention. Indeed the finite character factors are trivial since the conductors divide $N\mathcal O_k$, and either infinity type has the same algebraic correction on a rational scalar. The inverse convention gives the same subgroup. Since this is a scalar identity on the rational Tate module it holds on its actual integral lattice. These actions hold simultaneously for a single lift of the abelian reciprocity element, since the restricted representations are abelian.

For a torsion point of order $b$, its orbit over $k$ therefore has size at least $\varphi(b)/\varphi(N)$, by reducing this open subgroup modulo $b$. It has size at most $[Fk:k]\le[F:\mathbf Q]$. The elementary bound $\varphi(b)\gg\sqrt b$ proves the assertion. In particular no isogeny degree of a splitting of $A$ into elliptic curves enters the argument.

## 2. The simultaneous path

Use the projective marking at $p$, together with the binary or three-pairing factor as appropriate. We may lift the latter markings to full projective ones. On that cover varying all bases by deck transformations and applying the two cyclic steps gives maps to $X_0(N)$ as in [the leading-functional argument, §1](R2119-a-full-rotation-difference-set-for-each-individual-principal-or-steinberg-form-at-one-original-pole.md). More explicitly take the quotient by one of the marked cyclic directions of order $w$, and on the quotient mark the cyclic $w^2$-kernel determined by the reverse edge and the other direction. This construction is defined over the field of the marking. Its pullbacks at our orbit give precisely the finite types used in the denominator arguments, including the binary sign at two and the standard representation of the pairing $S_3$ at three. The latter already factors through the Klein quotient. One can equivalently use the sum over the bounded low-level kernel when lifting a point. At our orbit such a sum multiplies the differential by the kernel order.

Choose a complex embedding, an actual marked point $x$, a cusp $c$ on its component and a path from $c$ to $x$. Write $T$ for the actual nonsplit torus, $n=p+1$, and $A_m$ for the sum of its projectors of exact order $m$ acting only at $p$. The coefficients of $nA_m$ in the deck algebra are rational integers bounded by $n$. It is invariant under inversion. For every deck translate of the cyclic map, push forward the chain $nA_m\{c,x\}$ and project its endpoint divisor to $A$. The result is torsion if $m$ is missing. Here are the details.

The centered point in the definitions of support subtracts the average of the fibre on its geometric component. The average over the component group of deck changes of the *difference* $[x]-[c]$ maps to zero in the rational Mordell–Weil tensor: the component quotient is the $j$-line, of genus zero. Equivalently take the fibre divisor counting stabilizers. The differences between cusps on a component are torsion by Manin–Drinfeld on a principal-level cover. Thus the same projection can use $[x]-[c]$ after tensoring with $\mathbf Q$. The order projector commutes with averaging over the component-preserving normal subgroup. Each translated cyclic map to $A$ kills the complement of this full Hecke isotypic component up to isogeny, by the pullback description. Its composite with the order projector therefore kills the centered point in the tensor by missing support, which holds for all conjugate forms. This proves the torsion assertion, also when applying a deck transformation moves the path to a different component. The argument takes place on degree-zero divisors component by component.

All those divisors after the integral operations are defined over a common field of polynomial degree. Indeed one can take the full $w$-torsion field and the cyclotomic field of the cusps, of degrees bounded by a fixed power of $w$. Consequently each resulting point is killed by some $b\le p^{C_1}$ by §1. It suffices to choose $b$ separately for each deck translate. Its product with the chain now gives a period on $A$: the path under the Abel map and quotient, added with the given integral coefficients and multiplied by $b$, closes since the endpoint difference is zero. Thus its integrals against **all** conjugate newform differentials are the evaluations on one integral cycle of $A$. This is where taking an optimal quotient and using simultaneous conjugate periods matters.

## 3. A large complex height makes all these integrals zero

Put $z=\exp(2\pi i\tau/w)$ in coordinates adapted to a cusp and use a reduced $\tau$ for the given elliptic curve. Choose $c$ at infinity in these coordinates with the actual marking and use the radial path to $z$. In the range $\log^+|J|>p^{1+\epsilon}$, the cusp expansion of $j$ gives
$$
                      t=-\log |z|\gg p^\epsilon .
$$
Every deck translate of every pulled-back differential has expansion $\sum_{j\ge1} c_j z^{j-1}dz$ with
$$
                             |c_j|\ll p^{C_2}j .                    \tag{2}
$$
For clarity the cyclic steps on the upper half-plane are real positive-determinant fractional linear maps, so the hyperbolic differential norm is bounded by $\sup_{\tau'}2\pi\Im\tau'|f^\sigma(\tau')|$. This supremum is polynomial in $N$. In fact reduce $\tau'$ to a standard fundamental region and use the slashed coset theta formula in [the simultaneous period bound, §§1–2](R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle.md), with ideals of polynomial norm. The lattice points lie in $\mathfrak a/(M\sqrt{-D})$, so distinct points have distance at least $1/(M\sqrt D)$ in that notation. The Gaussian with exponent $-2\pi y|\beta|^2/a$ on nonzero points absorbs the factor $y$ and leaves a polynomial bound for $y\ge\sqrt3/2$, by summing in annuli. All scalar factors, number of classes and Weil coefficients are polynomial there. In the variable $\tau/w$ take the Fourier coefficient at imaginary part $1/j$ to get (2). This bound holds even at indices divisible by $p$.

Integrating (2) from zero and summing the deck terms, including $bn$, bounds every simultaneous period in §2 by $p^{C_3}e^{-t}$. The cited period bound (1) with tolerance below $\epsilon/4$ at level $N$ makes this impossible for sufficiently large $p$ unless all are zero. Divide out the integer factors. It follows that the path integral vanishes on the image under $A_m$ of **every** vector in the span of the translated cyclic newvector, on each conjugate form. We can now take complex linear combinations, including additive Fourier projectors and ordinary ideal-class inversion, without any torsion or denominator cost.

## 4. No lower bound at a single additive index is needed

Use [the missing Gross rotation argument, §§1–4](R2119-a-missing-gross-rotation-bounds-the-whole-denominator-almost-linearly-in-the-level.md) or [the three-pairing proof, §3](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md) as appropriate. We recall the precise data. At $p$ write $E_i$ for the additive unipotent index projector. There are nonzero cyclotomic integers
$$
                 Z_i=pn\,\operatorname{tr}(E_i A_m),\quad
                 i\in\mathbf F_p^\times,
$$
which are conjugates indexed by all embeddings of $\mathbf Q(\zeta_p)$, with $|Z_i|\le pn$ and $1\le|\operatorname{Norm}Z_1|$. In coordinates at this cusp the labels may all be multiplied by one nonzero $r\bmod p$ since $T$ acts transitively on the projective lines. In particular this uses one fixed $r$ for all the following $a$.

The two cited arguments exhibit distinct norms $a$ of primitive ideals in $[\sqrt p/10,\sqrt p/5]$ prime to the required small primes, with $\sum a\gg_\eta p^{1-\eta}$ for any fixed $\eta>0$. For each such $a$, project the cyclic newvector first onto the index $a$ at $p$ and also at three in the three-pairing case, then apply $A_m$. Take the ordinary ideal-class Fourier combination of the conjugate forms isolating the chosen ideal $\mathfrak a$ of norm $a$. The resulting expansion through indices $j<4a$ has the **single** term
$$
                \rho(\mathfrak a)\frac{Z_{ra}}{pn} z^{a-1}dz ,
                   \qquad |\rho(\mathfrak a)|=\sqrt a .
$$
Indeed the normalized coefficient rows at indices prime to $w$ are common to all forms, and the Fourier combination kills every ideal outside the chosen class. In that class any other ideal of norm below $4a$ would be a rational multiple of the primitive one by the nonreal generator bound. Indices removed by the low-level type vanish, and $4a<p$. These are the finite-type and norm facts of the cited proofs. The remaining coefficients are bounded by (2) with an enlarged exponent since all the operators have polynomial coefficient mass.

This differential has integral zero along the path by §3. Dividing the integrated identity by $z^a$ gives
$$
                         |Z_{ra}|\ll p^{C_4}e^{-3at}.
$$
Multiply over the **distinct** indices $ra$, using the trivial bound on all other conjugates. The nonzero integral norm gives $3t\sum a\ll p\log(2p)$. Taking $\eta<\epsilon/2$ contradicts $t\gg p^\epsilon$. Thus $\log^+|J|\ll_\epsilon p^{1+\epsilon}$. For a fixed smaller $p$ one can simply use $a=1$ and the same nonzero leading trace, since the period lower bound is strictly positive at that level and all constants may depend on that prime.

Finally $h(J)=\log^+|J|+\log\operatorname{den}J$, and the cited denominator theorems already bound the second term by $O_\epsilon(p^{1+\epsilon})$. This proves (1) and the class-number-one consequence.
