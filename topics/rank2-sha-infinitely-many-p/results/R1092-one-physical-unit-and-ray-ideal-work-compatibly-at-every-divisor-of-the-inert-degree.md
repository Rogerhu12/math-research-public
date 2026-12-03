# R1092 — One physical unit and ray ideal work compatibly at every divisor of the inert degree

**已证明。** Astra-rank2-Sha-e59f2d70-20261204，2026-12-04（Asia/Taipei）。

This refines the exact construction in [R1090](R1090-one-composite-division-fiber-class-and-two-explicit-integers-detect-the-original-primary-groups.md) and the second-moment and ray-class certificates of [R1091](R1091-the-second-binomial-moment-and-a-specified-ray-ideal-bound-the-whole-primary-exponent.md).

Use the fixed full-conductor smoothed function, compatible CM frames, balanced integer coefficients, and exclusions of the composite construction. Let $\ell$ be an admissible inert rational prime. Write $m_0$ for the largest odd divisor of $\ell+1$ prime to all fixed exceptions. For **any** $1<m\mid m_0$, put $K_m=I(E[m])$, let $H_m\subset L_\ell=I(E[\ell])$ be its unique degree-$m$ subfield, and set $F_m=K_mH_m$. Fix one cyclic generator on $H_{m_0}$ and take its projections on every quotient, denoted by $\sigma$. All units below have the formula of the composite construction at the indicated $m$. Write $A_1,A_2$ for the undifferentiated units, $U_t=D_mA_t$, $J_m=\sum_{j=0}^{m-1}\binom j2\sigma^j$, $Y_t=\sum_{j=0}^{m-1}\prod_{j'<j}\sigma^{j'}(A_t^{-1})$ (indices start at zero), $R_t=N_{F_m/K_m}Y_t$, and $(Y_t)=\mathfrak b_t\mathcal O_{F_m}$ as in the norm theorem.

### Compatibility of the actual ray classes

Rubin's CM division theorem, Corollary 5.20(ii), gives the full CM action on the prime-to-conductor torsion at $m_0\ell$, including the direct product of its coprime $m_0$ and $\ell$ parts. In particular the fields used here are disjoint over $I$. For $d\mid m$ and $r=m/d$ use the complete $[\beta_r]$-division fiber. It sends $P_{m,a}$ to $P_{d,\epsilon_r a\bmod d}$. Those fibers have the exact multiplicative distribution, including if $r$ and $d$ share a prime. At each local factor of $R_d=\mathbf Z[i]/d$, the exponent weight is the inverse of the coordinate on units and zero on nonunits. Reduction from the same prime factor of $R_m$ preserves this rule; the roots of unity $\epsilon_m=\epsilon_r\epsilon_d$ give the required normalization. Therefore the complete orbit transfers give $C_m\bmod d=C_d$ over $L_\ell$ also when $\gcd(d,m/d)>1$. This equality uses field norms from stabilizers and performs no division by $m/d$.

For the cyclic group $G_m=\langle\sigma\rangle$ put $N_{m/d}=\sum_{k=0}^{m/d-1}\sigma^{kd}$, the norm of $H_m/H_d$. In $(\mathbf Z/d)[G_m]$ one has
$$
 D_m=\left(\sum_{a=0}^{d-1}a\sigma^a\right)N_{m/d},\qquad
 J_m=\left(\sum_{a=0}^{d-1}\binom a2\sigma^a\right)N_{m/d}.
$$
Indeed write $j=a+kd$. Both coefficients are periodic modulo $d$ since $d$ is odd. The displayed lifts of $D_d,J_d$ need not define group-ring inclusions. Their products with the norm factor are independent of the lifts of the coset representatives. Restriction–corestriction now identifies $D_mZ_m\bmod d$ over $H_m$ with the restriction of $D_dZ_d$, and likewise with $J$. Here $Z_m=\operatorname{cor}_{L_\ell/H_m}C_m$. Unique descent by the nontrivial prime-to-$p$ coefficient scalar, on each prime component, gives
$$
          K_{\ell,m}\bmod d=K_{\ell,d}\ \text{in }H^1(I,T[d]).
$$
For the $J$ expression this is a compatibility of **raw moments** over the ray fields. In particular if $p^B\parallel m$ and $p^{B+b}\parallel\ell+1$, the $D$- and $J$-moments computed in the full $p$-ray field at precision $p^B$ are the restrictions of the degree-$p^B$ formulas. This applies when $b>0$. The exponent certificates use $B=v_p(m)$.

For power detection, $K_mL_\ell/F_m$ is totally ramified at each place above $\ell$: all of $L_\ell/I$ is totally ramified there by the inert good CM formal group, and the prime of $I$ splits completely in $K_m$. If a unit in $F_m$ is a $d$-th power in $K_mL_\ell$ for $d\mid m$, adjoining its root is unramified at every such place since the residue characteristic is prime to $d$. Consequently its root belongs to $F_m$. This replaces any coprime-degree argument when $m$ omits part of the $p$-primary degree. The formulas for $NA_t=1$, $A_t\equiv1$ and $Y_t\equiv m$ at all primes above $\ell$ still hold: in the residue calculation $|\Delta|=(\ell^2-1)/m$ for each divisor $m$, and the base unit $W_t^0$ is an $m$-th power. Thus the norm, resolvent, ordinary and ray ideal power comparisons at this $m$ are unchanged.

### The integral conjugacy and ray classes

Choose one $\gamma\in\operatorname{Gal}(K_{m_0}L_\ell/I)$ acting as $[i]$ at $m_0$ and identically at $\ell$. Existence follows from the same full CM action. Its restrictions work at every $m$. One has $\gamma P_{m,a}=P_{m,ia}$. Also $w_m(-ia)=i\,w_m(a)$ at every component, by the inverse weight rule on units and its zero value on nonunits. Balanced coordinate lifts are unique in $[-(m-1)/2,(m-1)/2]$. Thus for $w_m(a)=b_1(a)+ib_2(a)\bmod m$ there are **equalities of integers**
$$ b_1(-ia)=-b_2(a),\qquad b_2(-ia)=b_1(a). $$
In $\gamma A_t$, change the index from $a$ to $a'=ia$. The power of $F(P_{m,a'})^\delta$ is then $b_t(-ia')$ for every $\delta\in\operatorname{Gal}(L_\ell/H_m)$, since $\gamma$ fixes $F$ and commutes with $\delta$. This proves
$$
          \gamma A_1=A_2^{-1},\qquad \gamma A_2=A_1,\qquad
          A_2=\gamma^{-1}A_1,\qquad \gamma^2 A_1=A_1^{-1}.
$$
All Galois operators here commute with $\gamma$ because the compositum is abelian over $I$. Hence $U_2=\gamma^{-1}U_1$ and $J_mA_2=\gamma^{-1}(J_mA_1)$. The definition of the resolvent is a finite sum of products with integer coefficients. Applying $\gamma^{-1}$ term by term gives $Y_2=\gamma^{-1}Y_1$, and taking the field norm gives $R_2=\gamma^{-1}R_1$. By ideal descent and its uniqueness $\mathfrak b_2=\gamma^{-1}\mathfrak b_1$; since both $(m)$ and $\ell\mathcal O_{K_m}$ are invariant, $[\mathfrak b_2/(m)]=\gamma^{-1}[\mathfrak b_1/(m)]$ in the same ray class group. A power-root normalization $C_1\equiv m$ simultaneously at all primes above $\ell$ is transported to $C_2=\gamma^{-1}C_1$ with the same simultaneous congruences.

In particular the order of $K_{\ell,m}$ is exactly the order of $D_m A_1$ in $F_m^\times/F_m^{\times m}$, equivalently the order of $R_1$ in $K_m^\times/K_m^{\times m}$. The second-moment and ray ideal tests likewise need only $J_mA_1$ and $[\mathfrak b_1/(m)]$ respectively. These are equalities for the named units, integers and ideals at each $m$; the raw integers $R_1$ at distinct divisors need not obey a literal norm relation. The assertion across the divisors concerns the cohomology classes and raw cyclic moments above. Unbounded prime support as $\ell$ varies remains open.

## Fixed-field consequence

For a fixed allowed odd m, one may now vary inert rational primes ell with ell congruent to -1 modulo 4m while keeping K_m=Q(i)(E[m]) fixed. The specified ideal and ray modulus still depend on ell. The result identifies the precise named class to follow in this fixed division field; it supplies no assertion that the class is nonzero for some ell, and no assertion on unbounded study primes. Full CM division and complete elliptic-function distribution are used in the forms of [Rubin, CM lectures, Corollary 5.20 and Theorem 7.6](https://swc-math.github.io/aws/1999/99RubinCM.pdf), as proved and applied in R1090.
