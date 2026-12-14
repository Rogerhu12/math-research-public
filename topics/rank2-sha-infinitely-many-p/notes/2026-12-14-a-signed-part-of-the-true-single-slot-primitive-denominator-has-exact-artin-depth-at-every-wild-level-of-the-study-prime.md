# A signed part of the true single-slot primitive denominator has exact Artin depth at every wild level of the study prime

Let $E:y^2=x^3+225$ with $K=\mathbf Q(\sqrt{-3})$, and fix a nontorsion rational point $P$. Let $p$ be any sufficiently large split rational study prime, $\mathfrak p$ a chosen place of $K$ above $p$, and $\pi=\psi(\mathfrak p)$ the CM Frobenius generator there. Take the connected embedding at $\mathfrak p$; in this orientation $v_{\mathfrak p}(\pi)=1$ and $[\pi]$ reduces to Frobenius on $E/\mathbf F_p$. Put
$$
 d_p=\operatorname{ord}(\bar P),\qquad t_p=v_p(\log_E([d_p]P)).
$$
The good reduction order is prime to $p$ for all large $p$, by the rational point of order three and Hasse's bound. Thus $1\le t_p<\infty$.

**Theorem.** There are a fixed ideal $\mathfrak a$ prime to all sufficiently large study primes, an integer $c$ killing $E[\mathfrak a]$, and a fixed $F\in K(E)^\times$ normalized by $F(0)=1$. At every $b\ge1$ the signed product
$$
             V_b(P)=\prod_{T\ {\rm generating}\ E[\pi^b]}
                             \frac{F(P+T)}{F(T)}
                       \quad\in K^\times
 \tag{1}
$$
is a unit at the fixed bad places and at both places above $p$. All its prime factors are good places $\mathfrak l$ of $K$ over split rational primes with
$$
 \operatorname{Ann}_{O_K}(\bar P)=\mathfrak a\,\mathfrak p^b,\qquad
 \operatorname{Ann}_{O_K}(\overline{[c]P})=\mathfrak p^b .
 \tag{2}
$$
In particular they belong to the genuine single-slot primitive denominator of the **same fixed rational point** $[c]P$ at this level. At the study place one has
$$
                     v_{\mathfrak p}(\log_{\mathfrak p}V_b(P))
                               =b-1+t_p .
 \tag{3}
$$
The logarithm is zero on Teichmüller units. There is consequently a factor $\mathfrak l$ at every level such that, with $d_{\mathfrak l}$ the positive formal depth of $[\pi^b c]P$,
$$
       v_p(d_{\mathfrak l})+
             v_{\mathfrak p}(\psi(\mathfrak l)-1)-b\le t_p-1 .
 \tag{4}
$$
Thus if $t_p=1$, at every level there is a primitive factor with $p\nmid d_{\mathfrak l}$ and $v_{\mathfrak p}(\psi(\mathfrak l)-1)=b$. Both features occur at the same prime. Changing the connected embedding gives the conjugate single-slot assertion. No second varying conductor is needed.

### The fixed primitive divisor and its finitely many translates under multiplication

Start with a nonconstant fixed old function $F^0\in K(E)^\times$ from [the rational old divisor construction](2026-12-14-primitive-prime-divisors-of-one-fixed-elliptic-point-escape-a-prescribed-teichmuller-neighborhood-with-a-joint-bound-on-multiplicity-at-every-study-prime.md), normalized at $0$. Its divisor points have exact annihilator the old conductor $(f)$ and are all nonzero. For a residue $r$ invertible modulo the rational exponent $c_0$ of $O_K/f$, define $F^0_r(0)=1$ and $\operatorname{div} F^0_r=[r]_*(\operatorname{div}F^0)$, with $r$ the corresponding CM multiplier. Here and below one may take $r\in(O_K/c_0O_K)^\times$. Pushing forward the divisor of a rational function gives a principal divisor, and the support is permuted. Each $F^0_r$ is a nonconstant function over $K$. The finite family $\varphi^0_r=d\log F^0_r/\omega_E$ consists of nonzero rational functions, with a genuine pole wherever the divisor has a nonzero order.

Choose once a positive power $m$ of $c_0$ such that $[m]P$ avoids all the zeros of all $\varphi^0_r$. This works since $P$ is nontorsion and the union of those zero sets is finite. The multiples never land at old torsion. Put $F(Z)=F^0([m]Z)$, $\mathfrak a=(m f)$, and take $c$ to be the rational exponent of $O_K/\mathfrak a$. Every divisor point of $F$ has exact annihilator $\mathfrak a$: at primes of $m$ the original point has maximal old order, and every prime of the integer $m$ divides the conjugation-invariant old conductor. For $r$ prime to $c$ write $F_r=F^0_r\circ[m]$, interpreting the subscript on the right at the old modulus. This is again the normalized function with pushed divisor, since an invertible multiplier permutes bijectively each $[m]$-fiber on the finite support. The functions depend only on $r\bmod cO_K$. Write $\varphi_r=d\log F_r/\omega_E$. All the $\varphi_r(P)$ are nonzero algebraic numbers. At every sufficiently large split $p$ they are units at both embeddings, the reductions of $P$ have order larger than the fixed support orders, and the good integral functions have the same divisors on each special fiber.

### The whole single-slot product and all of its places

For $\beta\in O_K$ prime to $c$, compare divisors under the separable isogeny $[\beta]$ in characteristic zero. With normalization at the origin,
$$
       \prod_{T\in E[\beta]}\frac{F(Z+T)}{F(T)}
                                    =F_{\beta\bmod cO_K}([\beta]Z).
 \tag{5}
$$
The constants disappear by evaluation at $0$. Subtracting successive kernels multiplicatively and setting $r_b=\pi^b\bmod cO_K$ gives the global identity
$$
             V_b(P)=\frac{F_{r_b}([\pi^b]P)}
                          {F_{r_{b-1}}([\pi^{b-1}]P)} .
 \tag{6}
$$
Its left side is fixed by $G_K$ and all terms are nonzero.

At a good place away from $cp$, reduction preserves the prime-to-residue-characteristic torsion used here, after also excluding the characteristics of the fixed divisor and model. A factor $F(T)$ is a unit since the two orders are coprime. For a numerator valuation the only possible collision has the form $\bar P+\bar T=\bar S$, with $S$ an old divisor point. The pair $(T,S)$ is unique at a fixed geometric place. Two candidates would give a point in both the old and the $p$-power torsion. Conversely at such a collision the valuation is the signed order of $F$ at $S$ times its local intersection multiplicity. Coprimality gives (2). At the finitely many good primes dividing $c$ and the bad primes of $E$ or $F$, pass to one fixed field of local good reduction for the elliptic curve, possible since its $j$-invariant is zero. The reductions of the fixed point and fixed support have orders prime to every sufficiently large $p$. A primitive $T$ retains its nonzero $p$-power order at those places. A common vertical scale of $F$ cancels in $F(P+T)/F(T)$, and neither argument meets its horizontal divisor. This proves the asserted unit property there, uniformly over $b$.

At $\mathfrak p$ the connected points $T$ reduce to zero. Both $0$ and the reduction of $P$ avoid the old divisor. At $\bar{\mathfrak p}$ the group is étale, so a generator retains order $p^b$. Both the old support and the rational reduction of $P$ have prime-to-$p$ order. This proves the unit assertions at $p$. An inert exterior place could not have (2), since its rational-point annihilator is conjugation-invariant. At every actual factor the point of (2) generates the full kernel of the product ideal over the residue field. Consequently $\psi(\mathfrak l)\equiv1\bmod\pi^b$. The collision multiplicity is $d_{\mathfrak l}([\pi^b c]P)$ since this endomorphism kills both $S$ and $T$ and has unit differential there. External places with residue characteristic dividing $c$ or equal to $p$ were already removed. We exclude the finitely many study primes dividing the nonzero fixed divisor orders of $F$.

### Determination of the leading logarithm

Since $K$ has class number one, at each exterior factor the CM value $\psi(\mathfrak l)$ is a generator of $\mathfrak l$. The global factorization therefore gives
$$
          \log_{\mathfrak p} V_b(P)=
            \sum_{\mathfrak l}v_{\mathfrak l}(V_b(P))\,
                                  \log_{\mathfrak p}\psi(\mathfrak l)
                  \in\pi^b\mathbf Z_p .
 \tag{7}
$$
The only omitted global factor is in $\mu_6$, killed by the logarithm. This congruence also determines the unit normalizations appearing in the following local calculation.

Let $P_0$ be the unique prime-to-$p$ torsion lift of $\bar P$ over $\mathbf Q_p$, and put $P_f=P-P_0$, $L=\log_E(P_f)$. Then $v_p L=t_p$. Since $[\pi]$ reduces to Frobenius, $[\pi]P_0=P_0$ by uniqueness of the lift. Hence $[\pi^b]P=P_0+[\pi^b]P_f$. All the $F_r(P_0)$ are units, as are the $\varphi_r(P_0)$ by the fixed choice of $m$. For each residue class of $b$ modulo the order of $\pi$ in $(O_K/cO_K)^\times$, the pair $r_b,r_{b-1}$ is fixed. Let $b$ go to infinity along that class. Equations (6) and (7) and continuity give
$$
              \log_{\mathfrak p}
                \frac{F_{r_b}(P_0)}{F_{r_{b-1}}(P_0)}=0 .
 \tag{8}
$$
Thus this ratio is exactly a Teichmüller unit, including at primes for which the normalized old functions in consecutive positions differ.

For an integral unit function $F_r$ on the disk of $P_0$, the formal logarithm of $F_r(P_0+Z)/F_r(P_0)$ has linear term $\varphi_r(P_0)\log_E Z$. At a point with $v_p(\log_E Z)=s\ge1$ the remaining terms have valuation at least $2s$ for large odd $p$: expand in an integral formal parameter and use the formal logarithms of the elliptic and multiplicative groups. Their terms of degree $n\ge2$ have coefficient denominators at most $n$ in the logarithm, so $ns-v_p(n)\ge2s$. Applying this with $[\pi^b]P_f$ and $[\pi^{b-1}]P_f$ in (6), and using (8), yields
$$
 \frac{\log_{\mathfrak p} V_b(P)}{\pi^{b-1}L}
     =\pi\,\varphi_{r_b}(P_0)-\varphi_{r_{b-1}}(P_0)
                                    +O\bigl(p^{b-1+t_p}\bigr).
 \tag{9}
$$
In particular the reduction of the left side is $-\varphi_{r_{b-1}}(\bar P)\ne0$. This proves (3). Equation (7) then supplies a prime satisfying (4); the $p$-part of its divisor order equals that of the formal intersection multiplicity by the exclusions already made.

The [earlier unweighted primitive denominator and strict height comparison](2026-12-12-the-primitive-base-denominator-reads-the-strict-old-point-height-to-double-precision.md) evaluates the complete positive primitive divisor for points in the strict completed Mordell–Weil direction. The [two original marked ideals](2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md) concern the full group at all levels. Here an old-torsion-weighted subproduct of those genuine supports has a first digit controlled at every level by the local logarithm of a fixed non-strict rational point. In particular a point made strict to depth $p^b$ has a correspondingly deeper logarithmic term. This calculation does not infer nonvanishing of the unweighted strict height.
