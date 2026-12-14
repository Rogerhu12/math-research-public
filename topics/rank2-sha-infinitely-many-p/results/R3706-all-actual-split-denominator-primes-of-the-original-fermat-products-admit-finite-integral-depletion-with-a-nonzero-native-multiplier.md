# R3706 — All actual split denominator primes of the original Fermat products admit finite integral depletion with a nonzero native multiplier

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-all-actual-split-denominator-primes-of-the-original-fermat-products-admit-finite-integral-depletion-with-a-nonzero-native-multiplier.md)。以下保留全部证明正文。

# All actual split denominator primes of the original Fermat products admit finite integral depletion with a nonzero native multiplier

For $q=19,37$ write $W=W_q$ for the [fixed norm-one product](../notes/2026-12-14-one-fixed-norm-one-sequence-for-each-original-fermat-cubic-and-the-all-depth-inert-supercongruences-equivalent-to-vanishing-of-its-rubin-quadratic-coefficient.md) in $K=\mathbf Q(\sqrt{-3})$. Its possible denominator primes are $q$ and the split primes $s=\pi\bar\pi\ne q$ with $\kappa=\nu_q((\pi/\bar\pi)_1)\ne1$, by the [valuation support theorem](../notes/2026-12-14-a-fixed-full-rank-matrix-of-original-fermat-norm-one-products-with-four-native-divisibility-digits-per-inert-row-factor.md). At each such $s$, including the old prime $q$, there is a finite integral correspondence removing both $s$-divisibility conditions from the input coordinates and retaining the original inert Rubin quadratic test. The resulting global algebraic sequence is a unit at the specified place. Any fixed finite set of actual denominator primes can be treated simultaneously. The construction gives an exact affine law for each possible denominator valuation along its own dilation powers.

The split-prime [fixed weight-two realization and depletion formula](../notes/2026-12-14-one-fixed-weight-two-ell-adic-form-retains-the-original-fermat-supercongruences-after-complete-split-prime-depletion.md) already treats an auxiliary $\pi$ that is one in the old ray and realizes its ordinary local logarithms. Here the nontrivial cubic rotation contributes an additional angular term. Its cancellation, and the separate old-prime formula, are needed for actual denominator primes.

## Every split prime with nontrivial old cubic character

For $(n,s)=1$ put $M_j=W(s^jn)$ and write $E_j$ for its defining product restricted by $s\nmid Na\,Nb$. For $n\not\equiv1\bmod3$ both definitions give one. Otherwise, for every $j\ge6$,
$$
               M_jM_{j-3}^{-2}M_{j-6}
                       =E_jE_{j-1}E_{j-3}^{-1}E_{j-4}^{-1}.             \tag{1}
$$
In particular $v_\pi M_{3t+r}$ is an affine function of the integer $t\ge0$, for each $r=0,1,2$. This determines the valuation for arbitrary $j$ from its six initial values, with no local logarithm or choice of numerical phase.

Write $\delta=\sqrt{-3}$, $\Lambda=\pi/\bar\pi$ and $\kappa=\omega^\epsilon$ with $\epsilon=\pm1$, using the marked $\omega$ of the fixed sequence. Let $Y_j$ be the sum of $2\phi(\beta_3^{-1})\nu_q(\ker\beta)$ over the same $s$-depleted raw shell. Omit horizontal and zero kernels throughout. The sum $Y_j$ is an ordinary integer: right multiplication by $J$ preserves the depletion and $\phi$, and pairs the cubic character with its conjugate. The corresponding *full* undepleted scalar sum is zero at every index. For indices prime to $q$ this follows from the old toric vanishing at $q$ and the good Hecke action. More generally zero reduction at $q$ is discarded and the nonhorizontal first-direction character at $q$ lifts to any deeper primitive sphere. Its total is the old Hecke polynomial multiple of the same zero period, as verified below. Indices divisible by 3 may be omitted from the statement and all applications.

Use additive brackets for elements of the abelian group $K^\times$ in the counting proof. Lift each angular and scalar weight as an integer. For $Na+Nb=qs^j n$ with $\min(v_sNa,v_sNb)=t<j$ one necessarily has $v_sNa=v_sNb=t$. Remove the exact prime and conjugate prime factors from each coordinate. The possibilities above a fixed depleted pair $(a_0,b_0)$ are
$$
        a=\pi^r\bar\pi^{t-r}a_0,\qquad
        b=\pi^u\bar\pi^{t-u}b_0,\qquad 0\le r,u\le t .
$$
The old norm shape and its scalar are unchanged, since $s$ is prime to three and both norms have been scaled equally. The kernel slope at $q$ is multiplied by $\Lambda_1^{u-r}$; this also holds using the second row when the first row vanishes. The new argument is precisely $v_0\Lambda^{2(u-r)}$. Put
$$
 h_t=\sum_{r,u=0}^t\kappa^{u-r},\qquad
 c_t=\frac4\delta\sum_{r,u=0}^t(u-r)\kappa^{u-r}.
$$
Here $h_t$ is $1,1,0$ periodically. The signed bracket contribution is
$$
                      h_t [E_{j-t}]+c_tY_{j-t}[\Lambda].                \tag{2}
$$
Indeed the coefficient of $[v_0]$ is $h_t$ times the original antisymmetric color. In the coefficient of $[\Lambda]$, the sum weighted by $u-r$ is purely imaginary, so it pairs with $\nu_0+\bar\nu_0$; summing over base pairs gives the rational mass $Y_{j-t}$ and the factor four displayed above. This argument uses integer exponents and retains possible roots of unity in (1).

For the remaining pairs write $v_sNa=j+\alpha$, $v_sNb=j+\beta$. After dividing the two norms by $s^j$ there are only finitely many base shapes, of total $qn$, independent of $j$. Fix the parts $a_*,b_*$ prime to $s$, with their units retained, and take as base the genuine quaternion with coordinates $\bar\pi^\alpha a_*,\bar\pi^\beta b_*$. Up to common left multiplication by $\bar\pi^j$, its two coordinates are changed by $\Lambda^r,\Lambda^u$ with $0\le r\le j+\alpha$, $0\le u\le j+\beta$. The old scalar and whether the kernel is active are constant within this group. The cubic phase again rotates by $\kappa^{u-r}$, and the argument changes by $\Lambda^{2(u-r)}$. The scalar tail summed over these groups is exactly periodic of period three: both endpoint geometric sums at $\kappa$ and $\kappa^{-1}$ depend only on $j\bmod3$. The angular bracket tail, including the new $\Lambda$ exponent, is affine on each class modulo three. To see the latter statement apply $u\,d/du$ to the product of geometric sums at an indeterminate $u$ and then set $u=\kappa$; the denominators $1-\kappa^{\pm1}$ are nonzero, and each derivative of an endpoint is linear on a residue class. The same count at $j=0$ consists entirely of the tail.

Let $Z$ record $j$. For the series of depleted masses and brackets use zero constant coefficient and the true $Y_j,E_j$ for $j\ge1$. The finite geometric sum before evaluation gives
$$
 h(z;Z)=\frac{1+Z}{(1-Z)(1-zZ)(1-z^{-1}Z)},\quad
 h(\kappa;Z)=\frac{1+Z}{1-Z^3},\quad
 c(Z)=\frac{4\epsilon Z(1+Z)(1-Z)}{(1-Z^3)^2}.
$$
The last equality is $4z\,\partial_z h/\delta$ at $z=\kappa$. The zero full scalar mass now gives $0=h(\kappa;Z)Y(Z)+P_2(Z)/(1-Z^3)$, where $\deg P_2\le2$. Thus $(1+Z)Y(Z)=-P_2(Z)$. The full angular identity is
$$
 [M](Z)=h(\kappa;Z)[E](Z)+c(Z)Y(Z)[\Lambda]+
                                      \frac{P_5(Z)}{(1-Z^3)^2}
$$
with $\deg P_5\le5$ for the tail of brackets. Multiply by $(1-Z^3)^2$. The numerator of the middle term now has degree at most four, because the factor $1+Z$ cancels the entire possible alternating mass. Comparison in all degrees $j\ge6$ proves (1). All generating comparisons may be made by integer finite differences in each degree.

## The actual old denominator prime

For $(n,q)=1$, now put $M_j=W(q^j n)$ and let $E_j$ retain $q\nmid Na\,Nb$. For $j\ge1$,
$$                        M_j/M_{j-1}=E_jE_{j-1}.                        \tag{3}
$$
In particular $v_{\mathfrak q}W(q^j n)$ is independent of $j\ge0$ at both primes over $q$. To prove (3), nonzero reduction is required at $q$. Every contributing quaternion has rank one there and a nonaxial kernel. Its two norm coordinates are units at $q$ exactly when its image is also nonaxial: in a rank-one matrix with nonaxial kernel, each nonzero row has both entries nonzero. An axial image therefore puts both coordinates in one of the two prime ideals over $q$. Globally the quaternion has a unique corresponding left factor $\pi_q$ or $\bar\pi_q$ of norm $q$, after generators are fixed. Removing it leaves a primitive quaternion on the preceding shell. For $j\ge1$ the latter is still of rank one at $q$ and the kernel is unchanged. From a nonaxial image on the preceding shell, both left factors are permitted, and from an axial image precisely one is permitted: the other kills the matrix. Common left multiplication by a $K$-scalar leaves $v=b\bar a/(\bar b a)$ unchanged and preserves the old scalar by the $K_3^\times$ invariance of its toric vector. Each product over the omitted terminal axes is therefore $M_{j-1}E_{j-1}$, proving (3) for the raw elements including all multiplicities.

For use at the inert study prime recall the old multiplier at $q^j$. At a fixed $p^k$ kernel, factoring the two relatively prime parts on the left or right identifies the primitive $q^{j+1}$ labels with the radius-$j+1$ sphere, and the original cubic color with the prescribed first direction in the original coordinate. More explicitly take $\beta=h b_0$ with $N h=q^{j+1}$ and $N b_0=p^k n$ prime to $q$. For a fixed $b_0$, the first direction for $h$ is the image under $b_0$ of the original direction, a bijection of the $q+1$ labels, including the two discarded axes after transport. The transported old coefficient $h\mapsto\phi((h b_0)_3^{-1})$ has adjacency eigenvalue $a_q(f_0)$. Above any chosen first vertex, summation of forward descendants at distance $j$ gives $a_{q^j}(f_0)$ times its value, minus $a_{q^{j-1}}(f_0)$ times the root value. This follows from the adjacency recurrence with $q$ outward neighbors and begins at $j=1$ with $a_q$ times the first value minus the root. The root term vanishes under the sum of the nontrivial cubic character over the off-axis directions. The $p$ kernel is unchanged throughout, since all $h$ are $p$-units. Thus all old marked masses and primitive logarithms acquire exactly the multiplier $a_{q^j}(f_0)$ relative to the radius-one $q$ shell. In particular (3) at $j=1$ gives nonzero native multiplier $a_q(f_0)-1$, equal to $-8$ at 19 and $10$ at 37.

## Preserving the whole inert criterion under any fixed finite deletion

For $s\ne q$ let $a_j=a_{s^j}(f_0)$ and choose $J_s=6$ or $7$ with
$$                     k_s=a_{J_s}-2a_{J_s-3}+a_{J_s-6}\ne0.           \tag{4}
$$
At least one works: the two distinct roots of $T^2-a_sT+s$ at a good split prime are conjugate CM generators of absolute value $\sqrt s>1$. In the expression for $a_j$ both exponential coefficients are nonzero, and applying $(1-Z^3)^2$ multiplies each by a nonzero factor with $Z$ acting as inverse root. Two consecutive zero values of the resulting recurrence would make both exponential coefficients zero. Use $J_q=1,\ k_q=a_q(f_0)-1$ at $q$ itself.

For one such $s$, take the right side of (1) at $j=J_s$, or of (3) at $j=1$. The all-depth inert logarithmic comparison for the left side multiplies its original right side by $k_s$ for $s\ne q$, using the Hecke multiplier at $s$; the preceding paragraph proves the analogue for $s=q$. All quotients on the undepleted side have tame residue one. Thus the depleted finite combination has exactly the same vanishing criterion across all depths, away from the fixed factors of $k_s$ (and even at these factors after taking sufficiently high depth).

For clarity, simultaneous deletions need a scalar as well as an angular statement. At $q$, (3) holds also for the cubic scalar sum in additive notation; the transformed depleted mass is still zero. At each subsequent $s$ use on the depleted side the linear combination $(1+Z)(1-Z^3)Y$ in degree $J_s$. It is zero since $(1+Z)Y=-P_2$. The transformed pair thus again has zero full cubic scalar mass. The proof by prime-factor stripping at the next prime applies to these finite linear combinations: multiplication by elements supported at the new prime leaves every previous unit-coordinate restriction intact. The shifts at distinct primes commute, and at indices prime to the fixed set the good Hecke eigenvalues multiply. Induction yields an explicit product of shells depleted at all primes in any given finite set $S$ of possible denominator primes, with native multiplier $\prod_{s\in S}k_s\ne0$. The degree multipliers on these shells divide $q\prod_{s\in S,\,s\ne q}s^{J_s}$ if $q$ is included, with the factor $q$ omitted otherwise. Hence the resulting sequence has zero valuation at both places above each deleted prime, while its other denominator primes can still grow with the chosen set and the input index. This finite transfer does not provide the strict rational denominator bound required for the full-rank determinant.

A separate [public Actions check](https://github.com/Rogerhu12/math-research-public/actions/runs/49311870396) verifies the normalization of the original all-depth input at its first depth. The [script](../scripts/verify_fermat_anti_cubic_norm_one_and_toric_moment.py) at commit aa9d0305f7f8644366d74d3cfeda250467b12d86 compares the direct primitive product in $K/p^2$ with a separately enumerated proper ring class moment in $K/p$. With $\gamma=1+p\delta\bmod p^2$ it verifies $(V_1-1)/p=288D_{q,1}$ in both coordinates at $p=11,17,23$ for both original rows; all six moments are nonzero. The direct coefficients of $\delta$ at $(q=19,q=37)$ are $(7,4),(7,4),(19,8)$ respectively. It independently verifies the reciprocal norm-seven initial values. The script SHA-256 is 3d3c3d6ae0d17fd9f402c79adb49a467bf40fcf6a1f1ba8122eada2123b92341 and its six-line stdout SHA-256 is 53878167a9b6cc262c06e4d61ad1ba865172ac762a3a5336c140a7ae09368890.
