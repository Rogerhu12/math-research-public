# A uniform external rank cost on every terminal plane containing the axis

Use the notation and hypotheses of [the higher rank alternative](R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md). In particular $a=p^{m-2}$, $n=p+1$, $d=n-j$, $G=\operatorname{Gal}(H_m/H_{m-1})$ is the additive trace-zero layer, and $Q_m$ is the free Mordell–Weil quotient by $S_{m-1}$. Let $P$ be any two-dimensional subgroup of $G$ containing the nonsplit axis. Put $R_m(P)=\operatorname{rank}Q_m-\operatorname{rank}Q_m^P$.

Take $m\ge4$ and set
$$
               A=a/p^2,\qquad
               N_0=A\big((d-1)(p-2)+j-7\big),\qquad k_0=N_0-a/p .
$$

**Theorem.** There is a common subspace $U_m^*\subset V_m$, containing $U_m$ of the higher rank alternative, with image $D_m^*$ in the relative Tate–Shafarevich group $D_m$, such that simultaneously for every $P$ as above
$$
 \frac{R_m(P)}{p-1}+\dim_{\mathbf F_p}(D_m/D_m^*)
      \ \ge\ \big(n(k_0-k_C-1)+|I_C|+|S_C|\big)w_N .                       \tag{1}
$$
The parenthesis is $(j+O(1))a/p$ uniformly in $m$, in particular positive. Here $k_C,I_C,S_C$ are the additive data at $m$ as in the higher rank alternative. The subspace $U_m^*$ is the preimage, under the invariant projection of that theorem, of the lower multiplicative classes passing the weakened depth test in §1 below. The result is a separate restriction for each plane. It does not add the rational ranks of the different planes.

## 1. The necessary depth over the preceding field

Every element of $V_m$ has a $G$-invariant representative in $B_m+\bar S_{m-1}$ by §5 of [the high additive test](R2119-the-high-additive-selmer-test-and-restriction-from-one-level-lower.md). Its projection modulo $\mu\bar S_{m-2}$ defines an injection into the multiplicative descents over $H_{m-1}$ modulo that old subspace by §2 of the higher rank alternative, without any finiteness condition at this stage. Moreover
$$
                 \bar S_{m-1}^P=\bar S_{m-1}^G=\bar S_{m-2}+B_{m-1}.
$$
Indeed the same proof of (3) there works already for the axis subgroup. Consequently if an element of $V_m$ is represented by the reduction of an actual $P$-fixed point after adjustment by the old lattice, its projected class is finite at $p$ after restriction to $H_m^P$. In fact the difference between the two representatives belongs to $\bar S_{m-1}^P$, and hence projects to an old class, finite already at the preceding level.

Locally enlarge the unramified base as in the additive tower. Write $K=L_{m-1}$ and $K'=L_m^P$ so $K'/K$ has degree $p$. Put
$$
     B'=(j+dp^2)(a^3-1)/(p^3-1),\qquad J_*=B'+ja^3 .
$$
By [the full filtration](R2119-the-entire-upper-ramification-filtration-above-every-noncyclic-second-projective-level.md) the first relative lower and upper jump for $L_m/K$ is $J_*$ and the remaining ramification group is the axis. Thus $K'/K$ has its only jump at $J_*$ by upper numbering in quotients. This is valid at all places even after conjugation since the axis is preserved by the residual normalizer.

The multiplicative test after restriction to $K'$ on a unit $U$ from $K$ is exactly
$$
                       {\rm wt}_K d\log U>pa^3-(1-1/p)J_* .               \tag{2}
$$
Indeed the cutoff in $K'$ is $p^2 a^3$ and the change of differential weight is $w\mapsto pw+(p-1)J_*$ by the different, as in §3 of [the second-field multiplicative theorem](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md). All required orders are below the absolute indices. This proves independence of $P$. Define $U_m^*$ by (2) at every place and on every required input under the invariant projection. It contains $U_m$ by base change.

## 2. Testing one safe order in the preceding sphere

The sphere at level $m-1$ has cycles of length $a$. We claim that the classes passing (2) have the upper bound
$$
                      \mathbf F_p\beta_0+T^{k_0}P_{m-1},                   \tag{3}
$$
where $P_{m-1}$ denotes the whole multiplicative sphere. We prove this by a test at $T^{k_0}$, without needing the sharp boundary of (2).

Use §§1–2 of [the multiplicative tower](R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md) at level $m-1$, with $q=m-2\ge2$. The new value cutoff in units of $v_q=v_K/a^2$ is the right side of (2) increased by $B'$ and divided by $a^2$, namely
$$
                    W_*=(d-1)a+ja/p+B'/(pa^2).
$$
In particular $pB'/a^2\ge da>W_*$ for large $p$, since $j/p\le2/3$ and $B'/(pa^3)=O(1/p)$. Hence the value test, obtained by applying $T^{a/p}$ to a multiplicative representative, is valid even starting from a unit of order zero. Exponents divisible by $p$ cannot interfere through $W_*$ in the expansion for this terminal difference. The root is already finite.

For a putative finite combination beginning at $T^{k_0}$, the value test therefore uses the numerical index $N_0$ and later indices. We will use only the cutoff
$$
         Z_0=P(N_0)+3n/2,\qquad
         P(b)=n\big(b+\lfloor(b-1)/(p-1)\rfloor\big)\quad(b>0).
$$
Indeed $P(N_0)\le pnN_0/(p-1)$, and
$$
            W_*-\frac{pn}{p-1}N_0
                      > A\,\frac p{p-1}(9p+7-4j)>3n/2 .
$$

We check the numerical hypotheses for the digit calculation at this cutoff. The leading two digits of $N_0$ are the digits of
$$
             (d-1)(p-2)+j-5=(d-3)p+3j-7.
$$
Thus the first is $d-3$ or $d-2$, and the second is between $3$ and $p-8$ for large $p$. All remaining digits are zero. The same bounds with second digit at most $p-6$ and later digits at most two hold for $N_0+1,N_0+2$. These three indices have identical upper digits before the last one. The test at the leading power and the two subsequent powers uses the leading digit minus one before the terminal value difference, so there is no carry in this difference.

For explicit precision at the first Taylor step write $b$ for the first digit of $N_0$, $c$ for the remaining integer, and $b_q=n(a-1)/(p-1)$. The multiplicative leading term (5) of the multiplicative tower holds through the required $Z_0$ with $b$ in place of $p-2$. Indeed
$$
                  (b+1)b_q-Z_0
            \ \ge\ \frac n{p-1}(a-pc-b-1)-3n/2>2
$$
since $a/p-c\ge 7A$ by the second digit bound. The absolute index $na$ also exceeds $Z_0+5$ by the first digit bound. Products of two leading terms cost at least $2b b_q>Z_0$. Thus the remaining operations are additive on those leading terms. At subsequent steps §§3–4 of [the additive tower](R2119-exact-additive-descent-throughout-the-noncyclic-higher-tower.md) and §4 of the multiplicative tower apply directly. Indeed every remaining digit is at most $p-4$, so the ordinary precision estimate for offsets up to $3n/2$ suffices, without either of the short final gaps considered there. This proves applicability of the last coefficient calculation to the three indicated indices. Higher powers are harmless through $Z_0$ as well. One can take all their representatives as products of translates of the representative at $N_0+2$, which already has order at least $P(N_0+2)-1>Z_0$ after the value difference. The axis translation may be taken locally since the wild group is full.

## 3. Excluding all earlier powers

For a combination starting strictly below $T^{k_0}$ apply powers of $T$ to reach order $k_0-1$. Denote its leading row by $d_x$. The subgroup giving these operations preserves the joint conditions (2), since it permutes places and preserves the depth bound. By §4 of [the third-sphere powers](R2119-the-last-two-critical-powers-for-the-third-additive-sphere.md) the last operation $g-1$ to reach order $k_0$ can multiply the row by functions spanning $1,r_x,r_x^{-1}$ after scalar extension. If the support in the $x$ coordinates has at least two lines, the resulting space of rows has dimension at least two over $\mathbf F_p$, by distinctness of the $r_x$. Thus a linear combination over $\mathbf F_p$ gives a nonzero leading row of zero constant moment. For support on one line simply apply $T$, so the first moment is nonzero.

Now use §5 of the multiplicative tower and [the coefficient test](R2119-the-last-coefficient-test-for-the-iterated-additive-descent.md). In the one-line case the first ordinary test or the pole detects the row. For a row of zero constant moment let $r_0$ be the representative of $N_0$ in $1,\ldots,p-1$ modulo $p-1$. If $r_0=1$, use the pole and the ordinary positive tests through $n/2$. If $r_0>1$, ordinary tests initially give vanishing through $\min(p-r_0,n/2)$. Any first nonzero surviving positive moment $h$ is then detected at relative weight $n+h\le 3n/2$ by the extended test. The next row cannot cancel this term. When displaced by $2n$ it lies beyond the cutoff, and when displaced by $n$ its ordinary tests stop at $p-r_0-1<h$. A first nonzero one would be detected earlier, and if they vanish the next row contributes nothing through $n+h$. The same proof works when the next row is absent. Frobenius gives the other half of the moments, a contradiction. This proves (3).

In this argument the translation operations may be applied to the entire original combination. After reaching order $k_0$, we choose fresh representatives for the multiplicative test. The argument of §2 guarantees their validity through $Z_0$ independently of any multiplicative representative of the original lower power.

## 4. Cost on the plane

The old multiplicative space $\mu\bar S_{m-2}$ is contained in the bound (3). Hence
$$
             \dim U_m^*\le \big(n(a-k_0)-2a+1\big) w_N
$$
by the sphere relation, the independent root and the old dimension in the higher rank alternative. Let $V_0$ be the kernel of $V_m\to D_m$. The proof of (6) of that alternative applies verbatim to the subgroup $P$ up to producing a $P$-fixed actual point. Indeed $P$ contains $\sigma=\tau^a$, and the injection on the first cohomology of the old lattice holds by the same restriction argument. Section 1 then gives
$$
                        V_0\cap(Q_m^P/pQ_m^P)\subset U_m^* .
$$
The coefficient sequence and the same cyclotomic rank bound give
$$
                R_m(P)/(p-1)+\dim(D_m/D_m^*)\ge \dim V_m-\dim U_m^* .
$$
Substituting the dimension of $V_m$ from the higher rank alternative proves (1).

Finally $k_C+a/p=A((d-1)(p-2)+O(1))$ by the exact formula (1) of the additive tower and $A\ge1$. Indeed multiplying its cutoff by $(p-1)/(pn)$ incurs only bounded rounding error and $p(p-1)/n=p-2+2/n$. Therefore $k_0-k_C=(j+O(1))A$, proving the asserted uniform estimate.
