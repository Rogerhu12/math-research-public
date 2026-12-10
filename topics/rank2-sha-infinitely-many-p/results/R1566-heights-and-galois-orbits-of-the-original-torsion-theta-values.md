# R1566 — Projective heights and Galois orbits of the original primitive theta quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md)。以下保留全部证明正文。

# Heights of the primitive torsion values of the original theta quotient

Let $K=\mathbf Q(\sqrt{-3})$, let $p$ be an admitted good inert prime, and put $r=p+1$. Use the two sections $C,B$ of $L=\mathcal O(90[O])$ on $E_1:y^2=x^3+1$ in [the finite Weil trace](../notes/2026-12-10-the-first-positive-smith-layer-as-a-finite-weil-trace-of-the-original-degree-ninety-sections.md). Thus $B=(\sigma/w)^{90}$ and $C=-27P(w^6)B/64$ in their common frame, with $w=x^{-1/2}$ and the original degree-fourteen polynomial in reciprocal form. All old markings and both seven cutoffs are as in that source. Write $F=D_C/D_B$ for the quotient of their unnormalized integral angular coordinates. Its constant term is zero and $D_B(0)=r$ is a unit. Write $\lambda_p=\operatorname{ord}_Y(\bar F)=\lambda(\mathscr L_{225})/2$, with the signed normalization of [the integral Rubin comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md).

For $\alpha$ of exact order $p^{2h-1}$, $h\ge1$, the value $F(\alpha-1)$ is algebraic and belongs to $K(\alpha)$. With absolute logarithmic height and any fixed $\eta>0$ we prove
$$
 h_{\rm abs}(F(\alpha-1))
 \ \le\ \tfrac12\log(p^{h-1})+\tfrac34\log(p+1)
             +\eta\log(p^h)+O_{\eta,C,B}(1).                    \tag{1}
$$
In particular for sufficiently large $p$ such that the primitive first layer is nonzero,
$$
               \lambda_p\le (\tfrac34+\eta)(p-1).                \tag{2}
$$
The proof estimates the projective pair formed by the original numerator and reference together. It uses the norm character of the stabilizer, including its action on the fiber.

## Fiber coordinates and all finite places

Set $N=p^h$, $l=p^{h-1}$ and $g=(1+p\sqrt{-3})/(1-p\sqrt{-3})$. On the original primitive orbit let $P$ be a generator of $E_1[N]$ as an $\mathcal O_K/N$-module. For $S=C,B$ write
$$
 U_S(P)=\sum_{\epsilon\in\mu_r}\rho(\epsilon)S(P),\qquad
 A_S(\alpha,P)=\sum_{i=0}^{l-1}\alpha^{-i}
                  (\rho(g)^i U_S)(P).                           \tag{3}
$$
Choose the norm class of $P$ so that the action of $\rho(g)^l$ on its fiber is $\alpha^l$. By (4)–(5) of [the signed finite flat spectrum](../notes/2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md), these norm classes correspond bijectively to the primitive $N$-th roots. Each has $r l$ points and is a single norm-one orbit. The same source gives $F(\alpha-1)=A_C(\alpha,P)/A_B(\alpha,P)$, with nonzero denominator. Replacing $P$ within its orbit changes the fiber and the common scalar, preserving this projective point. The degree-360 description using $2z$ gives the identical quotient after the invertible change of displacement $[2]$.

On this finite group each $\rho(u)$ in (3) can be evaluated over $K$ using a scalar $a/b\in K$ of norm one with $a,b\in\mathcal O_K$ prime to $p$ and $a/b\equiv u\bmod N^2$. Such scalars exist by Hilbert 90 in the unramified local quadratic extension followed by approximation of the numerator of $a/\bar a$. The integral formal action factors on the torsion fibers through this precision by the marked stabilizer formula in the signed spectrum. At a point $P=[b]P'$ use the rigidified isomorphism between $[b]^*L$ and $[a]^*L$ at $P'$. These line bundles are isomorphic because $Na=Nb$ and the kernel-sum correction in pullback of $90[O]$ vanishes: the sum of a finite subgroup is at most two-torsion. Rigidification makes the isomorphism unique. This is the finite angular action in the common frame; a lift only modulo $N$ would in general leave a nontrivial multiplier. For $\gamma\in G_K$ the CM action on $P$ is multiplication by a unit modulo $N$, with norm the cyclotomic action modulo $N$ by the Weil pairing. If $\gamma$ fixes $\alpha$, it preserves the indicated norm class. Thus the algebraic projective point (3) is fixed by $G_{K(\alpha)}$. This proves the claimed descent and identifies its conjugates over $K$ with the values at all primitive $\alpha$.

We use the rigid fiber at $O$ with norm one. At an infinite place give $L$ the constant-curvature metric with this rigidification. Its curvature pulls back by $[a]$ by the factor $Na$, so the rigidified equal-degree isomorphism is an isometry. At finite places one may first make a fixed finite extension on which $E_1$ has everywhere good reduction. This is possible by potential good reduction at the finitely many bad primes. On the good models take the extension of $L$ rigidified by the inverse of its fiber along the zero section. An isomorphism of the indicated rigidified line bundles on the generic fiber is integral: the divisor of its rational extension is vertical, each special fiber is irreducible, and restriction at the zero section removes that whole vertical divisor. This also applies to the isomorphism $[N]^*L\simeq L^{N^2}$. The resulting finite-place model norms therefore make all the transports used here isometries, including at primes of the degrees of $[a]$ and $[b]$.

Take a vector $e(P)$ in the fiber with $e(P)^{N^2}$ corresponding to $1$ in $L_{[N]P}=L_O$. It is defined after a finite extension, has norm one at every place, and its possible choices differ by roots of unity. Both $A_S/e(P)$ have finite-place norm at most $M_v$, with $\sum_{v\nmid\infty} n_v\log^+M_v=O_{C,B}(1)$ for normalized local weights. Indeed the two fixed sections extend integrally after clearing one fixed integer, and the sums of unit-root multiples in (3) then have this bound by ultrametricity. The elementary bound at infinity is $rl\max_S\|S\|_\infty$. Already these facts give $h_{\rm abs}(F(\alpha-1))\le\log(rl)+O(1)$ for every $h$. They do not require a lower bound for $A_B$ at an individual place.

## Correlations of the tame sum on the complex grid

We give the argument at either infinite embedding. Write the period lattice in units of a period as $\Lambda=\mathcal O_K$ and use the alternating form $[x,y]$ of covolume one on this lattice. Put $d=90$. The space of complex functions on the $N$-grid with values in the fibers of $L$ is a Hilbert space of dimension $N^2$, with squared norm $N^{-2}\sum_P\|v(P)\|^2$. For a fixed smooth section $S$ put $v=S|_{E_1[N]}$. The estimates below are uniform in $p,h$ for each of our two sections.

For $s\in\Lambda/N^2\Lambda$ let $W_s$ translate by $s/N$, with parallel transport back along the straight path. For example in a unitary frame a section has law $f(z+\ell)=e^{\pi i d[\ell,z]} f(z)$, and the operator is $e^{\pi i d[s/N,z]}f(z+s/N)$. The even degree removes the lattice semicharacter in this choice of frame. Changing the representative of $s$ changes the operator at most by a constant unit scalar. Their commutator pairing is $e^{\pm2\pi i d[s,t]/N^2}$ and is perfect since $p\nmid d$. Conjugating by a $W_t$ shows that $\operatorname{Tr} W_s=0$ unless $s=0$. Consequently these $N^4$ matrices are an orthogonal basis of the endomorphism algebra for the Hilbert–Schmidt form, with squared norm $N^2$.

Write $R_\epsilon=\rho(\epsilon)$ on this Hilbert space. It is unitary and conjugates $W_s$ to $W_{\epsilon s}$ or $W_{\epsilon^{-1}s}$ according to the action convention, up to a scalar of absolute value one. Indeed for the lift $a/b$ above, lift the path by choosing $b^{-1}s\bmod N^2$, and apply $[a]$. The two endpoint transports agree because the rigidified holomorphic isometry preserves the Chern connection. Changing the lifted path by $N$ periods preserves its grid operator projectively by the displayed unitary formula. This verifies covariance for the physical action without specifying a different lift of the finite Weil representation.

Put $a_s=\langle v,W_s v\rangle$. If $s=s_0+N m$ with $s_0$ centered modulo $N$, then $|a_s|$ is the absolute value of a discrete Fourier coefficient of the scalar periodic function $\langle S(z),(W_{s_0}S)(z)\rangle$ at symplectic frequency $dm\bmod N$. This follows by inserting the lattice transformation law. These functions have uniformly bounded derivatives of every fixed order since $s_0/N$ ranges over a bounded set. Fourier expansion on the complex torus and summation of each frequency on the grid therefore give, for every fixed $k$,
$$
 |a_s|\ll_{S,k} (1+\operatorname{dist}(dm,N\Lambda))^{-k}.
$$
Here and below a fixed lattice norm may be used: the symplectic identification with the dual lattice has bounded distortion independent of $N$. In particular outside $|\operatorname{cent}(ds\bmod N^2)|\le N^{1+\delta}$ the correlations are $O_{S,k,\delta}(N^{-k\delta})$, after an immaterial change in constants. This uses $|d s_0|=O_d(N)$.

Expanding the rank-one operator $vv^*$ in the orthogonal matrix basis gives
$$
 |\langle v,R_\epsilon v\rangle|^2
       \le N^{-2}\sum_{s\bmod N^2}|a_s a_{\epsilon s}|.             \tag{4}
$$
For the sum over $\epsilon$ we may restrict both centered labels $x=ds$ and $y=d\epsilon s\bmod N^2$ to $|x|,|y|\le N^{1+\delta}$, with negligible total error on taking $k$ large. Their Eisenstein norms satisfy $y\bar y\equiv x\bar x\bmod N^2$. For fixed $x\ne0$ there are $O(1+N^{2\delta})$ possible integer norms of $y$, and each positive norm $m$ has at most $6\tau(m)$ representations. This follows by factorization of ideals of $\mathcal O_K$ and its six units. Since $\tau(m)\ll_\delta m^\delta$ with arbitrarily small positive exponent, the latter cost is $N^{o(1)}$ uniformly. The nonzero labels $x,y$ determine at most one $\epsilon$: after canceling their common $p$-power, reduce their unit parts modulo the inert prime and use injectivity of reduction on $\mu_r$. The zero label contributes $r$ pairs. The number of possible $x$ is $O(N^{2+2\delta})$. It follows from (4) that
$$
 \sum_{\epsilon\in\mu_r}|\langle v,R_\epsilon v\rangle|^2
          \ll_{S,\delta}N^{4\delta+o(1)} .
$$
The true operators $R_\epsilon$ form a representation of the tame group, so their average is an orthogonal projection. Cauchy–Schwarz and the last bound give
$$
 N^{-2}\sum_{P\in E_1[N]}\|U_S(P)\|^2
   =r\sum_{\epsilon\in\mu_r}\langle v,R_\epsilon v\rangle
   \ll_{S,\delta} r^{3/2}N^{2\delta+o(1)} .                         \tag{5}
$$

## Averaging the primitive values and reading the first Smith layer

Fix one primitive $N$-th root $\xi$ and a displacement $P$ in its norm class. There are $l$ possible values of $\alpha$ satisfying $\alpha^l=\xi$; all have exact order $p^{2h-1}$. In an isometric fiber frame, (3) is the discrete Fourier transform of the $l$ values $(\rho(g)^iU_S)(P)$ times fixed unit phases. Parseval gives the sum of their squares over $\alpha$ as $l\sum_i\|U_S([g^i]P)\|^2$. The norm of $U_S$ is constant on each tame orbit. Averaging now over $\xi$ and dividing by the number of primitive $\alpha$ gives exactly $l$ times the mean squared norm of $U_S$ on the primitive grid. That grid has $N^2(1-p^{-2})$ points. By (5) its mean squared norm is $O_{S,\delta}(r^{3/2}N^{2\delta+o(1)})$.

Use the same unit fiber vector for both entries of the projective pair. At an infinite place bound $\log\max (|A_C|,|A_B|)$ by half the logarithm of $|A_C|^2+|A_B|^2$. Concavity after averaging all primitive conjugates gives (1), on using the fixed finite-place bound and taking $\delta$ smaller than $\eta$. This accounts for primes dividing the reference value through projective height, even when its local value is not a unit.

For $h=1$ the field $K(\zeta_p)$ has a unique prime over $p$ and its local degree there is its full degree. If $F(\zeta_p-1)\ne0$, its $p$-valuation times $\log p$ is at most its absolute height by applying the height to its inverse. If $\lambda_p\ge p-1$, then every term of $F(\zeta_p-1)$ has valuation at least one. For large $p$ this contradicts (1) with any $\eta<1/4$. Hence $\lambda_p<p-1$, and its first unit coefficient is uniquely dominant, giving valuation exactly $\lambda_p/(p-1)$. This proves (2) after absorbing the fixed constant. If the first layer is zero, $\Phi_p(1+Y)$ divides $F$ by Weierstrass division; (1) at this zero gives no analogous degree estimate.

For the actual residual matrix in (1)–(5) of the finite Weil trace, when $2m+1<p$, the usual primary group is infinite, and $m\le\lambda_p-1$, its residual rank is $\max(0,2m+1-\lambda_p)$. On a nonvanishing first layer (2) gives the explicit lower bound $\max(0,2m+1-(3/4+\eta)(p-1))$ in that range. For $m$ just below $p/2$ this can exclude a loss of all $m$ rows. For smaller $\lambda_p$ the higher coefficients of the original quotient still enter the excess Smith factors. The estimates give neither nonvanishing of the first layer at every prime nor finiteness of the usual primary group when $\lambda_p=2$.
