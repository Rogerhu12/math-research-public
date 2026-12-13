# R2863 — The nonstrong native prime layer of the fixed global sequence and an unbounded rank of rational correction factors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-nonstrong-native-prime-layer-of-the-fixed-global-sequence-and-an-unbounded-rank-of-rational-correction-factors.md)。以下保留全部证明正文。

# The nonstrong native prime layer of the fixed global sequence and an unbounded rank of rational correction factors

Let $K=\mathbf Q(\sqrt{-3})$, $M=720$, and keep the fixed original table $w(a,b)$ and the norm-one elements $Q_n$ of [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). Write $B=E_{2025}$ and $a^*(m)=a_m(B)$ for $m\equiv1\bmod M$, zero otherwise. Consider a split prime $l=\beta\bar\beta$ with $l\equiv1\bmod M$, $\beta$ primary, and $y=\beta\bmod M$. Only $Ny=1$ is required; $y$ may be nonidentity and active as an exterior direction. Take one common integral clearing factor for the tables.

**The first layer.** On the prime shell $l$ the fixed table $w$ equals the original marked table of the [ordinary direction product](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). Thus $Q_l^2=Z_l^{12}\bmod\beta$ on the larger rational progression. At every $m<l$ define the old global constants
$$
 \begin{split}
 C_{m,y}&=\prod_{Na+Nb=m,\ ab\ne0}(b/a)^{w(\bar y a,\bar y b)},\\
 D_{m,y}&=\prod_{Na+Nb=m,\ ab\ne0}(b/a)^{w(\bar y a,yb)},\qquad
 V_{m,y}=N_{K/\mathbf Q}C_{m,y}>0 .
 \end{split}
$$
Here only the indicated residues enter the weights. The actual $Q_{lm}$ is a unit at both primes above $l$, and
$$
               Q_{lm}^2\;\frac{\bar D_{m,y}}{D_{m,y}}\;V_{m,y}
                      = Z_l^{12a^*(m)} \pmod\beta .                           \tag{1}
$$
For $y=1$, $V_{m,1}=1$ and $D_{m,1}=Q_m^2$.

**The rational factors really occur.** There is a fixed nonstrong primary norm-one type $y$, with an active first-power exterior column, and a sequence of actual strong prime cofactors $m_i$ such that the positive rational numbers $V_{m_i,y}$ are multiplicatively independent. More precisely each successively has a fresh rational prime with one fixed nonzero valuation, not dividing the preceding rational numbers. Thus their classes are independent modulo $t$th powers for every prime $t$ outside one fixed finite set, at every finite truncation.

For example, fix any sufficiently large $t$ for which the original usual $\Sha(E_{225}/\mathbf Q)[t^\infty]$ is infinite. At arbitrarily many of these cofactors simultaneously, a positive density of native $l$ with old type $y$ and $t\mid l-1$ realize arbitrarily prescribed residues $\ell_l(Q_{lm_i}^2)$ modulo $t$ in compatible markings. All the norm-one factors $D_{m_i,y}/\bar D_{m_i,y}$ can be required to read zero there. These uncorrected nonzero composite readings come from the rational factors in (1); the corrected readings can still vanish.

## Two old scalar actions and the four distributions at $l$

With the notation of the two differences write $F(T)=(\mathcal W(T)S)(0)$, where $T=D(a,b)$ is the usual quaternion matrix. The actual prime reading before the integer trace is $(\beta/\alpha_B)V(a,b;\beta)$ with $V=(\mathcal W(T/\beta)S)(0)$. At this old type the scalar $\mathcal W(y^{-1}I)$ acts on $S$ by $\varepsilon_B(y)$, by (6) of the two differences; it commutes with $\mathcal W(T)$. Since $\alpha_B=\beta\varepsilon_B(y)$, the factor cancels exactly. This gives the fixed $w$ on norm $l$. The same calculation with $y^{-r}$ applies on primitive unit lines of prime-power norm $l^r$ whenever needed.

At norm $lm$, the full product of the slopes on primitive unit lines, with weight $w$, is $Z_l^{12a^*(m)}$. Indeed fix one norm-$l$ generator $D_j$ of the right ideal for line $(1,j)$. The matrices of norm $lm$ with this line are $D_jD'$ for the matrices of norm $m$, including all their unit multiples. Their reduced image is the specified line because $l\nmid m$. Apply the old Hecke identity (5) of the two differences at $D_j$ and the prime marking just proved.

To compute the global product, write $P_0$ for the contribution to $Q_{lm}^2$ from both norms prime to $l$, using its formula in terms of $b/a$. If either norm is divisible by $l$, so is the other. As $m<l$, both valuations then equal one, and the norm equation after division is $Na+Nb=m$. There are four independent assignments of $\beta,\bar\beta$ to the two coordinates. The same-factor assignments supply $C=C_{m,y}$ and $\bar C^{-1}$, by the skewness under simultaneous conjugation. The two opposite assignments supply $D=D_{m,y}$ and $\bar D^{-1}$, with an additional power of $\gamma_l=\beta/\bar\beta$ whose exponent is
$$
          \sum_{Na+Nb=m}\big(w(\bar y a,yb)-w(ya,\bar y b)\big).
$$
Both sums are zero. Indeed these two weights are given by left multiplication of $D(a,b)$ by $D(\bar y,0)$ and $D(y,0)$ respectively, since $Ny=1$. The Hecke identity at these old arguments has the axis weight as factor, and it vanishes; the fixed table is supported where both coordinates are units at five. Including or deleting the axes of the norm-$m$ enumeration makes no difference. It follows that $Q_{lm}^2=P_0(C/\bar C)(D/\bar D)$, with all factors units above $l$.

For the primitive unit-line product, the both-unit terms again give $P_0$. In the two same-factor assignments, the first unit column for the $\bar\beta,\bar\beta$ assignment reads $b/a$, and the second for $\beta,\beta$ reads $-\bar a/\bar b$. Their weighted products both give $C$ after conjugation and reindexing. The sign contributes one because the same-rotation weight is skew under exchange. The opposite assignments have an axis as line at $l$ and do not occur. Thus the primitive unit-line product is $P_0 C^2$ modulo $\beta$, proving (1).

## A nonzero even contribution at a distinguished rational prime

Take $y$ equal to the identity away from three and in the deepest norm-one subgroup $1+(\sqrt{-3})^3c\bmod9$ at three, with $\Omega(y)$ a primitive cube root. Here $\Omega$ is the fixed ratio of unary characters in [the old angular decomposition](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md). Its two characters $\theta_2,\theta_6$ are trivial on this subgroup. On the branch $\sqrt{-3}\mid a$, rotation of $b$ by $y$ multiplies each actual component of $F$ by $\Omega(y)$; rotating $a$ by $y$ has factor one.

Take the active row $(a_0,b_0)$ from [the first shell](../notes/2026-12-11-the-first-ordinary-logarithmic-coefficient-and-nonvanishing-after-every-finite-difference.md), with $a_0=12$ or $4\sqrt{-3}$. Write $h_0=Na_0$. The elements of norm $h_0$ are its associates, $\bar a_0=\pm a_0$, and $b_0$ is an old unit. Choose $b'_0=y^j b_0$ as old residue so that $z=F(D(a_0,b'_0))$ has nonzero real part. Such a $j$ exists because the three phases $\Omega(y)^j$ rotate a nonzero complex number. All values depend only on residues. The old swapped-line conjugation law and invariance under the separate global units give $F(D(a_0,\bar b'_0))=\bar z$. Therefore the fixed integer
$$
  W=w(\bar y a_0,\bar y b'_0)+w(\bar y a_0,\bar y\bar b'_0)
     =d_0\,\operatorname{Tr}_{K/\mathbf Q}\!
          \left(\sqrt{-3}\,\Omega(\bar y)(z+\bar z)\right)
$$
is nonzero, where $d_0$ is the fixed normalization. The same sum is obtained by rotating only the second coordinate by $\bar y$. Thus $\bar y$, and also $y$ by conjugation, has an active first-power exterior column: use $Na=h_0$, and for the second norm use a split prime with generator in the $b'_0$ class.

Choose rational primes $r,\ell',m$ with
$$
       m=h_0r+\ell',\qquad m/2<\ell'<m,\qquad
       \pi_r\equiv\pi_m\equiv1\bmod M,\qquad \beta_{\ell'}\equiv b'_0\bmod M .
$$
There are such triples of arbitrarily large scale, with $\ell'$ and $r$ in disjoint fixed proportional intervals. Here are the analytic and local details. Use [Kane's Theorem 2 and its Fourier approximation in Section 6](https://cseweb.ucsd.edu/~dakane/chebGold.pdf) for the three prime variables with coefficients $1,-h_0,-1$ and right side zero. One may use fixed proportional boxes: the prime sums in intervals are differences of the two endpoint exponential sums, each with the same $O_A(X/\log^A X)$ replacement for lengths comparable to $X$; the integral and sieve model restrict to the box in exactly the same way. Take $\ell'\asymp X$ and $r$ in a sufficiently small fixed positive multiple of $X$, with an interval for $m$ containing this open real range. The real density is positive. For the finite abelian conductor restrictions at the old primes, use local generator norms $1,1$ for $m,r$ and $1-h_0$ for $\ell'$. The last can be realized by a lift of $b'_0$ since $Nb'_0\equiv1-h_0\bmod720$; unit norms lift on principal units at two and five, and taking a rational square root on principal units suffices at three. These norm choices give the required Frobenius projections to the maximal abelian subfield at all conductor precisions by local reciprocity, or by adjoining the corresponding cyclotomic congruences to the old ray conditions. Outside the old primes there is a unit solution to the one linear equation modulo every prime, choosing nonzero $m,r,\ell'$ and avoiding the single additional forbidden class whenever it occurs. The finitely many prime divisors of $h_0$ allow $m=\ell'$ modulo that prime. The resulting nonsingular local product is positive, since its good factors are $1+O(p^{-2})$. This proves the assertion by the cited theorem.

In $V_{m,y}$ only terms having second norm $\ell'$ or first norm $\ell'$ can contribute at that rational prime because $\ell'>m/2$. The second-norm terms use the twelve associates of $a_0\pi_r$ and $a_0\bar\pi_r$ in the first slot, and the six associates of each orientation of $\ell'$ in the second. Exchange of the slots doubles the result in the norm of the ratio. Consequently $v_{\ell'}V_{m,y}=144W\ne0$. All rational supports of $V_{m,y}$ are at most $m$. Successively taking the next $\ell'$ larger than all preceding $m$ gives the asserted triangular minors with fixed diagonal.

## Prescribing the raw readings

Exclude the fixed primes of $144W$, the old exclusions in the direction theorem, and any primes dividing the degree of the fixed old ray field. The rational $V_{m_i,y}$ have independent classes modulo $t$th powers by the triangular minors. These classes are fixed by conjugation. All the $D_{m_i,y}/\bar D_{m_i,y}$ lie in the negative eigenspace on $K^\times/K^{\times t}$ and thus add no relation among the rational classes. Independence is preserved over the old and $t$-ray fields and $\mu_t$, since the old degree is prime to $t$ and the $t$-ray group of $K$, of class number one, has prime-to-$t$ order.

Prescribe the old primary class $y$ for $\beta_l$ and a norm-one unit modulo $t$ with $a_l(E_{225})-\delta_l-\bar\delta_l\ne0\bmod t$ ($\delta_l$ is the fixed cubic twist value on this old class). The excluded trace equation in the split or inert norm-one torus cuts out at most two points, since it prescribes both trace and norm of the marked CM multiplier. Thus an allowed unit exists for all sufficiently large $t$. These choices force $l\equiv1\bmod t$ and are compatible by the Chinese remainder theorem. Over this base the independent Kummer fiber permits arbitrary prescribed indices of the rational $V_{m_i,y}$ and zero indices on the norm-one factors, with one marking of $\mu_t$; lift the chosen Frobenius in the finite Kummer extension and apply Chebotarev over $K$. We can take $l$ larger than every selected cofactor. Under the stated infinite-primary hypothesis $Z_l^*$ has trivial $t$-part, and the star exponent is a unit modulo $t$. Formula (1) now gives exactly the claimed arbitrary raw readings. There remains a rational correction at an active native prime even on cofactor rows for which the uncorrected reading is nonzero.
