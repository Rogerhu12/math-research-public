# R1741 — Every original elementary divisor from one actual relative point and all its odd tame moments

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-every-original-elementary-divisor-from-one-actual-relative-point-and-all-its-odd-tame-moments.md)。以下保留全部证明正文。

# Every original elementary divisor from one actual relative point and all its odd tame moments

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and the nonanomalous ordinary $p$ of [the relative double derivative theorem](../notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md). Put $T=\Sha(E/\mathbf Q)[p^\infty]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=2+\dim T[p]=2k+2$, with $k\ge1$. Write
$$
              T\simeq\bigoplus_{\nu=1}^k G(a_\nu)^2,\qquad
                  a_1\le\cdots\le a_k\le\infty ,
$$
where $G(a)=\mathbf Z/p^a$ at a finite length and $G(\infty)=\mathbf Q_p/\mathbf Z_p$. This uses the even corank and alternating pairing on the finite quotient. Set $a_{k+1}=\infty$, $s_0=0$, $s_i=\sum_{\nu=1}^i a_\nu$. Write
$$
 S_{\ge j}=\operatorname{im}\big(\operatorname{Sel}_{p^j}(E/\mathbf Q)\to S\big),
 \qquad S_{\ge\infty}=\bigcap_{j\ge1}S_{\ge j}
$$
using the usual projections. In particular $S_{\ge1}=S$.

Take the field $D/F$, tame depth $B\ge b+\lfloor\log_p(d+2b+2)\rfloor$, wild levels $m\ge a+b$ and relative point lattice $M_{m,a}$ as in that theorem at precision $b\ge1$. Use its integer sums
$$
 \mathcal M_{\mathbf j}(V)=
   \sum_{\mathbf u,h}
      \left\lfloor\frac{h}{p^a}\right\rfloor
       \prod_\nu {u_\nu\choose j_\nu}\,
              \boldsymbol\sigma^{\mathbf u}\gamma^h V
                \quad\bmod p^b E(L_m)
$$
on the same group $G_m=\operatorname{Gal}(L_m/F)$ with least nonnegative index representatives. Let $v_b$ denote the largest $t\le b$ for which the class is divisible by $p^t$ in that point quotient. For each sufficiently high $a$ and every $m\ge a+b$ one has, with $r_i=d-1-2i$,
$$
 \boxed{\qquad
     \min_{V\in M_{m,a},\,|\mathbf j|=r_i} v_b(\mathcal M_{\mathbf j}(V))
                       =\min(b,s_i),\qquad 0\le i\le k .
           \qquad}                                                  \tag{1}
$$
One **single actual point** $V$ attains all these minima at the respective orders. Whenever $s_i<b$, the order-$r_i$ moments for this point after division by $p^{s_i}$ and reduction modulo $p$ have Kummer span exactly
$$
                          \operatorname{res}_{L_m/F}S_{\ge a_{i+1}}.
                                                                    \tag{2}
$$
All the moments of the entire relative lattice at that order give the same span. Dividing a point class and reducing modulo $p$ is unambiguous since there is no $p$-torsion over $L_m$. These are ordinary Kummer classes, including in (2) the restriction of every surviving original finite direction.

The data thus read all finite partial sums up to truncation, with no additive common order from a chosen derivative system. As precision grows the successive differences up to the first infinite partial sum recover every finite elementary length. All subsequent lengths are infinite.

## Initial coefficients at each valuation

Use the wild division of the relative double derivative theorem. For every $V$ the weighted wild sum is minus the restriction of a tame kernel class with parameter vector $y$ at precision $b$. In the formal tame variables $X_i=(\sigma_i-\sigma_i^{-1})/2$, write $\mathfrak m$ for the variable ideal. In a graph chosen at coefficient precision $s>b+2\sum_{a_\nu<\infty} a_\nu+1$, the estimate (5) of [the codimension-three theorem](../notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md) gives
$$
              y=f C\bmod (p^b,\mathfrak m^{d+2})
$$
for an integral scalar series $C$ and the signed Pfaffian vector $f$ of the integral alternating lift. The positive block is $A+Q+\cdots$ with constant alternating block $A$, homogeneous quadratic $Q$, and the last column begins with the linear column $\ell$. By the elementary-divisor argument in [the integral moment calculation](../notes/2026-12-10-the-first-integral-split-moment-and-the-divisible-original-selmer-module-at-arbitrary-precision.md), take
$$
           A=\bigoplus_{a_\nu<\infty} p^{a_\nu}J_2\ \oplus\ 0 .
$$
In these coordinates $S_{\ge j}$ is spanned by the free coordinates and those in pairs of length at least $j$. Here we use the same auxiliary local basis when projecting coefficients to lower levels. The description follows directly by solving $p^{a_\nu}z=0\bmod p^j$ and projecting to level one, with the zero block representing the divisible part. We can and do take $s$ larger than all finite lengths under consideration.

To contribute to a positive component of $f$ in degree at most $r_i$, one must use the last column once and at least $i$ constant pairs. With $j$ constant pairs the degree is at least $1+2(k-j)$. The negative component uses no last column and needs at least $i+1$ constant pairs in this range. Therefore **every** coefficient through $r_i$ is divisible by $p^{\min(b,s_i)}$ at precision $b$, with all coefficients in lower degrees divisible by $p^{\min(b,s_i+1)}$. When $s_i$ is infinite there are too few nonzero pairs to reach the indicated range. The assertions hold also for $y$.

If $s_i<b$ the reduction after dividing the degree-$r_i$ coefficient by $p^{s_i}$ is supported on the positive side. For $f$ it is, up to one common unit and the choice of volume,
$$
          F_i=*\big(\Omega_i\wedge\ell\wedge Q^{[k-i]}\big),\qquad
                    \Omega_i=p^{-s_i}A^{[i]}\bmod p .                \tag{3}
$$
Here the alternating forms in (3) after reduction are on $S$, $\ell$ is treated as a row and the divided exterior powers are given by Pfaffians. For $i=0$ take $\Omega_0=1$. Expanding by which pairs use constants gives (3) integrally, with no factorial factor. Indeed terms with more constants vanish after division and reduction. With exactly $i$ constants, all other entries must be at their minimum possible degrees. For $y$ there is only the extra scalar $C(0)\bmod p$.

## The span, including all equal-length ties

For each nonzero row on $S$ the quadratic forms on its kernel run over a Zariski dense subset over $\bar k$ as the direction varies with that row fixed. This follows from the choice of the initial onto space and then the simultaneous surjective mixed differentials in the enlarged direction space, as in the codimension-three construction. The term $\ell\wedge Q^{[k-i]}$ only depends on the restriction to the kernel. Hence its **coefficients** span the entire exterior power $\bigwedge^{d-1-2i}S^\vee$. Indeed each decomposable form of that degree can be given by taking the first covector for $\ell$ and pairing the remaining covectors successively in a sum of simple alternating forms for $Q$. Linear vanishing of all coefficients would imply vanishing on those choices by density. Scalar extension detects the span, so this proof applies also when the degree exceeds the size of $k$.

It follows that the annihilator in $S^\vee$ of the coefficient span of (3) is precisely
$$
                   \{u\in S^\vee:u\wedge\Omega_i=0\} .               \tag{4}
$$
For $i=0$ it is zero. Otherwise put $a'=a_i$, $j=\#\{\nu:a_\nu<a'\}$, $c=\#\{\nu:a_\nu=a'\}$ and $t=i-j$. The form $\Omega_i$ is the volume on the $j$ smaller pairs wedged with the $t$-th divided power of the standard alternating form on the $c$ tied pairs. This is because exactly the products with the least total valuation survive. If $t=c$, (4) consists of all covectors on the first $i$ pairs. If $t<c$, (4) consists of just those on the first $j$ pairs. Indeed wedging a nonzero covector in the tied block with the divided power cannot vanish: take a nonzero coefficient on one basis vector and select $t$ complete pairs avoiding its pair. The resulting monomial has that coefficient up to sign with no competing term. A component outside the smaller and tied blocks survives independently. In either case the preannihilator of (4) in $S$ is exactly $S_{\ge a_{i+1}}$. This also holds for $i=0$, since every finite length is at least $a_1$.

## Reading point classes and simultaneous attainment

For each $i$ one may reduce at precision $\min(b,s_i)$ and use the vanishing of all coefficients through degree $r_i$. Multiplication by the binomial operators then gives zero in the full graph by the convolution and wraparound calculation of the relative double derivative theorem. Thus the point sums are divisible by this same power by Kummer injectivity (the bound at exponent zero is automatic). For $s_i<b$, work next modulo $p^{s_i+1}$. All lower terms still vanish, so the resulting vector is the group norm times the degree-$r_i$ coefficient up to sign. The latter belongs to $p^{s_i}$ times the residual coefficient space by (3). Under coefficient inclusion from the residual problem this is exactly the cohomology class of the divided point modulo $p$. Its membership in the span of (2) follows. These arguments take place in actual finite Selmer groups, without a requirement that graph kernels lift arbitrarily.

Finally choose a limiting Pfaffian in the full field $L_m$ as in the [wild point construction](../notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md), and take its difference by $\gamma^{p^a}-1$. The high wild character theorem makes that difference a completed relative point. At all large precisions in the convergent subsequence its wild division uses the projected Pfaffian itself, with $C=1$. The coefficient span just computed holds for every $i$ simultaneously, independently of which local basis was used. It passes to stabilized reductions. Replacing this one completed point by an integral relative point congruent modulo $p^b$ preserves every sum. Since each $S_{\ge a_{i+1}}$ contains the rational point plane and restriction is injective, some sum at each nontruncated order achieves the asserted minimum. This proves (1) and (2).
