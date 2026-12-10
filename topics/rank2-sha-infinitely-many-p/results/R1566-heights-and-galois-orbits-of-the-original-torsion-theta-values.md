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


## 补证：The positive first-wild matrix and its exact fixed-conductor correction

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-positive-matrix-of-the-first-wild-layer-and-its-fixed-conductor-correction.md)。以下保留全部证明正文。

# The positive matrix of the first wild layer and its fixed-conductor correction

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Write $\psi$ for its primitive CM ideal character of infinity type $(1,0)$, with the convention $\psi(\bar{\mathfrak a})=\overline{\psi(\mathfrak a)}$. Its conductor is $(90)$, and its modular level is $N=3\cdot90^2$. The conductor computation at $2,3,5$ is in [the original Robert comparison](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). We use the established $L(1,\psi)=0$ and Fricke sign $+1$. Put $A=\sqrt N/(2\pi)$. All sums below use the *same* character $\psi$, including its three old local factors.

For an inert prime $p>5$ prime to the level, put
$$
 G_p=(\mathcal O_K/p^2)^\times/
       \bigl((\mathbf Z/p^2)^\times\,\mu_{p^2-1}\bigr).
$$
Here the second factor denotes the reduction of the Teichmüller units of the unramified quadratic local field. Thus $G_p$ is cyclic of order $p$. For $(\mathfrak a,90p)=1$, write $d_p(\mathfrak a)$ for the image of a generator in $G_p$, written additively after choosing an isomorphism with $\mathbf F_p$. This is independent of the generator since $\mu_6$ lies in the Teichmüller group. Class number one and local reciprocity identify the nontrivial characters of $G_p$ with precisely the pure anticyclotomic characters of order $p$. Each has conductor $(p^2)$ and the root number of $\psi\xi$ is $+1$. This agrees with the conductor and sign formula of Burungale, He, Kobayashi and Ota, §1.1.1, and with the original signed interpolation. [Hecke $L$-values, definite Shimura sets and mod $\ell$ non-vanishing](https://arxiv.org/pdf/2408.13932).

Define, for $j\in G_p$,
$$
 H_j=\sum_{\substack{(\mathfrak a,90p)=1\\d_p(\mathfrak a)=j}}
     \frac{\psi(\mathfrak a)}{N\mathfrak a}
     \exp\!\left(-\frac{N\mathfrak a}{Ap^2}\right),\qquad
 B(x)=\sum_{(\mathfrak a,90)=1}\frac{\psi(\mathfrak a)}{N\mathfrak a}
                        e^{-N\mathfrak a/x}.
$$
There is a positive semidefinite Hermitian matrix, indexed by $u,v\in G_p$,
$$
             M_{uv}=2H_{v-u}+\frac{2}{p}B(A/p^2).                 \tag{1}
$$
Its eigenvalue on constants is zero. Its other $p-1$ eigenvalues are precisely $L(1,\psi\xi)$ for the nontrivial $\xi\in\widehat G_p$. Consequently the whole first primitive layer is zero if and only if the single real number $H_0$ satisfies
$$
     H_0=-p^{-1}B(A/p^2)
         =-p^{-1}e^{-p^2/A}\bigl(1+O_E(e^{-p^2/A})\bigr).          \tag{2}
$$
In that case *every* $H_j$ is equal to this same negative number for large $p$. In particular a nonnegative $H_0$ at any sufficiently large $p$ certifies survival of the first primitive layer without testing all $p-1$ characters. At a surviving prime the projective-height bound for the original degree-ninety sections gives $\lambda(\mathscr L_{225})/2\le(3/4+\epsilon)(p-1)$ for sufficiently large $p$. [Heights of the primitive torsion values of the original theta quotient](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md).

## Fourier calculation and the exact error

If $f=\sum_{n\ge1}a_nq^n$ is the normalized weight-two newform of a self-dual character under consideration, put $A_f=\sqrt{N_f}/(2\pi)$ and $B_f(x)=\sum_{n\ge1}(a_n/n)e^{-n/x}$. With sign $+1$, the Fricke identity and integration on the positive imaginary axis give
$$
              B_f(x)+B_f(A_f^2/x)=L(1,f).
$$
Indeed $B_f(x)$ is the integral $2\pi\int_{1/(2\pi x)}^\infty f(iy)\,dy$. Substituting $y\mapsto1/(N_fy)$ in the part of the full integral below $1/(2\pi x)$ gives the other term. For $f=f_\psi$ this gives $B(A)=0$ and $B(Ap^2)=-B(A/p^2)$. For $\psi\xi$ with $\xi\ne1$, conductors are coprime away from the three old places and $\psi$ is unramified at $p$. The exact modular level is $Np^4$, hence $A_f=Ap^2$. We obtain
$$
            2\sum_{j\in G_p}\xi(j)H_j=L(1,\psi\xi).               \tag{3}
$$
For the trivial character the conductor drops. Removing multiples of the unique ideal $(p)$, whose norm is $p^2$ and whose $\psi$-value is $-p$, gives instead
$$
       \sum_j H_j=B(Ap^2)+p^{-1}B(A)=-B(A/p^2).                  \tag{4}
$$
Thus (1) has exactly the stated spectrum. Also $\bar H_j=H_{-j}$. Automorphic induction of $\psi\xi$, with its unitary normalization, is cuspidal because the two archimedean weights are distinct. Its central character is trivial because $\xi$ is anticyclotomic and the central character of the initial CM form is trivial. The nonnegativity theorem for the central value of a symplectic cuspidal representation applies, since in degree two trivial central character is exactly the symplectic condition. Therefore (3) is nonnegative for every $\xi$. A positive semidefinite Hermitian matrix with zero trace is zero, and its trace is $2pH_0+2B(A/p^2)$. Finally $a_1=1$ and polynomial growth of $a_n$ give the asymptotic in (2). [Lapid and Rallis, Theorem 1](https://annals.math.princeton.edu/wp-content/uploads/annals-v157-n3-p05.pdf).

## The rational ideals and the transverse contribution

For $\mathfrak a=(z)$ prime to $90p$ the condition $d_p(\mathfrak a)=0$ is exactly
$$
                    (z/\bar z)^{p+1}\equiv1\bmod p^2.             \tag{5}
$$
Indeed $z\mapsto z/\bar z$ gives all norm-one units modulo $p^2$ with kernel the rational units. Its tame and wild factors have orders $p+1$ and $p$. In particular all rational ideals coprime to $90p$ occur in $H_0$. Conversely, among ideals coprime to $90$ the conjugation-fixed ideals are rational, because the sole ramified rational prime divides $90$. Their contribution is
$$
 T_p=\sum_{\substack{m\ge1\\(m,90p)=1}}\frac{\chi_{-3}(m)}m
                      e^{-m^2/(Ap^2)}
     = L^{(30)}(1,\chi_{-3})+O_E(p^{-1}).                         \tag{6}
$$
To see the error, the fixed periodic sequence $\chi_{-3}(m)1_{(m,90)=1}$ has bounded partial sums and mean zero. Partial summation with $(1-e^{-m^2/(Ap^2)})/m$, whose total variation is $O_E(1/p)$ by scaling, removes the cutoff. Deleting the multiples of $p$ from the smoothed sum contributes $O_E(1/p)$ directly. The fixed constant in (6) is positive. If $\mathcal N_p=H_0-T_p$ is the sum over conjugation-nonfixed ideals satisfying (5), then
$$
       \mathcal N_p\ \ge\ -T_p-p^{-1}B(A/p^2),                    \tag{7}
$$
and equality characterizes exact vanishing of the whole first primitive orbit. In particular a sequence with $\liminf (\mathcal N_p+L^{(30)}(1,\chi_{-3}))>0$ supplies a sequence of surviving primes.

The usual fixed-prime nonvanishing theorems allow an exceptional first layer for each $p$. Jia's theorem fixes a finite set of ramification primes, while Theorem 1.1 of Burungale, He, Kobayashi and Ota fixes $p$ before removing finitely many positive-sign characters. At the level used here the local kernel in (5) already has $p+1$ projective directions, one above every direction modulo $p$. Equations (2) and (7) identify the horizontal estimate needed for this family. They leave open strictness of (7) at infinitely many inert primes and the separate usual-primary assertion at a surviving prime. [Jia, Theorem 1](https://doi.org/10.4064/aa241210-23-10).


## 补证：Exact Cayley phases, the fixed old Heisenberg matrix, and a five-eighths height bound

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-cayley-trace-and-the-fixed-old-theta-matrix-of-every-first-layer-norm-orbit.md)。以下保留全部证明正文。

# The Cayley trace and the fixed old theta matrix of every first-layer norm orbit

Use the original $C,B$ on $E_1$, the admitted inert prime $p$ and the unit-norm fiber convention of [the primitive-height calculation](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). We work at one complex embedding. Rescale the lattice to $\Lambda=\mathcal O_K$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, with area $V=\sqrt3/2$ and $\operatorname{Im}\delta>0$. Put $d=90$, $[x,y]=(\bar xy-x\bar y)/\delta$, $n(x)=x\bar x$ and $e_q(t)=\exp(2\pi i t/q)$. Brackets, including their modular reductions, are in the integral basis $1,(-1+\delta)/2$. Subscripts in the exponential always denote the full stated modulus.

For $C$ take the holomorphic section with the complete old polynomial and both seven cutoffs as in the linked paper. Set $v=C|_{E_1[p]}$ and $w=\sum_{\epsilon\in\mu_{p+1}}R_\epsilon v$. We choose the inverse-action convention for the pullback so that $R_u W_s R_u^{-1}=W_{us}$ for the translations below. Inversion permutes the tame indices and changes the sign of the wild labeling if the opposite convention is used. For $c\in\mathbf F_p^\times$, let $w_c$ denote the value of $w$ at any $x/p$ of norm $n(x)=c\bmod p$; its norm is well defined. Its vanishing is precisely vanishing of the corresponding original primitive numerator. All such numerators vanish together by Galois descent.

There are fixed old constants $H_k$ for $k\in\Lambda/2d\Lambda$, independent of $p$. Put $\gamma_p(b)=\exp(-\pi n(b)/(2dVp^2))$. For each $\epsilon\in\mu_{p+1}\setminus\{1\}$ define its actual Cayley lift by
$$
       t_\epsilon=\frac{1+\epsilon}{\delta(1-\epsilon)}
                         \quad\bmod p^2.
$$
It lies in $\mathbf Z/p^2$, its reductions range once over $\mathbf F_p$, and $t_{\epsilon^{-1}}=-t_\epsilon$. The following formula is exact:
$$
\begin{split}
 \|w_c\|^2={}&
    \sum_{\substack{x\in\Lambda/p\Lambda\\n(x)=c}}\|C(x/p)\|^2\\
 &+\sum_{b\in\Lambda}H_{-p^{-1}b}\,\gamma_p(b)
       \sum_{\substack{\epsilon\ne1\\
           (1-\delta^2t_\epsilon^2)n(b)=4d^2c\bmod p}}
        e_{p^2}\left(-\frac{t_\epsilon n(b)}{2d}\right).
                                                               \tag{1}
\end{split}
$$
The old index uses $p^{-1}\bmod 2d$. The innermost sum has at most two terms; opposite nonzero Cayley reductions give conjugate phases. The first sum is strictly positive at every retained prime: by its original division divisor, the zeros of $C$ have order supported at $2,3,5,7$. The second line retains the full phase at modulus $p^2$. Its sign is not specified by positivity of the left hand side.

## The fixed complex matrix and the exact sampling formula

In the unitary constant-curvature frame put
$$
 (W_h f)(z)=e^{\pi i d[h,z]} f(z+h),\qquad
 (G_y f)(z)=e^{-\pi i d[y,z]} f(z+y).
$$
The first is parallel translation of sections for every $h\in\mathbf C$; the second acts on the same holomorphic line when $dy\in\Lambda$. On the finite grid write $W_s$ for $W_{s/p}$, with label $s\bmod p^2$. The transformation law $f(z+\ell)=e^{\pi i d[\ell,z]}f(z)$, the evenness of $d$ and $z\in p^{-1}\Lambda$ show $W_{s+p^2\ell}=W_s$ exactly. Thus pullback through a norm-one ratio $a/\bar a$ agreeing with $u\bmod p^2$ gives the exact covariance above: lift the path by the inverse denominator modulo $p^2$ and use preservation of parallel transport by the rigidified equal-degree isometry. The construction sends the fiber at $O$ by the identity.

With the continuous Hermitian product normalized by probability Haar measure, set
$$
                  H_k=\langle C,G_{k/d}C\rangle .
$$
The translations $G_{k/d}$ only depend on $k\bmod 2d$. Each $H_k$ is real: inversion fixes $C$ and interchanges $G_{k/d}$ with its adjoint. The $H_k/H_0$ are algebraic. Indeed the finite Heisenberg lifts with the indicated half phases are algebraic: a translation by $d$-torsion preserves $L$, and its lift of order dividing $2d$ differs from any algebraic finite-order lift by a $2d$-th root of unity. On the $d$-dimensional space of holomorphic sections this Heisenberg action is irreducible, as seen by diagonalizing one cyclic group and using its transverse group to permute the $d$ character lines. Average the standard Hermitian form in an algebraic basis over the finite group. Its values on algebraic sections are algebraic, and irreducibility makes the invariant $L^2$ form a positive scalar multiple. One may rescale the analytic representation of $C$ by the fixed period normalization; all ratios $H_k/H_0$ are unchanged.

For holomorphic $C,C'$ the parallel translation has the continuous matrix element
$$
        \langle C,W_h C'\rangle=
                 e^{-\pi d|h|^2/(2V)}\langle C,C'\rangle .         \tag{2}
$$
For clarity use the unitary covariant derivatives
$\nabla_x=\partial_x+\pi i d y/V$, $\nabla_y=\partial_y-\pi i d x/V$ in real coordinates $z=x+iy$. Set $D=\nabla_x+i\nabla_y$. Holomorphic sections satisfy $D C=D C'=0$ in this frame. One has $[D,D^*]=4\pi d/V$ and $W_{th}$ is generated by $(\bar h D-hD^*)/2$. Commuting $D$ past $W_{th}$ gives $D W_{th}C'=-(2\pi d/V)t h W_{th}C'$. When differentiating $\langle C,W_{th}C'\rangle$ the term containing $D^*$ on the second entry vanishes by integration by parts. The resulting scalar differential equation gives (2).

Let $a_s=\langle v,W_s v\rangle$ in the discrete probability inner product. Summing the Fourier series of $\langle C(z),W_{s/p} C(z)\rangle$ over the grid gives frequencies $p k$, $k\in\Lambda$. For the multiplier $M_m=e^{2\pi i[m,z]}$ use $M_{-pk}=W_{-pk/d}G_{pk/d}$, and $G$ commutes with all parallel translations. The Weyl product contributes $(-1)^{[k,s]}$. Hence (2) gives an absolutely convergent sum over $b=ds-p^2 k$. For each term we may choose $k\equiv-p^{-2}b\bmod 2d$, so that the representative $s=(b+p^2k)/d$ has even coordinates. Changing to this representative does not change the grid translation; the change in the Weyl sign is compensated by the lattice law for $G$. This gives the exact fixed-matrix formula
$$
           a_s=\sum_{b\equiv ds\bmod p^2}
                         H_{-p^{-1}b}\,\gamma_p(b).                \tag{3}
$$

## Cayley completion and each individual norm

If $1-u$ is invertible modulo $p$, $R_u$ as a fiber permutation fixes exactly the origin, there with scalar one. Thus $\operatorname{Tr}R_u=1$. Use
$W_s W_t=e_{p^2}(-d[s,t]/2)W_{s+t}$. Conjugating $R_u$ by $W_z$, $z=(1-u)^{-1}s$, yields
$$
 \operatorname{Tr}(W_{-s}R_u)
       =e_{p^2}(-d[z,uz]/2)
       =e_{p^2}\left(-\frac d2\,\frac{1+u}{\delta(1-u)}n(s)\right).
                                                                    \tag{4}
$$
The change from $s$ to $-s$ leaves its norm unchanged. Expand $R_u$ in the orthogonal basis $W_s$ of the complete matrix algebra, each of squared Hilbert–Schmidt norm $p^2$. Combining (3) and (4) computes $\langle v,R_u v\rangle$ as $p^{-2}\sum_b H_{-p^{-1}b}\gamma_p(b)e_{p^2}(-t_u n(b)/(2d))$.

For $u=g^j$, $g=(1+p\delta)/(1-p\delta)$, the actual action on the grid is diagonal multiplication by $e_p(2dj\,n(x))$ at $z=x/p$. Indeed the latter diagonal matrix conjugates $W_s$ to $W_{(1+2pj\delta)s}$ by the unitary transformation law; the scalar ambiguity is one at the origin. These Weyl operators span the full matrix algebra. For $\epsilon\ne1$ one has exactly
$$
 t_{\epsilon g^j}=t_\epsilon+
                   p j(\delta^2 t_\epsilon^2-1)\pmod {p^2}.
$$
Finally $\langle v,R_{g^j}w\rangle=(p+1)^{-1}\langle w,R_{g^j}w\rangle$, since $w/(p+1)$ is the orthogonal tame projection of $v$. Take its Fourier coefficient in $j$ with weight $e_p(-2djc)$. The norm-$c$ orbit has $p+1$ elements, all of equal norm in $w$. On multiplying by $p^2$ the diagonal term gives the first line of (1), and (4) on the other $p$ indices gives its second line. This proves the formula. For $c\ne0$ a contributing $b$ is a unit modulo $p$, and the quadratic equation in $t_\epsilon\bmod p$ has at most two roots.

## A stronger common projective height bound at the first layer

For completeness the shortest vectors in the same finite Heisenberg estimate sharpen the first-layer height of the linked source. For either of its fixed sections put
$$
 L_\epsilon=\{(x,y)\in\Lambda^2:y\equiv\epsilon x\bmod p^2\}
$$
and let $D_\epsilon$ be the length of a shortest nonzero vector, with a fixed Euclidean norm on $\mathbf C^2$. One has $D_\epsilon\ll p$ by the lattice volume $O(p^4)$. A complex independent vector has length $\gg p^2/D_\epsilon$, since the nonzero determinant with a shortest vector lies in $p^2\Lambda$. In a complex line the $\mathcal O_K$-lattice is a rank-one ideal; translates contain $O((1+R/D_\epsilon)^2)$ points in a ball of radius $R$. The orthogonal projection to the complementary complex line has separation $\gg p^2/D_\epsilon$ by the same determinant argument. Consequently for $R=p^{1+\delta}$ the number of lattice points is
$$
     \ll (1+R/D_\epsilon)^2(1+RD_\epsilon/p^2)^2 .
$$
Apply the short-label bound and the rank-one Weyl expansion (4) in the linked height source separately to each $\epsilon$. The tails have arbitrarily fast power decay. Taking square roots yields, for every $\eta>0$ by choosing $\delta$ sufficiently small,
$$
          |\langle v,R_\epsilon v\rangle|
                 \ll_\eta p^\eta(p^{-1}+D_\epsilon^{-1}).           \tag{5}
$$

Here the count of short Teichmüller rotations is smaller than the count of all norm-preserving congruences. Let $S(B)$ count the distinct rotations with $D_\epsilon\le B$, where $B$ is less than a sufficiently small constant times $p$. For a shortest label pair its norms are congruent modulo $p^2$ and differ by less than $p^2$, so they are equal as integers. Its coordinates are units at $p$. The fraction $y/x$ is a rational point of the norm-one torus reducing to $\epsilon\bmod p^2$. In lowest terms it is a unit times $a/\bar a$ for an Eisenstein integer $a$ with $|a|\ll B$, with coprime numerator and denominator ideals. This follows by splitting the prime ideals in the reduced fraction into conjugate pairs, using unique factorization. We may retain a fixed one of the six unit factors at the cost of a constant in the count. The crude bounds are $S(B)\ll\min(p,B^2)$.

There is also the bound
$$
            S(B)\ll p^{o(1)}\sqrt p\,\max(1,B^2/p).                \tag{6}
$$
Choose one orientation for each conjugate pair of split primes with norm $\ll B^2$. Retain numerators $a$ whose prime factors all have the chosen orientations. There is an orientation retaining at least $p^{-o(1)}S(B)$ of them: use independent fair choices, and the fact that a number of norm $O(p^2)$ has $o(\log p)$ distinct prime factors, uniformly. For any ordered pair retained, the product ratio remains in lowest terms and has numerator of size $O(B^2)$. A given reduced product ratio has at most $p^{o(1)}$ ordered decompositions, by the divisor bound in $\mathcal O_K$. Every product reduces to one of $p+1$ Teichmüller rotations. For one such rotation, two distinct reduced numerators $a,b$ of size at most $R$ with the same ratio modulo $p^2$ satisfy $a\bar b-\bar a b\in p^2\Lambda\setminus\{0\}$. Apart from the bounded unit ambiguity, distinct directions are therefore separated modulo $\pi$ by $\gg p^2/R^2$. There are $O(1+R^2/p^2)$ possibilities. Taking $R\ll B^2$ and counting all retained pairs proves (6).

For $B\le p^{1/4}$ the bound $S(B)/B\ll p^{1/4}$ is trivial. For $p^{1/4}<B\le\sqrt p$ use (6); for $\sqrt p<B\ll p$ use the smaller of $p/B$ and $p^{o(1)}B/\sqrt p$. Its maximum is $p^{1/4+o(1)}$. The remaining lengths $D_\epsilon\gg p$ contribute $O(1)$ to the sum of their reciprocals. Dyadic summation in (5) gives $\sum_\epsilon|\langle v,R_\epsilon v\rangle|\ll_\eta p^{1/4+\eta}$. Consequently the two genuine unnormalized tame sums satisfy a common squared-mean bound $O_\eta(p^{5/4+\eta})$ on the primitive grid. The same all-place projective pair, descent and Jensen argument as in the linked height source now give
$$
 h_{\rm abs}(F(\zeta_p-1))\le (5/8+\eta)\log p+O_\eta(1),\qquad
 \lambda_p\le(5/8+\eta)(p-1)
                                                                    \tag{7}
$$
for the degree inequality at sufficiently large $p$ with $F(\zeta_p-1)\ne0$. This improves the lower bound on the rank of the true first residual matrix in its anti-diagonal range by replacing $3/4$ with $5/8$.

Formula (1) tests the missing nonvanishing using the fixed old matrix, the positive marked diagonal and the genuine Cayley lifts. A positive uniform lower estimate for one of these orbit values, or another exclusion of exact cancellation at infinitely many primes, is still needed to apply (7) there without the first-layer condition.


## 补证：The true reference normal basis and the integral index of the first anticyclotomic numerator

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-reference-normal-basis-and-the-original-numerator-in-the-first-anticyclotomic-field.md)。以下保留全部证明正文。

# The reference normal basis and the original numerator in the first anticyclotomic field

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and let $p$ be an admitted good inert prime for the curve with coefficient $225$. Put $r=p+1$, $d=90$, and use the two sections $C,B$ of $L=\mathcal O(d[O])$ on $E_1:y^2=x^3+1$ of [the primitive-height calculation](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). They are defined over $K$, are invariant under the six units in the rigidified line, and have $C(O)=0$, $B(O)=1$. Keep the original polynomial and marked spherical sections. Write $F=D_C/D_B$ for the integral coordinate of their tame averages in [the Rubin comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md). Let $D_1/K$ be the first anticyclotomic layer of degree $p$, $k=K_p$, $\mathcal O=\mathcal O_k$ and $D$ the completion of $D_1$. Its valuation $v_D$ gives value one to a uniformizer. We construct two elements $X_B,X_C$ of $D_1$ using the actual sections, including their phases. If $I$ denotes the augmentation ideal of $\mathcal O[\operatorname{Gal}(D/k)]$, then
$$
 \mathcal O[\operatorname{Gal}(D/k)]X_B=\mathfrak m_D,\qquad
 IX_B=\mathfrak m_D\cap\ker\operatorname{Tr}_{D/k}.
 \tag{1}
$$
The relative index of the lattice generated by the conjugates of $X_C$ inside the second lattice measures the value of the original $F$ at a primitive $p$th root exactly.

## The rigid vectors at torsion points

Write the complex lattice in units of a fixed period as $\Lambda=\mathcal O_K$. Use the unitary frame of the symmetric rigidified line in which a section transforms at $z+\ell$ by $\exp(\pi i d[\ell,z])$, where $[\ ,\ ]$ is the integral area form and $\ell\in\Lambda$. The even degree makes the lattice semicharacter trivial. For $x\in\Lambda$ put $P_x=x/p\bmod\Lambda$ and let $e_x$ be the fiber vector with coordinate one above the lift $x/p$. This choice depends on $x\bmod p^2\Lambda$. Fix the algebraic rigidification at $O$. For every $b\in\mathcal O_K\setminus\{0\}$ the rigidified isomorphism $[b]^*L=L^{Nb}$ identifies $e_{bx}$ with $e_x^{Nb}$. In fact the automorphy factors agree since $[b\ell,bz]=Nb[\ell,z]$, and the common normalized constant-curvature metric agrees as well. Equivalently the unitary-frame map on the universal cover also respects the holomorphic structure, since its Gaussian conversion factors agree after raising to $Nb$. It is the algebraic isomorphism by rigidification. Taking $b=p$ shows that $e_x$ is one of finitely many algebraic $p^2$th roots of the rigid vector. In this equality $e_{px}$ is the rigid vector itself at the integral lift $x$.

Let $a(\sigma)\in(\mathcal O_K/p^2)^\times$ be the action of $\sigma\in G_K$ on $E_1[p^2]$. The actual vectors satisfy
$$
                         \sigma e_x=e_{a(\sigma)x}.                 \tag{2}
$$
To see this, take any good prime $\mathfrak l\nmid p$ outside the finitely many primes of ramification of the vectors and the fixed data. Put $q=N\mathfrak l$ and let $b=\psi_{E_1}(\mathfrak l)$ with the arithmetic Frobenius convention. The endomorphism $[b]$ reduces to the $q$th power Frobenius of the special fiber. This follows on its prime-to-$\mathfrak l$ Tate module from the CM character and the faithfulness of the endomorphism action. The integral rigidification of $[b]^*L=L^q$ reduces to the canonical Frobenius pullback isomorphism to $L^q$; these two isomorphisms have the same value along the zero section. Thus $\operatorname{Frob}_{\mathfrak l}e_x$ and $e_{bx}$ have equal reduction and belong to the same characteristic-zero fiber. The ratio is in $\mu_{p^2}$, by applying $[p]$. It equals one since $\mathfrak l\nmid p$. The rigid maps extend integrally at these primes by the irreducible-fiber argument in the primitive-height calculation. Chebotarev, applied simultaneously to all the finitely many vectors and torsion points (and allowing the choice of the prime above $\mathfrak l$), now gives (2). In particular no extra extension of $K(E_1[p^2])$ is needed for the vectors.

Write $b_x=B(P_x)/e_x$, $c_x=C(P_x)/e_x$. For $m\in\mathbf F_p^\times$ choose a Teichmüller representative $x_m\in(\mathcal O_K/p^2)^\times$ with norm $m\bmod p$, and put
$$
      B_m=\sum_{\epsilon\in\mu_r} b_{\epsilon x_m},\qquad
      C_m=\sum_{\epsilon\in\mu_r} c_{\epsilon x_m},\qquad
      B_0=r,\quad C_0=0.                                         \tag{3}
$$
The two sums are independent of the Teichmüller representative of the specified norm, since the kernel on the Teichmüller group is exactly $\mu_r$. They are the tame averages of the marked sections in this frame. Indeed a norm-one lift $a/b$ acting on the grid transports $e_{b x'}$ to $e_{a x'}$ under the rigidified equal-degree isomorphism, by the identity above. Inversion of the tame group only permutes the sums.

Teichmüller elements of norm $a\bmod p$ send $S_m$ to $S_{am}$ for $S=B,C$ by (2). Rational principal units $1+p u$ modulo $p^2$, $u\in\mathbf F_p$, fix every summand: the displacement in the lifted frame is proportional to $x$, whose alternating pairing with $x$ is zero modulo $p$. The principal norm-one generator $g=(1+p\delta)/(1-p\delta)$ acts diagonally. Its change of lift is $2p\delta x\bmod p^2$ and the frame multiplier is $\exp(\pm2\pi i\,2d N(x)/p)$, by the same area form. In these statements the full even-degree transformation law applies before reducing the pairing. Choose $\tau$ on the principal quotient to agree with the action of the marked angular operator on section values; thus $\tau$ is the inverse of the Artin action of $g$ for the inverse-pullback convention. Write $\zeta$ for its multiplier at norm one. It is primitive for the admitted $p$. Then
$$
                   \tau S_m=\zeta^m S_m,\qquad
                    C_m/B_m=F(\zeta^m-1)\quad(m\ne0).              \tag{4}
$$
The second identity is the original first-layer spectral evaluation in the common frame. In particular it requires no choice of an algebraic square root of an $L$-value.

These sums belong to $D_1K(\zeta)$. Here the norm on the tame group is the cyclotomic action. The rational principal line and the norm-one principal line are the two summands of $1+p\mathcal O_K$ modulo $p^2$. Outside $p$ the inertia of the CM character of $E_1$ acts by roots of unity at the bad primes, hence through the tame norm-one group already killed. Equivalently the two quotients of the ray group used by (3) are the tame norm and the anti-invariant additive quotient at depth one. They give $K(\zeta)$ and $D_1$ by class field theory since $K$ has class number one and its six units have norm one and trivial principal projection. Local inertia at $p$ realizes the full local unit action by good supersingular CM. One can also see surjectivity from the Lubin–Tate torsion of the local formal group.

## The two traces and the complete local index

In the unnormalized Fourier transform define $X_S=\sum_{m\in\mathbf F_p} S_m$. The cyclotomic subgroup acts by permuting the summands, so $X_S\in D_1$. More generally all the conjugates are $\tau^i X_S=\sum_m\zeta^{im} S_m$. At $p$ all the $e_x$ reduce to the rigid vector at $O$: the point reduces to $O$ and its $p^2$th power in the integral rigidification is one. Consequently $B_m\equiv r$ and $C_m\equiv0$ in the residue field, also at $m=0$. Both sections are integral at the admitted primes. Their Fourier sums belong to $\mathfrak m_D$, and
$$
                  \operatorname{Tr}_{D/k}X_B=p r,\qquad
                  \operatorname{Tr}_{D/k}X_C=0.                    \tag{5}
$$
The augmentation character contributes exactly these terms. The cyclic degree-$p$ extension $D/k$ has single ramification break one: the defining local quotient is nontrivial on principal units of depth one and zero on depth two. Its different exponent is $2(p-1)$, so $\operatorname{Tr}_{D/k}\mathfrak m_D^2\subset p^2\mathcal O$ by duality with the codifferent. Equation (5) therefore gives $v_D X_B=1$.

Put $t=\tau-1$. For $1\le j\le p-1$ and $v_D(x)=j$ the equality $v_D(tx)=j+1$ follows from the break-one assertion: in a uniformizer $\varpi$, $\tau\varpi/\varpi=1+c\varpi+O(\varpi^2)$ with $c$ a unit. A residue coefficient can be lifted to $\mathcal O$, and the higher-order terms cannot cancel $jc$. It follows that $X_B,tX_B,\ldots,t^{p-1}X_B$ have consecutive valuations one through $p$. They give an $\mathcal O$-basis of $\mathfrak m_D$ by reduction modulo $p\mathfrak m_D$ and Nakayama. Powers of $t$ are a unit-triangular change of basis from powers of $\tau$. Formula (5) identifies the trace-zero lattice with the image of the augmentation ideal, proving (1). In particular $X_B/p$ is a normal generator of $\mathfrak m_D^{1-p}$, the square root of the inverse different.

Evaluation of the integral power series in the group ring converges since $t$ is topologically nilpotent there. The full Fourier identities (4), including $C_0=F(0)B_0=0$, give
$$
                         X_C=F(t)X_B.                              \tag{6}
$$
If the original coordinate is initially taken over a larger unramified coefficient ring, one may extend scalars in (1) and (6). The specialized group-ring element in (6) already descends to $\mathcal O$: its two evaluations are $0$ and $C_1/B_1\in k(\zeta)$, and the latter belongs to $(\zeta-1)\mathcal O[\zeta]$.

The ring $\mathcal O[\tau]$ embeds, by its trivial and primitive evaluations, as
$$
        \{(a,b)\in\mathcal O\times\mathcal O[\zeta]:
                            b\equiv a\bmod(\zeta-1)\}.
$$
This follows by division by the monic cyclotomic polynomial; any difference from the constant evaluation can be realized by a multiple of $t$. Write $\pi=\zeta-1$ and $n=v_\pi F(\pi)$, allowing $n=\infty$. Formula (6) and (1) give the isomorphism of $\mathcal O[\tau]$-modules
$$
 \frac{\mathfrak m_D\cap\ker\operatorname{Tr}_{D/k}}
      {\mathcal O[\tau] X_C}
     \ \simeq\ \frac{\pi\mathcal O[\zeta]}
                         {F(\pi)\mathcal O[\zeta]}.                 \tag{7}
$$
In particular $X_C=0$ if and only if the whole original first primitive layer vanishes. If $n<\infty$, the $\mathcal O$-length in (7) is exactly $n-1$. Write $n=1+(p-1)q+s$ with $0\le s<p-1$. In the group ring $F(t)$ is a unit times $p^q t^{s+1}$: both primitive evaluations generate the same ideal, both augmentations vanish, and the unit quotient of the primitive evaluations lifts to a unit of the displayed ring. Every such unit preserves the valuation of an element of $D$, since its residue action on each valuation quotient is its nonzero augmentation. Thus the complete valuation, also beyond the first ramification interval, is
$$
                          v_D(X_C)=pq+s+2.                         \tag{8}
$$
When $\lambda_p=\operatorname{ord}_Y\bar F<p-1$ one has $n=\lambda_p$ and $v_D(X_C)=1+\lambda_p$. These statements determine a finite-layer index from one algebraic numerator in its original normal lattice. They give no nonzero lower bound for that numerator. In particular a first primitive zero and a zero derivative at the augmentation are different conditions.


## 补证：Gaussian reflection parity and the exact noncentral comparison at thirteen

完整补证原稿见 [来源笔记](../notes/2026-12-10-gaussian-reflections-of-the-original-first-wild-rows-and-the-integral-comparison-at-thirteen.md)。以下保留全部证明正文。

# Gaussian reflections of the original first wild rows and an integral comparison at the split prime thirteen

Let $K=\mathbf Q(\omega)$, $\delta=1+2\omega$, and let $j^2=-1$, $ja=\bar a j$ in the definite algebra $K+jK$ of discriminant three. We use the rational weight-two quaternionic function $f$ for $E:y^2=x^3+225$ with trivial central and old torus characters, spherical outside $2,3,5$. Its compact table is scaled to be primitive over $\mathbf Z$. We retain the original identities $f(1)=0$ and $R(j)_{\rm old}f=f$. At three the whole of $K_3^\times/\mathbf Q_3^\times$, including its uniformizer, fixes the old line. The [rotary symmetry proof](../notes/2026-12-09-the-rotary-symmetry-and-the-single-horizontal-sphere-for-the-definite-quadratic-coefficient.md) determines the sign using a nonzero positive-weight period. The [norm-thirteen compact table](../notes/2026-12-09-the-unmarked-norm-thirteen-shell-of-the-original-definite-row-and-its-quadratic-toric-component.md) gives the fixed level, maximal order and projective conventions. Write $W(x,y)=f((x+jy)_{\rm old}^{-1})$ when the reduced norm is prime to $30$.

## Exact integral certificate

[Workflow run 48449928448](https://github.com/Rogerhu12/math-research-public/actions/runs/48449928448) at head <code>6f4cd4e80e554625794cad065e61e74b0cf43b58</code> evaluated the [primitive-table script](../scripts/verify_original_225_gaussian_axis_parity.py). The compact right-torus indices at three and five are $[\bar x:-y]$ modulo $9$ and $5$. Rational units and the ramified uniformizer give 182 compatible signed orbits. At two the sign is $+1$ or $-1$ according as $N x$ is odd or even. For the five Hecke equations at $7,11,13,17,19$ the successive remaining kernel dimensions modulo $1009$ were $6,6,2,2,1$. A minor of rank 181 modulo $1009$ therefore has nonzero determinant over $\mathbf Q$. The script used fraction-free elimination on this minor, cleared denominators, divided by the common gcd, and checked every original Hecke equation over the integers. In the chosen orientation the resulting 182 coordinates have the following multiplicities.

| Value | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---:|---:|---:|---:|---:|
| Number | 9 | 18 | 128 | 18 | 9 |

In particular $W(2,3)=W(2,-3)=W(3,2)=2$. For the 4608 ordered residue pairs $(a,b)\bmod180$ satisfying $a^2+b^2\equiv5\bmod12$ and $\gcd(a^2+b^2,30)=1$, **every** $W(a^2-b^2,2ab)$ was zero. For $s=(a+bj)^2$ and the two auxiliary Gaussian rays $t=c+dj,\bar t=c-dj$, the number of signatures with $W(st)+W(s\bar t)$ odd was zero, both for $t=2+3j$ alone and for all the enumerated norm-$1\bmod3$ auxiliary unit ray signatures. Here $W(x+jy)$ abbreviates $W(x,y)$. The first Gaussian residue in the enumeration had $(a,b)=(1,4)$ and norm 17.

## The reflection and the actual first layer

For a sufficiently large prime $p\equiv5\bmod12$, choose a Gaussian generator $\pi=a+bj$ of norm $p$. The norm-$p^2$ primitive vertex represented by $s=\pi^2$ is fixed by $j$. The group
$$
 U=(\mathcal O_K/p^2)^\times/(\mathbf Z/p^2)^\times
   =D\times G,\qquad |D|=p+1,\quad G\simeq\mathbf Z/p
$$
acts simply transitively on the cyclic radius-two sphere. For example, in the unramified quadratic lattice a generator of a primitive line is a unit and two generators of the line differ by a rational unit modulo $p^2$. Use $s$ as the base vertex and an additive coordinate $k$ on $G$. For fixed $k$ sum $f$ on the corresponding $D$-orbit and divide by six, calling the result $H(k)$. The division is integral: rational $\omega,\delta$ act at $p$ as a cyclic group of order six. They fix the value, by rational left translation, the genuine old toric conditions, the trivial infinity type and sphericality elsewhere. The action on the sphere is free.

These are the actual tame sums. Indeed $h_K=1$ expresses the global torus quotient by local unit representatives. The fixed projective unit orbit at $p$ has uniform Haar weights and all other torus factors act trivially on the old or spherical tests. Passing from the global unit quotient to the division by six changes only a nonzero common factor. A nonconstant $H$ has a nonzero primitive Fourier coefficient and hence a nonzero toric period for an actual order-$p$ character of conductor $p^2$. Waldspurger then gives nonvanishing of the original central Hecke factor at that character, with its Galois conjugates. See the [original wild comparison](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md) and the [complete integral comparison](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md).

The adjacencies of the tree give $\sum_k H(k)=(a_p^2-p-1)f(1)/6=0$. Conjugation by $j$ inverts $U$, preserves the base vertex and has old sign $+1$. Consequently
$$
 H(k)=H(-k),\qquad H(0)=-2\sum_{\{k,-k\},\, k\ne0}H(k).             \tag{1}
$$
In particular $H(0)$ is always even. This remains true in any translated coordinate at the unique center of the translated reflection. In the enumeration above the unique fixed point of inversion on the odd group $D/\langle\omega,\delta\rangle$ has the stronger exact weight $W(s)=0$. The other points come in reflection pairs of equal weight.

## A noncentral row and its two actual incidence counts

Take $p\ne13$. At 13 the torus from $K$ is split. Its unit orbit on the first sphere has twelve off-axis vertices; the other two vertices are its eigenlines. The Gaussian quaternions $t=2+3j$ and $\bar t$ generate distinct off-axis vertices fixed by $j$. In fact they are the two Gaussian eigenlines modulo 13; $j$ exchanges the two $K$-eigenlines. Let $B(k)$ be the old function summed on the product of the radius-two tame orbit at $p$ with these twelve off-axis vertices, again divided by the diagonal six. This division is integral by the same rational translations. At 13 the Hecke sum over all fourteen vertices is $a_{13}=-7$ times the original value. The two omitted axes have rational $K$-generators $y=4+\omega$ and $\bar y$ of norm 13. Rational translation preserving the old vectors sends their $p$-marks to the two opposite translates by the wild class $b$ of $y_p$ in $G$; the tame shifts merely permute $D$. Thus, independently of the choice of Artin orientation,
$$
 B(k)=-7H(k)-H(k+b)-H(k-b),\qquad
             H(b)=\frac{-7H(0)-B(0)}2 .                            \tag{2}
$$
Here $b$ need not be nonzero for each individual $p$.

At $k=0$ the product parameter group is $(D\times\mathbf F_{13}^{\times})/\langle\omega,\delta\rangle_{\rm diag}$. Its 2-primary subgroup is cyclic of order four, since the unique involution of $D$ is identified with the order-two element in $\mathbf F_{13}^{\times}$. Thus inversion fixes exactly two quotient classes, represented by $(s,t),(s,\bar t)$. The primitive ideals at distinct places multiply, and the two indicated Gaussian factors commute; their quaternionic evaluations are exactly $W(st)$ and $W(s\bar t)$. All other classes occur in pairs. This proves again that $B(0)$ is even, by (1) applied after the auxiliary orbit sum or by (2). Evenness of its fixed-point contribution is therefore compulsory.

On the particular positive-density Gaussian ray $\pi\equiv1+4j\bmod180$, the two fixed values have absolute values zero and two. To check this without a new varying-prime computation, $st$ has coordinates $(-54,-29)$ and $s\bar t$ has $(-6,61)$ modulo the old modulus. The first is projectively $j$ at three. At that place $j$ normalizes the unique trivial toric line and acts on it by a sign. With the original vector at three, the value at the identity as a functional on the entire compact five-type is invariant under the residual torus at five: rational $\omega,\delta$ generate this torus modulo rational and principal units, the principal subgroup acts trivially at the marked compact level, and all other factors are preserved. Averaging therefore lands on the unique trivial local toric line. Its root value is $f(1)=0$. This proves vanishing also when the three-component is $j$. For $s\bar t$, multiplication by $j$ sends $(-6,61)$ to $(-61,-6)\equiv(2,3)\bmod9$, and $(-6,61)\equiv2(2,3)\bmod5$. Its absolute value is consequently $|W(2,3)|=2$. The ray contains a positive-density set of rational primes: use prime ideals in the indicated Gaussian ray class and discard residue degree two, which have zero prime-ideal density.

Let $e_p$ and $e_{p,13}$ be the numbers, modulo two, of nonfixed reflection pairs whose common table value is odd, on the actual normalized single and double tame orbits at zero. Equations (1)–(2) then yield
$$
                    H(b)\equiv1+e_p+e_{p,13}\pmod2 .               \tag{3}
$$
The integer one comes from half the two fixed values in the double orbit. The single fixed value is zero. Thus if $e_p=e_{p,13}$ for infinitely many primes of this ray, their actual first wild layers are nonzero. Neither equality of these two incidence parities at infinitely many primes nor the nonzero original central derivative follows from the compact table. In particular (1) rules out the proposed center-odd test even before the integral computation.

## 补证：The complete primitive graph expansion and a genuine nonzero compensated old branch

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-fixed-old-value-of-a-compensated-isogeny-graph-in-the-full-first-primitive-test.md)。以下保留全部证明正文。

# The fixed old value of a compensated isogeny graph in the full first primitive test

Let $p$ be an admitted inert prime for $E_{225}$, write $K=\mathbf Q(\delta)$ with $\delta^2=-3$, and put $\Lambda=\mathcal O_K$, $d=90$. Keep the degree-$d$ line $L$ on $E_1=\mathbf C/\Lambda$ and the actual holomorphic sections $C,B$ of [the first primitive calculation](../notes/2026-12-10-the-reference-normal-basis-and-the-original-numerator-in-the-first-anticyclotomic-field.md). The complex coordinate has been divided by the fixed period. Use the unitary coefficient of a section at a specified lift, with lattice rule $S(z+\ell)=\exp(\pi i d[\ell,z])S(z)$ and $[x,y]=(\bar xy-x\bar y)/\delta$. In particular $C_x=C(x/p)$ denotes a single fiber coordinate. Use $[x]_T$ for the multiplicative Teichmüller lift from $(\Lambda/p)^\times$ to $(\Lambda/p^2)^\times$. It is different from the alternating pairing. Put
$$
 A_m=\sum_{Nx=m} C_{[x]_T},\qquad B_m=\sum_{Nx=m} B_{[x]_T}
       \quad(m\in\mathbf F_p^\times).
$$
The previous calculation identifies $A_m/B_m$ with the exact primitive values of $F=D_C/D_B$, with a fixed primitive root for each marked generator; $B_m$ is a unit above $p$. All the $A_m$ vanish together.

For any Teichmüller $\theta$ with $N\theta=-1\bmod p$, the product $A_{Nx}B_{\theta[x]_T}$ has trivial wild character: the first and second characters at the generator are inverse, including their rigid fiber multipliers. All these products lie in $K(E_1[p])$, since the rational principal units also act trivially and Galois sends the two indices by common multiplication. Their finite-place denominator is bounded by one fixed integer. Their valuations at $p$ are precisely those of $F(\zeta^{Nx}-1)$ in the convention of the preceding source, because $B_{[y]_T}$ reduces to one. At infinity multiplication by this single $B$ costs at most its fixed sup norm. The square-mean bound for the $A_m$ in [the Cayley calculation](../notes/2026-12-10-the-cayley-trace-and-the-fixed-old-theta-matrix-of-every-first-layer-norm-orbit.md) therefore also gives, for each of these products, absolute logarithmic height at most $(5/8+\eta)\log p+O_{\eta}(1)$. This follows by Galois averaging over its orbit, which sees uniform norm classes, and Jensen's inequality. This scalar uses an oriented point in each fiber of the norm; summation over those fibers gives the full graphs below.

## The complete graph expansion, with all phases

Write $e_p(v)=\exp(2\pi i v/p)$. A test section $S$ may be any section of the same line $L$, and $S_m=\sum_{Nx=m} S_{[x]_T}$. For $j\in\mathbf F_p$ set
$$
                  T_j(S)=\sum_{m\ne0}e_p(jm) A_m S_{-m}.            \tag{1}
$$
Vanishing of every $T_j(B)$ is equivalent, by Fourier inversion, to vanishing of every original primitive value. If every original primitive value is zero then every $T_j(S)$ is zero for all tests $S$.

The terms on the right side of (1) correspond to all ordered pairs $x,y\ne0$ with $Nx+Ny=0\bmod p$. For each of the $p+1$ possible ratios $\theta=y/x$ choose $a,b\in\Lambda$ with $Na+Nb=p$ and $b/a=\theta\bmod p$. Such a choice exists elementarily. The lattice $b=\theta a\bmod p$ in $\mathbf C^2$ has covolume $3p^2/4$, and the open ball of squared radius $2p$ has volume $2\pi^2p^2>16\cdot 3p^2/4$. Minkowski supplies a nonzero pair with squared norm less than $2p$. Its squared norm is a positive multiple of $p$, and both entries are units modulo $p$, since $p$ is inert. This proves the assertion without any restriction on the ray of $p$.

The graph is a maximal isotropic subspace of $E_1[p]^2$ for the product Weil pairing since $1+N\theta=0$. The actual pullback along $z\mapsto([a]z,[b]z)$ gives the single-variable holomorphic section
$$
                 H_{a,b}(z)=C(az)S(bz)\ \in H^0(E_1,L^p).
$$
This formula in the unitary frame is exact by $Na+Nb=p$ and rigidification. In particular its values on the $p$-grid in the frame $e_t^p$ are independent of the lift of $t\bmod p$. For $u=a,b$ define $l_u=(u-[u]_T)/p\bmod p$ and
$$
                 \kappa_{a,b}=\tfrac d2\bigl([l_a,[a]_T]
                                      +[l_b,[b]_T]\bigr)\bmod p.
$$
For $t\ne0$ the chosen lifts of $at,bt$ differ from $a[t]_T,b[t]_T$ by the two recorded lattice shifts. The lattice rule gives the factor $e_p(\kappa_{a,b}Nt)$ from the Teichmüller-lifted values to the product $H_{a,b}(t/p)$. Define the holomorphic theta translations for this level by
$$
  G_x h(z)=\exp(-\pi i dp[x,z])h(z+x),\qquad x\in E_1[dp],
  \qquad
  W_u=p^{-1}\sum_{t\in\Lambda/p}e_p(uNt)G_{t/p}.
$$
For general old points the chosen lift in the formula for $G_x$ matters. For $x=t/p$ the lift is immaterial since $d$ is even. We obtain the complete identity
$$
               T_j(S)=p\sum_{\theta:\,N\theta=-1}
                       (W_{jNa-\kappa_{a,b}}H_{a,b})(0).             \tag{2}
$$
Here $C(O)=0$ permits inclusion of the origins. The right side is independent of the chosen norm-$p$ representative of each graph by its derivation from the left. Both the center of the quadratic character and its displacement $\kappa_{a,b}$ in (2) use the original lifts modulo $p^2$.

Each $W_u$ is unitary on the level-$dp$ theta space with the translation-invariant Hermitian product. Indeed $G_{t/p}G_{s/p}=e_p(d[t,s]/2)G_{(t+s)/p}$. In $W_u W_u^*$ the coefficient of $G_{v/p}$ uses the sum over $s$ with linear phase $u\operatorname{Tr}(\bar v s)-d[v,s]/2$. For $v\ne0$ this is a nonzero linear form: otherwise the coefficient $u-d/(2\delta)$ would vanish in $\mathbf F_{p^2}$ although $u\in\mathbf F_p$. At $v=0$ the coefficient is one.

## The compensated graph has a fixed old value

At $jNa=\kappa_{a,b}$ the graph in (2), including its factor $p$, is exactly
$$
             \frac{2p}{d}\sum_{\beta\in E_1[d/2]}
                             C(a\beta)S(b\beta).                    \tag{3}
$$
Use arbitrary lifts of $\beta$ in $(2/d)\Lambda$ in these unitary coordinates. Changing the lift by a lattice point leaves each coefficient unchanged because the pairings extend with even numerator at this denominator. Thus (3) uses only the original old theta values and the residues of $a,b\bmod(d/2)$. In particular it has $2025$ terms independent of $p$.

Here is the operator proof. Write $\mathcal I h(z)=h(-z)$. The group law shows $W_0G_{s/p}=G_{-s/p}W_0$, by reindexing $t$. The operator $\mathcal I W_0$ commutes with the $p$-translations. Its commutant inside the endomorphisms of the level-$dp$ theta space has the old translations $G_{\gamma/d}$, $\gamma\bmod d$, as an orthogonal basis. In detail $H^0(L^p)$ has dimension $dp$ by Riemann–Roch. For all $dp$-torsion labels the theta matrices have a perfect commutator and nonidentity translations have trace zero by conjugation. Those matrices form an orthogonal basis by counting their number. The ones in the perpendicular to the $p$-torsion labels are just the old labels.

The coefficient of $G_{\gamma/d}$ in $\mathcal I W_0$ is $d^{-1}\operatorname{Tr}(G_{-\gamma/d}\mathcal I)$. Indeed in the Hilbert–Schmidt coefficient each of the $p^2$ terms has the same trace since $p$ is odd and conjugation by a half-$p$-translation absorbs $G_{t/p}$ without affecting the old factor. If $\gamma\in2\Lambda$, conjugation by an old half-translation reduces the trace to $\operatorname{Tr}\mathcal I=2$. For this last identity the symmetric line has even degree $dp$. Its rigid inversion has fiber value $+1$ at each of the four 2-torsion points by the displayed unitary law. The holomorphic Lefschetz formula gives $4/2$, with $H^1=0$ for positive degree. Equivalently the even and odd dimensions of a symmetric even-degree elliptic line in this rigidification differ by two. If $\gamma\notin2\Lambda$, some 2-torsion translation commutes with inversion and gives commutator $-1$ with $G_{-\gamma/d}$, since $p$ is odd. The trace is zero. Hence
$$
              \mathcal I W_0=\frac2d\sum_{\beta\in E_1[d/2]}G_\beta .
$$
Evaluation at zero now proves (3).

## One actual old test and a positive-density family of compensated graphs

Take Gaussian primes $a+ib$ in the ray $a=1,\ b=10\bmod90$, with $a,b\in\mathbf Z$. The ideal $(1+10i)$ is coprime to $90$. The prime ideal theorem in ray classes over $\mathbf Q(i)$ gives a positive-density set of rational norms $p=a^2+b^2$, after discarding ideals of larger residue degree and allowing the indicated choice of generator. These primes satisfy $p=5\bmod12$ and are inert in $K$. For this particular graph there exists one fixed old translate of the actual $B$ for which (3) is a nonzero constant times $p$ throughout the ray.

To see this, decompose $\beta=t_9+t_5$ in $E_1[45]$. Since $b=0\bmod 5$ and $a$ is invertible modulo $45$, the sum in (3) becomes
$$
             5\sum_{t_9\in E_1[9]}
                     (J_5 C)(a t_9)S(b t_9),\qquad
             J_5=\tfrac15\sum_{t\in E_1[5]}G^{(d)}_t ,
                                                                    \tag{4}
$$
where the translations here act on level $d$ itself. The cross phases between the $5$- and $9$-parts are one because $d/(5\cdot9)=2$. The operator $J_5$ is unitary by the same finite translation calculation, using the perfect 5-torsion commutator at level $90$. Indeed $90/5=18$ is prime to $5$. The section $J_5 C$ is nonzero and vanishes on all $E_1[5]$: every translated value in its definition there reads a 5-torsion zero of $C$, by the [complete division divisor](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md). If it vanished on all $E_1[9]$ it would have at least $25+81-1=105$ distinct zeros, exceeding its degree $90$. Thus the coefficients in (4) are not all zero.

The $81$ values of a variable $S\in H^0(L)$ on $E_1[9]$ can be prescribed independently by the vanishing of $H^1(L(-E_1[9]))$ in degree nine, and $b$ is invertible modulo nine. Therefore (4) is a nonzero linear functional on that space. The orbit of $B$ under the fixed $90$-torsion theta translations spans $H^0(L)$ by the perfect finite commutator and irreducibility. At least one of these actual old translates gives a nonzero value in (4). The functional and this choice are independent of the prime. Adding a fixed multiple of the test to $B$ can also preserve a nonzero origin value and the nonzero compensated value simultaneously, if required.

Formula (2) still contains the other $p$ graphs with their own displacements $jNa-\kappa_{a,b}$. The existence of the individual nonzero summand (3) and the integrality of the oriented products do not determine their complete sum. Nonvanishing of the primitive layer, or of the derivative at the augmentation for infinitely many primes, remains to be proved.


## 补证：All first-layer Weil graphs descend to a fixed integral old theta group

完整补证原稿见 [来源笔记](../notes/2026-12-10-descent-of-all-first-layer-weil-graphs-to-the-fixed-old-theta-lattice-and-their-marked-depth-two-kernels.md)。以下保留全部证明正文。

# Descent of all first-layer Weil graphs to the fixed old theta lattice and their marked depth-two kernels

Let $p$ be an admitted good inert prime in $K=\mathbf Q(\delta)$, $\delta^2=-3$. Set $d=90$, $\Lambda=\mathcal O_K$, $E=E_1=\mathbf C/\Lambda$ in period units, $L=\mathcal O(d[O])$ with its even rigidification, and $H=H^0(E,L)$. We use the original first section $C$ and either the reference $B$ or a fixed test $S\in H$ of [the compensated graph computation](../notes/2026-12-10-the-fixed-old-value-of-a-compensated-isogeny-graph-in-the-full-first-primitive-test.md). That computation evaluates one compensating rotation at fixed old points. Here every rotation, at every one of the $p+1$ graphs, is recovered by an operator on the same $8100$-dimensional space $H\otimes H$. We give the actual linear operator with its phase and identify its associated kernel modulo $p^2$.

For $m\ne0$ the original tame numerator is $A_m=\sum_{Nx=m}C([x]_T/p)$ in the unitary rigid coordinates, where $[x]_T$ is the Teichmüller lift modulo $p^2$. Use $S_m$ for the same sum with $S$. Put $e_p(t)=\exp(2\pi i t/p)$. For $j\bmod p$ the exact first-layer sum is
$$
                    T_j(S)=\sum_{m\ne0} e_p(jm)A_m S_{-m}.           \tag{1}
$$
For $S=B$, the Fourier coefficients of (1) are $F(\zeta^m-1) B_m B_{-m}$, with $B_m$ a unit at $p$ and $\zeta$ the marked primitive root. In particular vanishing of the whole row of $T_j(B)$ is equivalent to vanishing of the original primitive numerator. For $S=C$ both primitive factors of $F$ are present, together with $B_m B_{-m}$. These are first-layer identities.

## Transport between the two actual isogenies

For each $\theta\in(\Lambda/p)^\times$ of norm $-1$ choose $a,b\in\Lambda$ with $Na+Nb=p$, $b/a=\theta\bmod p$. The four-dimensional lattice argument in the linked computation gives all such choices. Write
$$
 M=\begin{pmatrix}a&-\bar b\\ b&\bar a\end{pmatrix},\qquad
 M^\dagger M=MM^\dagger=pI,\qquad
 L_M=\ker(M:(\Lambda/p)^2\longrightarrow(\Lambda/p)^2).
$$
Here $L_M$ is the graph of slope $-b/\bar a$, and the image of $M$ is the graph of slope $\theta$. The pullback of the external product of $L$ with itself along $M$ is the external product of $L^p$ with itself, with the specified rigidification. Identify its source sections with $H^{\otimes2}$, and write $\mathcal H_p=H^0(E,L^p)^{\otimes2}$ for its target space of sections. The pullback $M^*$ is an isometry with Haar probability for both Hermitian inner products. This follows from the pullback of the rigidified constant-curvature metric and the preservation of Haar probability under the surjective isogeny.

On one factor use the symmetric holomorphic translations
$$
 G_{t/p}h(z)=e^{-\pi i dp[t/p,z]}h(z+t/p),\qquad
 W_u=p^{-1}\sum_{t\in\Lambda/p} e_p(uNt)G_{t/p}.
$$
Here $[x,y]=(\bar xy-x\bar y)/\delta$. On two factors use the product of the translations and the sum of the pairings. The evenness of $d$ makes $G_{t/p}$ independent of its lift. For $v=t/p$ with $t\in L_M$ one has $G_v M^*=M^*$ exactly. Indeed $Mv$ is a lattice vector and $[Mv,Mz]=p[v,z]$, so the fiber and translation factors cancel. These particular lifts multiply as a group on $L_M$ since the sum of pairings is zero modulo $p$. The simultaneous invariant subspace has dimension $(dp)^2/p^2=d^2$: averaging over $L_M$ is a projection, and each nontrivial translation has trace zero by conjugation with a translation with nontrivial commutator. It follows that this invariant subspace is exactly $M^*H^{\otimes2}$.

For
$$
       \eta(u)=\frac{u-d/(2\delta)}{u+d/(2\delta)}
                       \in(\Lambda/p)^\times
$$
one has $W_uG_{s/p}=G_{\eta(u)s/p}W_u$ exactly. In the two coefficient sums the linear terms in a label $t$ are $-u\operatorname{Tr}(\bar t s)+d[t,s]/2$ and $-u\operatorname{Tr}(\bar t \eta s)-d[t,\eta s]/2$. They agree for the indicated $\eta$, and $N\eta=1$ gives equality of the constant terms. As $u$ runs over $\mathbf F_p$, $\eta$ takes every norm-one value except $1$. The earlier graph calculation proves $W_u$ unitary.

Set $L'=\operatorname{diag}(\eta(u),1)L_M$. Its slope has norm $-1$, and $L'\ne L_M$. Choose a norm-$p$ matrix $M'$ of the same shape as $M$ with kernel $L'$. One can apply the lattice argument to the prescribed ratio $-b'/\bar a'$, using $\bar a'$ as its first coordinate. Since the exact symmetric lifts on $L_M$ conjugate to those on $L'$, the two invariant spaces are carried onto each other. Define the isometry $U_{M',M}$ on $H^{\otimes2}$ by
$$
       (W_u\otimes1)M^*=M'^* U_{M',M},\qquad
                  U_{M',M}=p(M'^*)^{\mathrm{adj}}M^*.                \tag{2}
$$
The adjoint is the metric adjoint with Haar probability. To check the second formula with its scalar, let $\Pi_{L'}$ be the average of its actual symmetric translations. The projection of $G_v M^*h$ onto the $L_M$-invariants vanishes if $v\notin L_M$: its $L_M$-character is the nontrivial commutator character. The two vectors $(W_u\otimes1)M^*h$ and $p\Pi_{L'}M^*h$ are both $L'$-invariant, and their projections back to the $L_M$-invariants both equal $M^*h/p$ since only the zero labels contribute. This determines the $L'$-invariant vector uniquely. In fact $\Pi_{L'}\Pi_{L_M}\Pi_{L'}=p^{-2}\Pi_{L'}$ by the same character computation for the transverse maximal isotropics. Finally $\Pi_{L'}=M'^*(M'^*)^{\mathrm{adj}}$, which gives (2).

For the sums in (1) take $l_a=(a-[a]_T)/p\bmod p$, with the same convention for $b$, and put
$$
      \kappa=\tfrac d2\bigl([l_a,[a]_T]+[l_b,[b]_T]\bigr),\qquad
      u=jNa-\kappa\bmod p .
$$
The phase calculation in (2) of the compensated graph source now gives the exact formula
$$
                   T_j(S)=p\sum_{N\theta=-1}
                            [\,U_{M',M}(C\otimes S)\,](O,O).          \tag{3}
$$
Indeed $H_{a,b}(z)=C(az)S(bz)=[M^*(C\otimes S)](z,0)$. Evaluation after applying $W_u$ on the first factor reads (2) at $(O,O)$. Neither individual term of (2) or (3) has an unspecified square root. Choosing a different admissible $M'$ replaces its output by an old origin-preserving unitary change of coordinates, leaving evaluation at the origin unchanged.

## One marked degree-two circle in the original coordinates

Let $Q=M'M^\dagger$. This is a quaternion of reduced norm $p^2$ in the matrix model; its complex matrix determinant is $p^2$. Its reduction modulo $p$ is nonzero since $\operatorname{im} M^\dagger=L_M\ne L'$. The kernel of its action on $(\Lambda/p^2)^2$ is exactly the graph
$$
                 y=[\theta]_T(1+p\delta j/d)x\bmod p^2.             \tag{4}
$$
In particular the same wild label occurs for all the graphs in (3).

Here is the calculation of the label. Write $\alpha=l_a/[a]_T$, $\beta=l_b/[b]_T$ and $c=\beta-\alpha\bmod p$. Since $b/a=[\theta]_T(1+pc)\bmod p^2$ and $Nb/Na=-1+p/Na$,
$$
             c+\bar c=-1/Na,\qquad
                   \delta\kappa/d=Na(c-\bar c)/2\bmod p.
$$
For a candidate slope $\theta_e=[\theta]_T(1+pe)$, $\operatorname{Tr}e=0$, the vector $(1,\theta_e)$ reduces into $\operatorname{im} M$. Its preimage under $M$ over the local ring is $M^\dagger(1,\theta_e)/p$. Its reduction has coordinates $(a^{-1}(1+Nb(e-c)),\,b(e-c))$. It belongs to $L'$ if its slope divided by $-b/\bar a$ equals $\eta(u)^{-1}$. With $x_0=Na(e-c)$ the ratio is $x_0/(x_0-1)$. Thus
$$
           x_0=1/(1-\eta)=1/2+\delta u/d,\qquad e=\delta j/d .
$$
The denominators $x_0$ and $1-x_0$ do not vanish: $x_0=1/2$ for $u=0$ and has a nonzero trace-zero part otherwise. This verifies that the graph in (4) lies in the kernel. The Smith valuations of $Q$ over the unramified quadratic local ring are $0,2$ by its reduction and determinant. Thus the displayed graph is the whole kernel.

## Fixed field, integral lattice and finite matrix values

The maps in (2) are defined over $K$ on the old sections. In fact $G_{t/p}$ is the unique lift of this translation that has $p$th power one and is carried to its inverse by rigidified inversion. Two such lifts differ by a scalar whose square and $p$th power both equal one. These properties follow directly for the displayed complex lift. They show that Galois carries $G_{t/p}$ to $G_{a_0t/p}$, where $a_0$ is the action of the CM Tate character modulo $p$. The cyclotomic action raises roots to $Na_0$. Hence $W_u$ is defined over $K$, as are the two rigidified isogeny pullbacks. Injectivity of $M'^*$ gives descent of $U$. Extending scalars for a translated test only introduces its fixed old field of definition.

Give $E$ everywhere good reduction over one fixed finite extension and extend the rigidified theta line as in [the height calculation](../notes/2026-12-10-heights-of-the-primitive-torsion-values-of-the-original-theta-quotient.md). Exclude the finitely many primes ramifying in this extension from the study primes. The old sections integral at all finite places give one fixed lattice. Each symmetric $p$-translation preserves the corresponding model lattice after a finite extension that defines its point: the generic isomorphism of lines can differ from an integral one by a vertical divisor, and its $p$th power equal to the identity forces that divisor to vanish. At places away from $p$ the factor $1/p$ of $W_u$ is already integral. At a place above $p$ the good supersingular curve has only the origin as a geometric $p$-torsion point in its special fiber. A specialized lift is therefore a scalar on its line and that scalar has $p$th power one, hence equals one. Every root-of-unity coefficient of $p W_u$ also reduces to one. Thus $pW_u$ acts as zero on reduction, as it is a sum of $p^2$ such terms. The operator has descended to the unramified base, so this is divisibility by $p$ on its integral section lattice, even though individual summands were defined over a ramified extension. This proves integrality of $W_u$; its inverse $W_{-u}$ is integral as well.

The pullback $M'^*$ preserves integral sections and is saturated there. The rigid map of lines extends integrally and the reduction of $M'$ is a surjective isogeny even in characteristic $p$ (its composite with its adjoint is $[p]$). Thus the reduction of a primitive section pulls back to a nonzero section. Applying this statement to the two pullbacks in (2) shows that $U$ and its inverse preserve the fixed old lattice at every place. At every infinite embedding the same calculation gives an isometry, with the conjugated curves and markings at the conjugate embedding. A fixed lattice of finite rank over a number field embedded at all infinite places is discrete. Its simultaneous integral isometries for these positive definite metrics form a finite group. All the operators $U$ of (3), including those with $u\ne0$, belong to that one group independently of $p$. In particular their evaluated matrix coefficients for fixed $C,S$ form a finite set of actual algebraic numbers.

On the fixed old theta translations the conjugation of $U$ can also be read directly. For an old lift $y\in d^{-1}\Lambda^2$, translation upstairs at $y$ commutes with $W_u\otimes1$ and satisfies $G_y M^*=M^*G_{My}$ with the respective level conventions. Thus $U$ carries the old label $My$ to $M'y$. The lift signs are specified by labels modulo $2d$, and the resulting old symplectic action is that of $M'M^{-1}=Q/p\bmod 2d$. The old finite Heisenberg representation is irreducible by its perfect commutator and dimension. Two such operators with identical lifted old action differ by a scalar, which is a unit at all finite places with absolute value one at infinity. Since both operators descend to $K$ the scalar belongs to $\mu_6$. The projection formula (2) specifies which scalar occurs.

More explicitly, on the norm-one group put $V(1)=1$ and $V(\eta(u))=-W_u$. This is an actual representation. In $W_u W_v$ at $u+v\ne0$ the coefficient of the zero translation is $p^{-2}\sum_t e_p((u+v)Nt)=-1/p$ by the sizes of the norm fibers. The covariance and irreducibility of the translation action on the $p$ factor, or direct completion of the quadratic sum at every other translation, yield $W_uW_v=-W_w$ for $\eta(w)=\eta(u)\eta(v)$. For $u+v=0$ the product is the identity by unitarity. Consequently the maps between any consistently chosen representatives for the norm-$p$ kernels obtained by transporting $V$ satisfy an exact composition law; for distinct kernels these transports are $-U$. Also $\sum_u W_u=1$ by additive orthogonality. For each fixed graph in (3) the sum over $j$ of its normalized values is therefore $C(O)S(O)=0$.

The nonzero compensated old entry on the Gaussian ray proved in the linked source is one entry of this complete finite-group calculation. Equations (3) and (4) identify every other summand on the same marked circle. They do not determine the multiplicities of the finite-group entries at a fixed $j$, or exclude cancellation of their sum. Nonvanishing of the original primitive row and the stronger infinitude assertion for the derivative at the augmentation remain open here.


## 补证：The exact level-180 action including every quaternion graph sign

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md)。以下保留全部证明正文。

# The exact level-one-hundred-eighty action and the sign of every old quaternion graph

Let $d=90$, $K=\mathbf Q(\sqrt{-3})$, $\Gamma=\mathcal O_K^2$, $A=\mathbf C^2/\Gamma$ and $\mathcal L=L\boxtimes L$ for the symmetric rigidified line of degree $d$ on each copy of $E_1$. Write $\mathcal H=H^0(A,\mathcal L)$, and let $S_0$ be the finite image modulo $2d=180$ of rational special unitary quaternion matrices integral with integral inverse at $2,3,5$. Keep the [all-depth first moment](../notes/2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). We determine its old intertwiner, including its scalar, from this finite quotient and the parity of the depth.

Use $\chi=\chi_{-3}$ for the quadratic Dirichlet character. There is a fixed pullback action $\rho$ of $S_0$ on $\mathcal H$: $\rho(t)\rho(s)=\rho(st)$. At all sufficiently large admitted inert primes the exact graph value for the primitive quaternion $Q$ of norm $p^{2h}$ is
$$
            U_Q=(-1)^h\rho(\bar g),\qquad
          g=(Q/p^h)^{-1},\quad \bar g=g\bmod 180.                   \tag{1}
$$
In particular the alternating depth sign is common to all the graphs on the marked circle. An explicit trace normalization for $\rho$ is given below. The choice of old translate for a test does not modify the action.

## The trace of a normalized rational correspondence

Let $g\in\operatorname{SU}(2,K/\mathbf Q)$ in its standard positive Hermitian model. It is a quaternion matrix. Write $n$ for its least positive integral denominator, prime to $180$, and $\Gamma_g=\Gamma\cap g^{-1}\Gamma$. Then $[\Gamma:\Gamma_g]=n^2$. Indeed at each prime ideal above a divisor of $n$ the primitive quaternion $ng$ has a unit entry. This holds also above a split prime: its four entries include both quaternion coordinates and their conjugates. The two elementary divisor valuations of $g$ are consequently $-v(n),v(n)$. Take the correspondence
$$
  (\mathcal T_g f)(z)=
   \frac1n\sum_{\ell\in\Gamma/\Gamma_g}
     \exp(-\pi i d[\ell,z]) f(g(z+\ell)).
                                                                    \tag{2}
$$
The pairing is the sum of the integral area forms on the two coordinates. This is precisely $U_Q$ for the graph in (1). The composition of two such correspondences is the correspondence of the product in pullback order if the indices multiply, in particular for coprime denominators, by the representative computation of the all-depth source.

Suppose $g\ne I$. Put
$$
             D_0=n\det_{\mathbf C}(1-g)=n(2-\operatorname{tr}g)>0,
             \qquad M_g=\Gamma/(g-I)\Gamma_g.
$$
The complex determinant is positive since the eigenvalues of a special unitary two-by-two matrix are inverse unit complex numbers. Hence $D_0$ is a positive integer and $|M_g|=D_0^2$. The trace on the old holomorphic sections is
$$
        \operatorname{tr}\mathcal T_g=D_0^{-1}
           \sum_{x\in M_g}
            \exp\!\bigl(\pi i d[x,(g-I)^{-1}x]\bigr).               \tag{3}
$$

We give the local trace argument for these specific finite coverings. The two projections from $\mathbf C^2/\Gamma_g$ are induced by $1$ and $g$ and are local holomorphic isometries for the flat metric. Their rigidified line maps in (2) preserve the Chern connection. The transfer on the Dolbeault complex commutes with the Dolbeault Laplacian. Its supertrace after the heat operator $e^{-t\Delta}$ equals its supertrace on cohomology, since all positive eigenspaces are exact complexes. The latter is its trace on $H^0$ since the line is positive. For $t$ tending to zero this trace localizes to the coincidences of the two maps. In a small chart choose a single inverse branch of the first projection. Its derivative in the forward map is $g$. The diagonal heat-kernel leading Gaussian integrated at that coincidence contributes $|\det_{\mathbf C}(1-g)|^{-2}$ in real coordinates; the change of variable in the Gaussian is the nonsingular real-linear map $1-g$. The alternating form-fiber trace contributes $\det_{\mathbf C}(1-\bar g)$. The connection transport tends to the line-fiber value. The heat-kernel remainder tends to zero after this rescaling, and the kernel is rapidly decreasing off the diagonal. This is the local heat-kernel proof of the holomorphic Lefschetz factor, here summed over the finitely many branches, with $1/n$ from (2). See [Atiyah and Bott, A Lefschetz fixed point formula for elliptic complexes](https://annals.math.princeton.edu/1967/86-2/p07).

Concretely let $t_0=z+\ell$ at a coincidence. Then $x=(g-I)t_0\in\Gamma$, and $t_0$ is taken modulo $\Gamma_g$. In (2) the line factor from translating back at the coincidence is $\exp(\pi i d[x,z])=\exp(\pi i d[x,t_0])$ since $d$ is even. These are all the coincidences, and the preceding factors give (3).

## A trace with no primes of the old level

If $\gcd(D_0,180)=1$, then
$$
                       \operatorname{tr}\mathcal T_g=\chi(D_0).      \tag{4}
$$
For the proof set $T=(g-I)^{-1}$ on the rational space and $q(x)=d[x,Tx]/2\bmod\mathbf Z$ on $M_g$. The line calculation makes $q$ well defined. Alternatively changing $x$ by $(g-I)y$ with $y\in\Gamma_g$ changes the phase in (3) by one. One has $T^\dagger=-1-T$ for the adjoint with respect to the area form, and $q(ax)=N_K(a)q(x)$ for $a\in\mathcal O_K$. At each prime $\ell\mid D_0$ the polar form of $q$ is, modulo $\mathbf Z_\ell$, the form $d[x,Ty]$. Indeed its difference from that expression is $d[x,y]/2$. Perfectness of the area pairing on $\Gamma_\ell$ shows that an integral $y$ in its right radical satisfies $Ty\in\Gamma_\ell$. Then $gTy=Ty+y\in\Gamma_\ell$, so $Ty\in(\Gamma_g)_\ell$: the discriminant module has no radical, even if $\ell$ divides $n$.

If $\ell$ splits in $K$, the two idempotent components of $M_{g,\ell}$ are isotropic for $q$ and are paired perfectly by polarization. Summing over one component gives the positive square root of the order of the module. For inert $\ell$ the local module is an orthogonal sum of cyclic $\mathcal O_{K,\ell}/\ell^k$ summands on which $q$ has the form $c N_K(x)/\ell^k$ with $c$ a unit. For completeness, the polar form satisfies $b(ax,y)=b(x,\bar a y)$, directly from the area pairing and $K$-linearity of $T$. At odd unramified $\ell$ the perfect trace pairing on the coefficient ring therefore identifies it with the trace of a nonsingular Hermitian form valued in $K_\ell/\mathcal O_{K,\ell}$. A vector of maximal order $\ell^k$ pairs to full order with some vector by nonsingularity. A self-pairing of full order then exists: if necessary vary their sum by a residue scalar and use the nonzero trace pairing over $\mathbf F_{\ell^2}$. Its cyclic line splits orthogonally by subtracting its Hermitian projection. Induction gives the claimed diagonal form; the unit $2$ in the polarization does not affect the calculation.

The normalized Gauss sum on such a line is $(-1)^k$. At $k=1$ each nonzero norm has $\ell+1$ preimages, giving $-\ell$ before normalization. Above depth one, write $x=y+\ell^{k-1}t$ and sum over $t\bmod\ell$. This forces $\ell\mid y$ and multiplies the sum at depth $k-2$ by $\ell^2$. These signs are independent of the unit multiple of the primitive additive character used in taking local components. The sum of the local cyclic lengths at an inert prime is $v_\ell D_0$. Orthogonality of the primary components gives (4).

## Removing the last scalar from the old action

Every $\mathcal T_g$ intertwines the fixed old translations by the action of $g$ in pullback order. To verify the old lift signs in (2), represent an old translation by $y=v/d$ with $v\in\Gamma_g$. Every class modulo $2d$ has such a representative since $n$ is prime to $2d$. Then $gy$ is again an old lift, and the sum transforms by commutation through $g$; the possible additional phases from integral period shifts are one after this choice modulo $2d$. More explicitly $G_y\mathcal T_g=\mathcal T_g G_{gy}$, since the two terms at $\ell$ differ by the commutator of $y$ and $\ell$, which is trivial for $dy\in\Gamma$. By irreducibility of the finite old Heisenberg representation the space of intertwiners of a given lifted action has dimension one.

For each residue $s\in S_0$ choose a rational special unitary $k_s$ of denominator $m_s$ prime to $180$ such that $\det(1-sk_s)$ is a unit at $2,3,5$. The determinant condition is on the residue of the matrix. At $2$ one can take $sk_s$ congruent to $\operatorname{diag}(\omega,\bar\omega)$, $\omega=(-1+\delta)/2$, and at $3,5$ take it congruent to $-I$. These are legitimate local old classes. Simultaneous rational approximation follows from the Cayley parametrization of the norm-one quaternions by the three-dimensional rational space of pure quaternions. At each local place one may move the target in an arbitrarily small open neighborhood away from the missing point $-I$ of that parametrization, and then apply ordinary weak approximation on the three coordinates. The same construction allows the denominator to avoid any additional finite set of primes by prescribing integral local targets there.

For $g$ in class $s$ with $\gcd(n,m_s)=1$, composition in (2) and (4) give
$$
     \operatorname{tr}(\mathcal T_{k_s}\mathcal T_g)
         =\chi(n)\chi(m_s)\chi(2-\operatorname{tr}(s k_s)).          \tag{5}
$$
In the last character one uses the indicated unit modulo three. Indeed the least denominator of $gk_s$ is $nm_s$, and its $D_0$ is prime to $180$ by construction. In particular both operators in this product are nonzero. On the one-dimensional space of old intertwiners (5) specifies the same matrix $\rho(s)=\chi(n)\mathcal T_g$ independent of $g$. Each such class has a representative avoiding $m_s$, again by weak approximation. For (1) it suffices to exclude the finite set of prime divisors of the chosen $m_s$.

Finally take representatives $g_1,g_2$ of arbitrary old classes with pairwise coprime denominators, each avoiding all the finitely many $m_s$. This can be done by successive approximation with integral local targets at the previous denominators. Their product has the product denominator and composition is exact. Thus these matrices give a genuine pullback action of the finite group, with $\rho(1)=1$ and the asserted composition rule. In the graphs $n=p^h$ and $\chi(n)=(-1)^h$, proving (1).

Consequently the signed old row $(-1)^h b_h^{C,B}(j)$ is exactly the sum of the fixed coefficients $[\rho(\bar g)(C\otimes B)](O,O)$ for the primitive norm-$p^{2h}$ kernel graphs of slope $\theta_0\epsilon g_p^j\bmod p^{2h}$, $\epsilon\in\mu_{p+1}$, where $g_p$ is the marked norm-one generator. The division by the signed even-level factors and the first-moment congruence from the all-depth proof retain their stated precision with the same depth sign. This removes the scalar ambiguity in the entire finite action. The multiplicities on each arithmetic circle and nonvanishing of the original augmentation derivative for infinitely many study primes are still undetermined.
