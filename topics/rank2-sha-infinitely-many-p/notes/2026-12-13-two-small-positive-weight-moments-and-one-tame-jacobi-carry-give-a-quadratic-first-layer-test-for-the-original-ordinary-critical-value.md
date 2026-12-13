# Two small positive-weight moments and one tame Jacobi carry give a quadratic first-layer test for the original ordinary critical value

On the original curve $A:y^2=x^3+225$, let $G$ be its fixed conductor-ninety rational function and $p=\pi\bar\pi$ a sufficiently large ordinary prime. Use $e=p-1$, a primitive connected first-layer point $T$, and the Teichmüller character $\omega$ of $D_p=\mathbf F_p^\times$ at the marked place. Take $R(Z)=G(V+Z)-G(V)$ from the [fixed finite set of reference translates](2026-12-13-a-fixed-finite-set-of-geometric-translates-gives-logarithmic-height-integral-four-layer-inputs-for-the-original-critical-value-at-every-large-ordinary-prime.md), with $\partial^e G(V)$ a unit there. Let
$$
 \begin{split}
 s&=\sum_{j\in D_p} R([j]T),\\
 a_\chi(T)&=\sum_{j\in D_p}\chi(j)\,\partial R([j]T),\qquad
 z_{r,\chi}(T)=\sum_{j\in D_p}\chi(j)^r\,\partial^rG([j]T),\\
 b_\chi(T)&=-s z_{2,\chi}(T)-3J(\chi^{-1},\chi^{-1})
                                  a_\chi(T)z_{1,\chi}(T).
 \end{split}                                                          \tag{1}
$$
Here $J$ in (1) is the ordinary finite-field Jacobi sum. Separately choose a fixed old rational function $H$ having a zero of exact order two at $O$ and two simple fixed torsion poles, for example $H=1/(x-x(P))$ with $P$ of fixed order greater than two. The traces $\sum_{T\ne O} H(T)b_\chi(T)$ are the character evaluations of an actual old-field group-ring table $\mathbf B$ obtained by expanding each phase as its group label. Define
$$
            \mathbf L=\pi^{-2}([2]^2-1)\mathbf B.                      \tag{2}
$$
All its coefficients are integral up to one fixed global denominator. At the marked embedding,
$$
 \min\{v_\pi(\mathbf L(\omega)),3\}=
       \min\{v_\pi(\partial^{p-1}G(O)/(p-1)!),3\}.                    \tag{3}
$$
In particular marked valuation two implies that the whole usual primary group of $A/\mathbf Q$ is finite. Only the single-value rank-two lower bound for the original critical value is used to construct this quadratic expression. No full-series divisibility of the one-variable characteristic ideal is required in this argument.

The genuine marked integer in (3) has house at most $p^{5/2+o(1)}$ over all complex embeddings. Its full old coefficient row has archimedean $\ell^1$-norm at most $p^{5/2+o(1)}$ as well. One can replace the complete character in (2) once by centered elements of $\mathcal O_K$ modulo $\pi^3$ of house $O(p^{3/2})$. This gives a reading over the fixed old field of house $p^{4+o(1)}$ satisfying (3).

## Finite Fourier normalization and the two moments

Choose an integral multiplicative marking of the ordinary formal group with invariant derivation $\partial=\eta(1+t)d/dt$ and $\eta$ an unramified unit. Let $\zeta=1+t(T)$ and $\tau(\chi)=\sum_{j\ne0}\chi(j)\zeta^j$. For an integral formal source $f$ write $\nu_f$ for its bounded measure, so that its transform is $f(Z(t))=\int(1+t)^x d\nu_f(x)$. Orthogonality gives, exactly for $r=1,2$,
$$
       \sum_{j\ne0}\omega(j)^r(\partial^rf)([j]T)
            =\eta^r\tau(\omega^r)
                         \int_{\mathbf Z_p^\times}\langle x\rangle^r d\nu_f(x).
                                                                         \tag{4}
$$
The nonunit contributions vanish since $\omega^r$ is nontrivial. Both full masses vanish and the unit mass of $\nu_G$ is zero by the exact distribution on the first kernel. The unit mass $m_R$ of the reference is $-s/p$: the first kernel sum is $p$ times the nonunit mass. The finite-set theorem gives $v_\pi(s)=1$ and $v_\pi(a_\omega)=1-1/e$. Put
$$
       \delta=m_R^{-1}\int_{\mathbf Z_p^\times}\langle x\rangle\,d\nu_R(x)
                           \in 1+p\widehat{\mathcal O}^{\rm nr},\qquad
       y=\langle x\rangle/\delta .
$$
The $e$th moment of $y$ against $\nu_G$ on the units differs from a unit times $\partial^eG(O)$ by a multiple of $p^e$, since $x^e$ has that divisibility on the nonunits. Thus it has valuation at least two by the [rank-two critical-value bound](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). Write $M_j=\int_{\mathbf Z_p^\times}(y-1)^j d\nu_G$. Then $M_0=0$, $M_j\in p^j\widehat{\mathcal O}^{\rm nr}$, and expansion of $y^e$ gives the improved $M_1\in p^2\widehat{\mathcal O}^{\rm nr}$. Since $e=p-1$,
$$
             \int y^e\,d\nu_G\equiv -M_1+M_2
                         =\int (y^2-3y)\,d\nu_G \pmod{p^3},            \tag{5}
$$
where these integrals are restricted to the units. This is the step which makes the two coefficients in (1) independent of the study prime.

Formula (4) and $\delta=a_\omega/(\eta\tau(\omega)m_R)$ give
$$
   \int y^r\,d\nu_G=
      m_R^r\,\frac{\tau(\omega)^r}{\tau(\omega^r)}\,
                      \frac{z_{r,\omega}}{a_\omega^r}
                   \quad (r=1,2).
$$
Multiplying the right side of (5) by $a_\omega^2 J(\omega^{-1},\omega^{-1})/m_R$ gives exactly $b_\omega(T)$ because the two conjugate Jacobi sums multiply to $p$ and $p m_R=-s$. The negative-character Jacobi sum is a marked unit. Thus the extra valuation is $2-2/e$. The factor from summing against $H(T)$ has exact valuation $2/e$: its complementary tame projection divided by the square of the primitive parameter reduces to $e$ times the unit initial coefficient of $H$. This proves (3), after division by $\pi^2$, since $2^2-1$ is a marked unit.

## The whole integral quadratic row and its size

For $\chi=\omega^k$ of order greater than two put $x=k/e$, $0<x<1$. The inertia weights of $a_\chi,z_{r,\chi}$ give valuations at least $\{-x\},\{-rx\}$ respectively, where braces are fractional parts. The complementary $H$-sum has valuation at least $\{2x\}$. Also $v_\pi(s)\ge1$ at every marked place above $\pi$, even if the chosen reference does not have unit slope there. By the elementary finite Gauss expansion in the [integral Jacobi table](2026-12-13-a-fourfold-jacobi-sum-removes-the-five-intrinsic-digits-in-the-entire-old-coefficient-group-ring-before-the-single-teichmuller-reading.md), $v_\pi(J(\chi^{-1},\chi^{-1}))=\lfloor2x\rfloor$. Both terms of the full trace in (1) therefore have valuation at least two. The order-one and order-two characters are deleted by $[2]^2-1$. Integral Fourier inversion now proves coefficientwise division by $\pi^2$ at all places above it. Integrality up to the fixed old denominator elsewhere follows by the old-torsion pole separation of the first-layer inputs.

The simple-pole grid estimates give $|s|\ll p$, $|a_\chi|,|z_{1,\chi}|\ll p\log p$, $|z_{2,\chi}|\ll p^{3/2}$. Every retained Jacobi sum has modulus $\sqrt p$, so $|b_\chi|\le p^{5/2+o(1)}$. The complementary $H$-sum has absolute value $O(p)$ and root-mean-square $O(\sqrt{p\log p})$ over the characters, by its two simple poles and Parseval. Since $|\pi^2|=p$, this gives the asserted house and an archimedean root-mean-square at most $p^{2+o(1)}$ for the character readings of $\mathbf L$. Parseval and Cauchy–Schwarz give the indicated coefficient $\ell^1$-bound. Finally $\pi^3\mathcal O_K$ has fundamental region of diameter $O(p^{3/2})$, giving the stated single old-field replacement. The bounds and the three-digit criterion do not establish a successful valuation for infinitely many primes.