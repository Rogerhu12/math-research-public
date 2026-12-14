# R4452 — Two coprime primitive Lucas factors recover the original signed Fermat derivatives at all the marked primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-two-coprime-primitive-lucas-factors-recover-the-original-signed-fermat-derivatives-at-all-the-marked-primes.md)。以下保留全部证明正文。

# Two coprime primitive Lucas factors recover the original signed Fermat derivatives at all the marked primes

Let $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$ and $\delta=\omega-\bar\omega$. Fix $q=19$ or $37$. Let $R=S\cup\{11\}$, $P=\prod_{p\in R}p$, and $j\ge2$ be as in [the simultaneous primitive shell](../notes/2026-12-14-simultaneous-primitive-deletion-and-archimedean-cancellation-for-the-original-signed-fermat-angular-sums.md). In particular the primes are inert, at least eleven, and $p\nmid r+1$ for distinct $p,r\in R$. Put
$$
 W=\prod_{\substack{Na+Nb=qP^{2j}\\(a,b)\text{ primitive at every }r\in R}}
 \left(\frac{b\bar a}{\bar b a}\right)^{2\phi(\beta_3^{-1})e_q(\beta)}
 \quad(\beta=a+bJ).
$$
Use precisely the nonzero marked exponents and the orientation of [the fixed norm-one products, formulas (2)–(5)](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md). Write $C_{q,p}=-288\log_p(\gamma_p)B'_{q,p}(0)/(p\delta)$ in that normalization and $K_{p,j}=\prod_{r\in R,\ r\ne p}(-r)^{j-1}(-r-1)$. The cited results give, for every marked $p$,
$$
 W\in 1+p\mathcal O_{K,p},\qquad
 \log_p W\equiv(-p)^jK_{p,j}C_{q,p}\pmod {p^{2j}},\qquad v_{11}(\log_{11}W)=j. \tag{1}
$$
Indeed, at $p$ the inclusion-exclusion for all other primes is a product of integer powers of the individual ratios $V_j(n')$, where $n'$ is prime to $3pq$ and is a square. Each ratio has residue one by the cited pointwise kernel argument. The complementary Hecke factors are exactly the differences in $K_{p,j}$. In particular $W$ is nontorsion, and no extra common angular power is needed.

Choose independently $b_p\ge1$, and put $m=\prod_{p\in R}p^{b_p}$, $B=m/\operatorname{rad}(m)$, $d=\varphi(m)$ and
$$
   k_m=\prod_{p\in R}(-p)^{b_p-1}(-p-1),\qquad g=(\omega+1)/(\omega-1)=-\delta/3.
$$
The rational function below uses a fixed old third root and the full physical product:
$$
      Z_m(W)=W^{-d}\frac{\Phi_m(\omega W)}{\Phi_m(\omega/W)}=\frac{U_m}{V_m}. \tag{2}
$$

* The signed $U_m,V_m$ specified below are coprime nonzero rational integers. For $\ell\nmid3m$ at which $W$ is a unit, $\ell\mid U_mV_m$ precisely when the reduction of $W$ has order $3m$ at a place over $\ell$. The numerator and denominator distinguish the two order-three components. Their entire support satisfies $\ell\equiv\chi_{-3}(\ell)\bmod 3m$. Every prime dividing $3m$ and every original nonunit place of $W$ is absent.
* For $u=\log_p W$, at every $p\in R$ one has
$$
 \log_p Z_m(W)=g k_m u+O_p\big(p^{3(v_p(B)+v_p(u))}\big). \tag{3}
$$
Here $O_p(p^e)$ denotes membership in $p^e\mathcal O_{K,p}$. In particular $v_p(Z_m(W)-1)=b_p-1+v_p(u)$ exactly. No choice of a square root or varying phase is involved.
* The two integers have a common sign residue $\epsilon=\chi_{-3}(U_m)=\chi_{-3}(V_m)\in\{\pm1\}$ modulo $3m$. The difference is divisible by $B$. If $b_p\ge j$ for all $p$, the single actual integer $D_m=\epsilon(U_m-V_m)/B$ satisfies
$$
       D_m\equiv g(k_m/B)(-p)^jK_{p,j}C_{q,p}\pmod {p^{2j}}
       \qquad(p\in R),\qquad v_{11}(D_m)=j.                         \tag{4}
$$
The rational integer $k_m/B$ is a unit at every marked prime. All fixed old signs are those of (1).

### Integral primitive factors

Left multiplication by $\mu_6$ acts freely on the raw nonzero quaternions and preserves the exponents and $b\bar a/(\bar b a)$. Thus $W$ is the sixth power of a norm-one element. Since $\mathcal O_K$ is a PID, that element is $v A_0/\bar A_0$ with $v\in\mu_6$ and coprime integral $A_0,\bar A_0$. To see this, generate its positive valuation ideal and note that complex conjugation exchanges its positive and negative valuation ideals. We may take $A=A_0^6$, so that $W=A/\bar A$ and $(A,\bar A)=1$. With $\Phi_m(X,Y)=Y^d\Phi_m(X/Y)$ define
$$
        U_m=\omega^{-d/2}\Phi_m(\omega A,\bar A),\qquad
        V_m=\omega^{-d/2}\Phi_m(\omega\bar A,A).
$$
They are integral. Reciprocity and homogeneity of the cyclotomic polynomial give
$\overline{\Phi_m(\omega A,\bar A)}=\omega^{-d}\Phi_m(\omega A,\bar A)$, and the same proof applies to the other factor. This proves rationality and gives (2). Nontorsion excludes zero. The generator $A_0$ is unique up to a sixth root of unity, so passing to its sixth power fixes $A$ for a given choice of sixth root. Changing the latter by a sixth root merely changes $v$ and leaves its positive ideal unchanged. In particular these are signed integers with a specified common normalization.

If just one of $A,\bar A$ is a nonunit at a finite place, the leading and constant coefficients of $\Phi_m$ are units, and both displayed forms are units. At places over $p\mid m$, (1) gives $W=1$ in the residue field. In characteristic $p$ the roots of $\Phi_m$ have order $m/p^{b_p}$, which is prime to three. The element $\omega$ has order three there. At the place over $3$, $\omega$ reduces to one and the unit $W$ reduces to $\pm1$. Neither is of order $m$. This proves the assertions at all these places.

At any remaining unit place $\lambda$, $\ell\nmid3m$, the two root sets are disjoint and separable. The numerator detects $W\in\omega^{-1}\mu_m^{\rm prim}$ and the denominator detects $W\in\omega\mu_m^{\rm prim}$ after reduction. Their union consists of all elements of exact order $3m$. At a contributing $\lambda$ the multiplicity of its factor equals $v_\lambda(W^{3m}-1)$, with $v_\lambda(\ell)=1$, since the other linear factors are units over an unramified splitting field. Both factors are rational, so the signs of the assigned factors agree at conjugate places when expressed with the conjugate $\omega$ there. The relevant torus has order $\ell-1$ at split $\ell$ and $\ell+1$ at inert $\ell$. This proves the prime support, coprimality and the common congruence class rule for each prime in either integer. Extending this rule multiplicatively, also to a negative integer using $\chi_{-3}(-1)=-1$, gives $U_m\equiv\chi_{-3}(U_m)$ and $V_m\equiv\chi_{-3}(V_m)\pmod {3m}$. Their residues at $3$ agree by the definitions, hence the signs agree.

### The same local multiplier at every marked prime

For $D\mid P$ write $a_D=BD$ and $\mu_D=\mu(P/D)$. The exact product formula
$\Phi_m(t)=\prod_{D\mid P}(t^{a_D}-1)^{\mu_D}$ has $\sum_D\mu_Da_D=d$. Write $u=\log_p W$ so $W=\exp u$. Each $\omega^{a_D}-1$ is a $p$-adic unit. The logarithm of the local quotient belonging to $D$ is
$$
 \log_p\frac{\omega^{a_D}\exp(a_Du)-1}
                  {\omega^{a_D}\exp(-a_Du)-1}.
$$
The quotient is one at $u=0$. Subtracting $a_Du$ for each weighted term incorporates the monomial $W^{-d}$. The remaining germ is odd. Its linear coefficient in $a_Du$ is $(\omega^{a_D}+1)/(\omega^{a_D}-1)=\chi_{-3}(a_D)g$. At a local argument $v$ of valuation $t\ge1$ its error after the linear term belongs to $p^{3t}\mathcal O_{K,p}$. Indeed the $k$th derivative at zero of $\log((\eta\exp v-1)/(\eta-1))$ is integral for $\eta=\omega,\bar\omega$ and $k\ge1$: use iterations of $X\,d/dX$ on $X/(X-1)$ at $\eta$. The next odd $k$ is three and $kt-v_p(k!)\ge3t$ for every odd $k\ge3$ at $p\ge11$. Summing gives (3) because
$$
 \sum_{D\mid P}\mu_D a_D\chi_{-3}(a_D)
   =B\chi_{-3}(B)\prod_{r\mid P}(-r-1)=k_m .
$$
In particular $v_p(k_m)=b_p-1$. Since $Z_m(W)\equiv1\bmod p$ and $v_p(u)\ge j$, exponentiating (3) and using (1) gives
$$
 Z_m(W)-1\equiv g k_m(-p)^jK_{p,j}C_{q,p}\pmod {p^{b_p-1+2j}}.
$$
Now $V_m\equiv\epsilon\bmod p^{b_p}$ and $v_p(Z_m(W)-1)\ge b_p-1+j$. Multiplication by $V_m$ and division by $B$ prove the exact valuation at $11$ and, when $b_p\ge j$, (4).

### Size of these same two integers

For a fixed physical shell and fixed set $R$, let the $b_p$ vary. Since $(A,\bar A)=1$, $h(W)=\log|A|$ at the complex embedding. For either orientation the logarithm of the absolute value of its integer is
$$
     d\,h(W)+O_{W,R}(\log(2m)).
$$
Indeed each of $\omega W,\omega/W$ is a fixed algebraic nontorsion number of complex absolute value one. The usual lower bound for a nonzero linear form in their complex logarithm and $\log(-1)$ gives $|(\omega W)^{a}-1|,|(\omega/W)^{a}-1|\gg_W (2a)^{-C_W}$. The upper bound is two. Use the $2^{|R|}$ terms of the displayed Möbius formula. Thus even though the supporting primes on both sides have a prescribed Frobenius sign simultaneously at every marked prime, the actual integers have a leading size $d\,h(W)$. The local identities imply the usual finiteness test already given by (1). They leave open the required nonvanishing for infinitely many distinct primes.

[Baker and Wüstholz, “Logarithmic forms and group varieties”, J. Reine Angew. Math. 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19).
