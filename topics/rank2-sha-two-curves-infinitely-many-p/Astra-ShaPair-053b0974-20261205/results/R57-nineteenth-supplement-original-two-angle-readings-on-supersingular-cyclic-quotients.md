# R57. Nineteenth supplement: the original two-angle readings on supersingular cyclic quotients

**Status: proved intermediate result.** This identifies the specified original scalars with finite weighted evaluations. Their nonvanishing for infinitely many study primes remains unproved.

Let $E=E_{137}$, $d=137$, and $\omega=dx/(2y)$. Keep the common Gaussian old kernel $E[F]$, $F=f_1\cdot219$, its labeling $t\mapsto T_t$, the normalized Robert function $g=g_+$, and $\sigma$ from the [twelfth supplement](R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md). Put
$
 g_1=g\,\sigma g,\qquad g_2=g/\sigma g,\qquad H_j=(dg_j/g_j)/\omega,
 \qquad w_j(T)=\operatorname{ord}_T g_j .
$
Thus a pole of $H_j$ at $T$ has differential residue $w_j(T)$, with the indicated sign. Both divisors have degree and group sum zero. A marking $b$ below transports the entire old group with these fixed weights. It can be specified by a full prime-to-study level $N$ with $N/F\in\mathbf Z[i]$, for instance $N=4\cdot137\cdot219$, retaining the determinant of the transported marking. In particular the Weil pairing of the full transported marking is the original pairing raised to the degree of the isogeny; for the double quotient below this degree is $s\ell$. No identification with a different determinant component is made while holding its labels fixed. For any marked curve define
$
 G_j(E',\omega',b)=\left.\frac{dg_{j,b}/g_{j,b}}{\omega'}\right|_O,
 \qquad \operatorname{div}g_{j,b}=\sum_{T\in E[F]}w_j(T)[b(T)],
 \qquad g_{j,b}(O)=1 .
$
The group-sum condition gives principality, and $O$ is outside the support. All these evaluations extend at good reduction away from the old level: the horizontal divisor remains disjoint from $O$; normalization there removes the vertical multiple of the irreducible good fibre.

Let $s,\ell$ be distinct original inert primes on the ray $q\equiv-1\bmod1244$, let $p\ne s,\ell$ be an allowed odd study prime, and let $m=p^a\mid(s+1,\ell+1)$. For $L\in\mathbf P(E[q])$, let $J_q(L)$ be the centered integer lift of the genuine projective angle $j_q(P)$ for $0\ne P\in L$, with the positive Artin convention in the twelfth supplement. Each digit occurs $(q+1)/m$ times, and $\sum_LJ_q(L)=0$ in $\mathbf Z$. For each pair $L,L'$ of respective orders $s,\ell$, put $\pi:E\to E'=E/(L+L')$, $\pi^*\omega'=\omega$, and $b=\pi|_{E[F]}$. Then the centered-lift numerator is exactly
$
 V_j(O):=\sum_{P\in E[s]^\times,\,Q\in E[\ell]^\times}
       J_s(\langle P\rangle)J_\ell(\langle Q\rangle)H_j(P+Q)
   =\sum_{L,L'}J_s(L)J_\ell(L')\,G_j(E',\omega',b).                 \tag{1}
$
Indeed the pullback of $g_{j,b}$ and $\prod_{R\in\ker\pi}g_j(Z+R)$ have identical divisors. Logarithmic differentiation gives $\sum_R H_j(Z+R)$ and then its value at $O$. Adding zero to each line on the left of (1) gives terms with a missing coordinate multiplied by the centered total zero. This uses the ordinary subgroup norm, as in the earlier single-cyclic comparison ([Astra-TwoSha-421b40c0 R29](../../Astra-TwoSha-421b40c0-20261203/results/R29-original-robert-divisor-and-zero-moving-hecke-trace.md), blob `1d904222d6a3a44d83fa16504fcf40248573c11e`); there is no division by $q-1$ or by a deck order. Modulo $m$, (1) equals $2Fs\ell\, e_1\epsilon_m\mathscr H_{137}$ and $2rFs\ell\,e_2\epsilon_m\mathscr H_{219}$, respectively, where $r=\sqrt{137/219}$ and $e_j=\prod_{\mathfrak l\mid(F/f_j)}(1-\psi_j(\mathfrak l)/\mathbf N\mathfrak l)$. This is the exact normalization of the twelfth supplement on the common differential.

Now suppose $p=4n+3\ge7$ is inert. Work over the geometric residue field and reduce the actual labeled prime-to-$p$ points. For each such target there is a unique odd rational function $\Xi_{E',\omega'}\in L(pO)$ with $d\Xi_{E',\omega'}=\omega'$. On the source this is the normalized R102 primitive. In the notation of [its explicit formula](R102-exact-endpoints-and-explicit-primitives-of-the-first-division-digit.md), write $C_n=4^{-n}\binom{2n}{n}$, $\Xi_1=-yh(x^2)$ on $y^2=x^3-x$, and transport by $\iota_d(x,y)=(x/d,y/d^{3/2})$. Thus $\Xi_E=d^{-1/2}\iota_d^*\Xi_1$. Define
$
 B_j(E',\omega',b)=\sum_T w_j(T)\Xi_{E',\omega'}(b(T)),
 \qquad c_d=-d^{(p+1)/2}C_n\in\mathbf F_p^\times .
$
In sums over $T$ only the support of $w_j$ is used. Reduction of the two genuine numerators in (1) satisfies
$
 \boxed{\displaystyle
 V_j(O)=
 \left(c_d\,s\ell\sum_{L,L'}J_s(L)J_\ell(L')\,B_j(E',\omega',b)\right)^p
 \quad\text{in }\overline{\mathbf F}_p .}                           \tag{2}
$
In particular the two original coefficients retain their different old weights and their actual line angles on the same quotients.

To prove (2), let $K$ be any of the prime-to-old, prime-to-$p$ finite kernels used above, $N_K=|K|$, and $H_K(Z)=\sum_{R\in K}H_j(Z+R)$. On the source in characteristic zero, $w_j([-p]T)=w_j(T)$, since the rational scalar $-p$ is $1\bmod4$ and prime to $F$. Equality of divisors and logarithmic differentiation give $\sum_{W\in E[p]}H_j(Z+W)=-p\,H_j([-p]Z)$. Since $[-p]$ permutes $K$, $\sum_W H_K(W)=-pH_K(O)$. Write $m_p=(D\psi_{p,d})/(p\psi_{p,d})$, where $D$ is dual to the specified $\omega$. In the residue theorem for $H_K\,d\log\psi_{p,d}$, the contribution from $E[p]$ is $\sum_W H_K(W)-p^2H_K(O)$, while the other contribution is $p\sum_{T,R}w_j(T)m_p(T-R)$. The two supports are disjoint. Consequently
$
 (1+p)H_K(O)=\sum_{T,R}^{*}w_j(T)m_p(T-R),                    \tag{3}
$
where the star means $T\in\operatorname{supp}w_j,\ R\in K$.
In R102 on $E_1$, $\psi_p\equiv-1$, $D((\psi_p+1)/p)=(C_n\Xi_1)^p$, hence $m_p\equiv-(C_n\Xi_1)^p$. Under $\iota_d$, the division-polynomial constant cancels and the derivation contributes $\sqrt d$. It follows that $m_p\equiv(c_d\Xi_E)^p$, integral at every point in (3). The factor $d^{(p+1)/2}$ comes from $\sqrt d(\sqrt d)^p$ and is independent of the square root. The sum $N_K^{-1}\sum_R\Xi_E(Z+R)$ descends to the quotient. It is odd, has a pole of order $p$ only at $O$, and its differential on the quotient is $\omega'$. Uniqueness follows because the difference of any two solutions is a $p$-th power whose root has at most one simple pole on an elliptic curve; the remaining constant is zero by oddness. Therefore the reduction of each single summand $G_j$ on the right of (1) equals $(N_K c_d B_j)^p$. Taking $K=L+L'$ gives (2).

For the unweighted sum at a good prime $q\ne p$, the same trace over $E'[q]$, with multiplication by $q$, gives
$
 \sum_{A\in\mathbf P(E'[q])}\Xi_{E'/A,\omega_A}(\pi_A Z)
        =\Xi_{E',\omega'}([q]Z)+\Xi_{E',\omega'}(Z).
$
Indeed the sum over all $q$-lines counts the zero point $q+1$ times and every other point once, and the normalized differential on the $[q]$-target is $\omega'/q$. As $w_j([q]T)=\chi_{-4}(q)w_j(T)$, this unweighted sum acts on $B_j$ by $1+\chi_{-4}(q)$; the unweighted characteristic-zero sum on $G_j$ has the additional factor $q$, by logarithmic differentiation. At the two inert primes the unweighted sums vanish. Formula (2) concerns the two specified weighted sums. Proving that one of them is nonzero for infinitely many study primes requires information on these particular weighted correspondences.
