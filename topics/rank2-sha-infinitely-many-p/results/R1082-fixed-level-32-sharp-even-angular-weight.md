# The fixed level-32 intersection and its sharp even angular weight

**已证明。** 原分子可以完全在 $X_0(32)$ 的两组固定 CM 除子上求出。每个真实交点保留原水平长度，另乘一个整值偶多项式的模 $p$ 取值。这个多项式只在 $+1,-1$ 两个剩余类上读取下一位，在分母至多为一个 $p$ 的多项式中，其次数 $2p-2$ 最小。同一理想权对分子无角度的基础交数给零，对 $-7$ 比较包则给本原值。

Use the actual $q$ and $\lambda_q$ of [the complete finite ideal sum](R1082-finite-ideal-ray-sum-for-the-complete-original-cm-period.md), including the choice that makes all fixed bad prime ideals and units invisible to $\lambda_q$. Keep $F=\mathbf Q(\sqrt{35})$, $L=\mathbf Q(\sqrt{-5},\sqrt{-7})$. All intersections below are outside $\mathcal S\cup\{q\}$ with $\mathcal S$ as in that result. Include the outer factor $\tfrac12\sum_{w\mid\mathfrak r} f(w/\mathfrak r)$ in passing from $L$ to $F$ as in its (1). Write $X=X_0(32)$, let $b(z)=z+1/4$ on $X$, and let $\delta_1,\delta_2$ record the two middle vertices of the three-edge curve.

### The two root directions over each marked parent

Let $A_5$ denote the original degree-zero signed level-$32$ divisor at discriminant $-55$ **before** the unnormalized sign projection $C_5$. Put
$$
     S_b=(b^{-1}_*-b_*)C_5 A_5,\qquad
     C_b=2(1-c)\sum_{a\in\mathrm{Pic}(\mathcal O_{-959})}
                                  \gamma(a)\,[y_a^{(32)}],
     \qquad C_{7,b}=(1-c)[y_7^{(32)}],
       \qquad \gamma=\chi_{137}\circ N .
$$
Here $y_a^{(32)}$ is indexed by the first middle vertex and carries the original specified horizontal $32$-flag. A uniform ideal shift of the initial vertex causes the indicated genus sign; we henceforth always index by the first middle vertex. These are fixed level-$32$ divisors. Keep the individual labels even when signed terms have the same underlying point. In particular $C_5=\sum_{\sigma\in\operatorname{Gal}(\mathbf Q(\sqrt5,\sqrt{-11})/\mathbf Q)}\chi_5(\sigma)\sigma$ has no factor $1/4$. Complex conjugation in $C_b$ acts on the entire $32$ flag. Its coefficients carry the factor $2$ in the original *integral* divisor $D_*=2(A-B)$. The notation $b_*$ on the base elliptic Jacobian is $[i]$; when transporting the underlying CM elliptic curve it is the actual matrix with fixed degree $16$. Use that marked transport in each geometric encounter.

For a fixed oriented $-55$ orbit, denote its forward horizontal middle endpoint by $a\mathfrak p^{-1}$ if its initial label is $a$ (using the inverse convention instead gives the same genus sign). Reindexing at the second middle vertex rather than the first multiplies the full signed orbit by $\gamma_5(\mathfrak p)=-1$. This holds on divisors by a bijection on the entire ideal-class set. It applies separately to each summand of $C_5$, even if that summand conjugates the chosen $p$-orientation or the tame flag. On the first and second middle vertices the original $\beta$ acts by $b^p=b^{-1}$ and $b^{p^2}=b$, respectively. It follows that over the first middle vertex the forward packet $(\beta_*-\beta^{-1}_*)D_5$ has the base weights of $S_b$; over its second the two changes of sign give the same $S_b$. Reversal by $W_{p^3}$ makes the second vertex the initial one and exchanges the two eigenlines of the same transported CM field. The correspondence $W_{p^3}$ does not reverse the $32$ flag; it transports it through the horizontal prime-to-$32$ isogeny. For instance the term $b^{-1}$ on the two initial representations is obtained from $\beta$ before reversal and $\beta^{-1}$ after reversal. Both use the same map $b^{-1}$ of the same level-$32$ parent and transport its $p$-apartment through that map. Thus the actual source $(1+W_{p^3})(\beta_*-\beta^{-1}_*)D_5$ takes *each* base-labelled summand of $S_b$ once with each of the two complementary horizontal initial directions and equal coefficients. The two completions along each horizontal apartment are fixed. This uses neither a free sign change on the $2$-type nor the equality of two Jacobian classes in place of this orbit identity.

On the target one may insert $(1+W_{p^3})/2$ in the intersections, since the source is invariant and the good Hecke and outer weight commute with reversal. This identity of intersection sums holds at each $w$. For the $-959$ divisor, changing middle vertex permutes each of the two original halves because $\gamma(\mathfrak p)=\chi_{137}(p)=+1$. The $1-c$ contribution with its opposite orientation obeys the same identity. Thus after this symmetrization each labelled summand of $C_b$ occurs in the two directions with half its base coefficient. For $-7$ the class number is one, so the same half-coefficients occur over $C_{7,b}$. These equalities concern the actual horizontal labels and their multiplicities; the later use of torsion for one of the base divisor classes is separate.

### One even polynomial on every base encounter

At a base encounter include a true degree-$q$ branch and an actual marked identification in the reduction. Pull the second CM generator back through the branch and use the generator transported at the first. Denote the resulting integral trace-zero endomorphisms by $A_0,B_0$. The split eigenlines of each at $p$ are those of its transported CM field. A generator obtained through $b^{\pm1}$ may be multiplied by a fixed scalar to clear the degree-$16$ denominator; this is a $p$-unit. Set
$$
   M=4\operatorname{Nrd}(A_0)\operatorname{Nrd}(B_0),\qquad
   t=\operatorname{Trd}(A_0B_0),\qquad u=t/\sqrt M .
$$
Here $M$ is a nonzero $p$-unit square in $\mathbf Z_p$ since both CM fields split at $p$. Changing the sign of the local square root changes only the sign of $u$. Scaling either generator by a rational $p$-unit preserves $u^2$. Write $m_\phi$ for the actual local intersection multiplicity of the two sections on $X$ after the indicated degree-$q$ transport, including the full branch and residue-degree conventions of the finite ideal sum.

If $p\nmid M-t^2$, the endomorphisms have no common eigenline modulo $p$. Indeed in an eigenbasis for $A_0$, let $B_0=\left(\begin{smallmatrix} a&b'\\c'&-a\end{smallmatrix}\right)$. The determinant of $[A_0,B_0]$ is $M-t^2$, a $p$-unit times $b'c'$. The two eigendirections of $A_0$ are stable under $B_0$ precisely when $c'$ and $b'$, respectively, vanish modulo $p$. If $v_p(M-t^2)=1$, exactly one direction is common. On that directed central edge the [complete outer-edge formula](R1082-full-outer-flag-intersection-commutator-digit.md) gives the one matching pair of continuations weight
$$
        \frac{t^2-M}{4pt^2}\equiv\frac{u^2-1}{4p}\pmod p .
$$
At $v_p(M-t^2)\ge2$ every common direction has zero outer weight, including the case of two common directions. All maps forgetting prime-to-residue-characteristic flags are étale on these noncuspidal supports. The matching three-edge local length and central local length consequently equal $m_\phi$ on the base. The coarse level-$32$ flag excludes extra automorphisms modulo $\{\pm1\}$ at these odd good primes, as in the linked commutator argument. Supersingularity and the two distinct CM fields give $M-t^2>0$. No existence of an extra common quadratic subfield is assumed.

The single even polynomial
$$
       \Phi_p(U)=\frac{U^p-U}{2p}
                      \big((U-1)^{p-1}-(U+1)^{p-1}\big)
                           \in p^{-1}\mathbf Z_{(p)}[U]
$$
is integral-valued on $\mathbf Z_p$. At $u=\epsilon+pk$ with $\epsilon=\pm1$, $u^p\equiv\epsilon\bmod p^2$, and the parenthesis modulo $p$ equals $-\epsilon$. Hence $\Phi_p(u)\equiv \epsilon k/2=(u^2-1)/(4p)\bmod p$. On every other residue disc the parenthesis is zero modulo $p$. This proves the exact formula
$$
    B_q(D_*)=
      \frac12\sum_{\mathfrak r}\lambda_q(\mathfrak r)
         \left\{\frac12\sum_{w\mid\mathfrak r}f(w/\mathfrak r)
                  \sum_{\phi\text{ at }w}
                     s_\phi c_\phi\,m_\phi\,\Phi_p(t/\sqrt M)\right\}
                    \quad\text{in }\mathbf F_p .                 \tag{1}
$$
Here $s_\phi,c_\phi$ are the signed base coefficients in $S_b,C_b$, respectively. The innermost sum is the complete intersection count of their actual base labels along $T_q$, including the residue degrees in each horizontal intersection. The outer $1/2$ is the target's reversal average. The inner $1/2$ transfers valuations from $L$ to $F$ and remains even when the two signs are both displayed. The polynomial is even, so it is in fact a rational function of $t^2/M$ with no choice of square root in evaluating (1). The ideal sum uses only the primes allowed in the complete finite formula. For fixed $p$ this removes the study-prime flags on the curve, but the Hecke degree $q$, the prime ideal $\mathfrak r$, and the ramified definite endomorphism algebra at its residue characteristic still vary.

There is a sharp restriction on polynomial reduction at this precision. Suppose $G\in p^{-1}\mathbf Z_p[U]$ gives the same mod-$p$ function as $\Phi_p$ on *all* of $\mathbf Z_p$. Put $P=pG$. Since $G$ is integer-valued there, $\bar P=(U^p-U)H$ as polynomials over $\mathbf F_p$. For each $a\in\mathbf F_p$ and any integral lift, $G(a+p)-G(a)=P'(a)\bmod p$. These differences are $\epsilon/2$ at $a=\epsilon=\pm1$ and zero elsewhere. On $\mathbf F_p$, $\bar P'(a)=-H(a)$. The polynomial of degree $<p$ interpolating these $H$ values is exactly $\big((U-1)^{p-1}-(U+1)^{p-1}\big)/2$. Its leading nonzero coefficient has degree $p-2$. It follows that $\deg H\ge p-2$ and $\deg G\ge2p-2$, attained by $\Phi_p$. This statement about all local residues does not assert that every residue occurs in the complete CM sum (1).

### The unweighted base reading

For a base pair $S_b,C$, write $L_q(C)$ for the same $\lambda_q$-weighted degree-$q$ intersections with the field-transfer factor but with **no** reversal factor and angular weight $1$. Take $C=C_b$ or $C_{7,b}$. At this auxiliary prime $X$ has Gaussian CM and $q$ is inert in $\mathbf Q(i)$, hence $T_q=0$ on $\operatorname{Jac}X$. The divisor $T_q S_b$ on this fixed elliptic curve is itself principal. Its function normalized at infinity has the same sign as $S_b$ and gives, on $C$, the same fixed real quadratic norm-one value construction. Choose $q$ also away from the finitely many possible base reductions where $S_b$ meets either fixed $C$. At $q$ its divisor specializes to $(q+1)S_b$, with $\mathrm{Fr}_q S_b=+S_b$. The ideal valuation and finite Tate calculation in the linked finite sum then apply literally at this level; the fixed discarded ideal weights are zero. In the common convention, the exponent $m(q^2-1)/p$ gives $e_p^X(-\kappa_p S_b,\kappa_p C)$, where $m=1\bmod p^j$ kills the joint prime-to-$p$ groups.

The class of $S_b$ equals $-2[i]P_5$. The fixed genus class of $C_b$ is prime-to-$p$ torsion for all sufficiently large $p$, by the [original two-packet result](R1082-two-fixed-horizontal-cm-packets-detect-the-original-first-coefficient.md) and its old middle pushforwards. The class of $C_{7,b}$ is $P_-$. Put $u_5=\kappa_p(P_5)(\mathrm{Fr}_q^2)$ and $v_7=\kappa_p(P_-)(\mathrm{Fr}_q^2)$. Thus the two root-of-unity evaluations give $1$ and $e_p^X([i]u_5,v_7)^2$, respectively. Comparing with the original denominator, whose same-exponent evaluation is $e_p^X([i]u_5,v_7)^{-8/(p+1)}$, and applying the identical discrete logarithm on the norm-one group, gives
$$
       L_q(C_b)=0,\qquad
       B_q(ND_-)=-\frac4{p+1}L_q(C_{7,b})\ne0 .
$$
Consequently any constant may be subtracted from $\Phi_p$ in (1) without changing its value. The original target remains nonvanishing of this particular complete nonconstant weighted sum for infinitely many $p$.
