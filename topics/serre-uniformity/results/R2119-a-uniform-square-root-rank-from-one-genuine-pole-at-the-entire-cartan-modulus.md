# A uniform square-root rank from one genuine pole at the entire attained Cartan modulus

Let $E/\mathbf Q$ be non-CM of nonintegral invariant $J$. Take **any** nonempty finite set of actual nonsplit-normalizer primes $p_i>37$ and any attained depths $h_i\ge1$. Put
$$
  P_i=p_i^{h_i},\quad N=\prod_iP_i,\quad w_i=p_i^{h_i-1},\quad
  w=\prod_i w_i,\qquad \epsilon=\pm1,\quad \epsilon=N\bmod6 .
$$
Write $D_i$ for the actual projective $P_i$-division field, $D=\prod_iD_i$ for their compositum, and $\Delta$ for the discriminant of the chosen rational equation. For the cyclic order-$N$ subgroups $U\subset E[N]$ take their true eta-normalized marks $Y_U$ on the one Mordell curve $B_N:y^2=x^3-1728\Delta^\epsilon$. They belong to $B_N(D)$. Given **any one** true pole, choose the simultaneous multiplicative line $U_\infty$ there in all $P_i$ slots; this is one global order-$N$ subgroup.

**Theorem.** There are actual independent cyclic rotation subgroups $T_i\times W_i$ supported on their individual projective slots, where $|W_i|=w_i$, $t_i=|T_i|\mid p_i+1$ and $t_i\ge(p_i+1)/9$. Write
$$
  T=\prod_iT_i,\quad W=\prod_iW_i,\quad t=\operatorname{lcm}_i t_i,
  \qquad g=\gcd(w,t).
$$
In the span of the single $(T\times W)$-orbit of the genuine $Y_{U_\infty}$, the characters primitive on every nontrivial $W_i$ alone have total rational dimension $R_*$ satisfying
$$
  R_*\ \ge\ \varphi(w)\max\left(1,\sqrt{\frac{|T|}{\varphi(g)}}\right)
       \ \ge\ \sqrt{|T|\varphi(w)}.                                   \tag{1}
$$
This is an unconditional lower bound on $\operatorname{rank}B_N(D)$ for the given original input. In particular for each $\delta>0$ it is at least $c_\delta N^{1/2-\delta}$, independent of $\Delta$, the quotient fields, the number and sizes of the denominator primes, and the depths of those poles beyond the minimum originally forced. For squarefree $N$ the character support of this one orbit is an additive basis of order two for $\widehat T$. At one prime power $N=p^h$ use the full tame group $|T|=p+1$; then
$$
             R_*\ge\varphi(p^{h-1})\lceil\sqrt{2p}\rceil.               \tag{2}
$$
Thus the single-prime-power bound is of order $p^{h-1/2}$, even with arbitrarily shallow normalized denominators. The groups, fields and curve here come from one $E$ and one specified $N$. The signed quadratic composite sums from subsets of primes concern different genuine arithmetic projections.

## 1. The point, the subgroups and the local first coefficient

Every primitive cyclic bulk line in $E[N]\simeq(\mathbf Z/N)^2$ is a direct summand; these lines are indexed by the product of the sets of local lines in $E[P_i]$. The rational modular section
$$
    a_U=N^2\eta(N\tau)^4\eta(\tau)^{-4\epsilon},\qquad
    a_U^6=\Delta_U/\Delta^\epsilon
$$
is evaluated with the source differential, with the differential on the quotient by $U$ pulling back to it. Indeed the two eta-quotient exponent sums are $4(N-\epsilon),4(1-\epsilon N)$, multiples of $24$, the nebentype product is the square $N^4$, and the rational Fourier expansion descends from the rational cusp. At the multiplicative cusp the differential scaling gives the factor $N^{12}$ in the quotient discriminant; taking the sixth power then proves the identity everywhere. The standard construction for composite neighbors uses the same criterion, which does not require a squarefree level. The points $(c_{4,U}/a_U^2,c_{6,U}/a_U^3)$ are equivariant over their line fields and scalars in each slot fix every line. [Composite marked-neighbor construction, §§1–2](../notes/2026-12-08-the-regular-quadratic-representation-from-all-composite-order-neighbors.md).

Over $R_i=\mathbf Z/P_i$, the projective torus of the given unramified quadratic order $\mathcal O_i$ is $\mathcal C_i=(\mathcal O_i/P_i)^\times/R_i^\times$. It acts simply transitively on primitive $R_i$-lines: the primitive vectors are precisely the units of the quadratic order modulo $P_i$. This group is cyclic with prime-to-$p_i$ part of order $p_i+1$ and principal-unit quotient of order $w_i$ (use Teichmüller units and the odd-prime logarithm on $1+p_i\mathcal O_i$). Residual normalizer fullness is Furiò–Lombardo Theorem 1.5; on an attained depth the own projective wild inertia covers the whole principal-unit quotient and residual inertia is cyclic of order $(p_i+1)/e_i$, $e_i\mid3$. These are the original inertia results, at the actually attained depth. [Furiò–Lombardo, Théorème 1.5](https://arxiv.org/pdf/2305.17780#page=3), [R2118, full-depth inertia](../results/R2118-full-depth-inertia-and-principal-ideals.md).

The original $E$ is potentially good at each own $p_i$. On all other slots the common geometric inertia at $p_i$ acts through a cyclic group of order $1,2,3,4$ or $6$, since the residue characteristic is greater than three. The projective action therefore has a common exponent $b_i\in\{1,2,3\}$: if the order is even its involution is the central $[-1]$ on the special fiber; otherwise use order one or three. The wild part acts trivially on those other slots. Take an inertia element generating the cyclic own projective inertia and raise it to $b_i$. Its image now occurs on the $i$-th slot alone; on that slot its wild order is still $w_i$ and its tame order is at least $(p_i+1)/(3b_i)$. Its powers split into the two asserted subgroups. Different slots are independent by construction in the **actual** projective compositum. For a single slot the full attained projective image contains every tame rotation: reduction contains the full residual torus, a lift of a rotation stays toral in the normalizer, and the wild kernel is already full. Thus we may take $t_1=p+1$ in that case. This construction does not assert the full product theorem for several slots.

Fix a true pole $q$, $d_q=-v_q(J)$ and $s=d_q/(6N)$. The original Tate constraints give $N\mid d_q$, $s\ge1/6$, $q\ge2\max p_i-1$. In particular $q$ divides none of $N$, $|T|$, $|W|$, and $q>t_i$. Over a local splitting extension put $z^{6N}=q_T$ for the Tate parameter. After transfer from $B_N$ to good $B_{-1728}$ using the source discriminant root, the fully étale lines $(x,1)$ have one common logarithm series with leading term $c_1\zeta_N^{x/6}z$, $v_q(c_1)=0$, and every other term has valuation $\ge7s$. For the detailed calculation write $h(t)=\prod_{j\ge1}(1-t^j)^4$. The source sixth root $z^Nh(q_T)$ is fixed by $z\mapsto\zeta_N^b z$, which permutes the étale lines transitively ($6$ is invertible modulo $N$). The neighbor roots are therefore a common sixth-root phase times $\zeta_N^{x/6}z h(\zeta_N^xz^6)$. The unit factors from the chosen source differential cancel on the good curve. The formal logarithm has exponents $m=1\bmod6$, with denominator at worst $m$ by integration. For $m\ge7$, $ms-v_q(m)\ge7s$ follows from $q^v\ge7+6v$ for $v\ge1$.

For general $U$ represented by the primitive pair $(a,b)$ in the Tate basis, let $g_U=\gcd(b,N)$. Its multiplicative part is $\mu_{g_U}$. Quotienting first by this part and then by the remaining étale part gives a neighbor Tate parameter of valuation $g_U^2 d_q/N$: after the first quotient the source parameter is $q_T^{g_U}$ and the second has order $N/g_U$ with primitive parameter projection. For $g_U=N$ this is the multiplicative neighbor of parameter $q_T^N$. The marked logarithm on the good curve has valuation $g_U^2s$ by the normalized invariants; a differential scaling by the unit $g_U$ cancels in the marked coordinates. Thus division by $c_1z$ and reduction of the true local logarithms in $\overline{\mathbf F}_q$ give zero if $g_U>1$ and the indicated root of unity in the fully étale chart otherwise.

Take each multiplicative line as the origin in its torus torsor. On the one orbit of $U_\infty$ this procedure defines a function $f:T\times W\to\overline{\mathbf F}_q$. Write the argument with components $t_i'\in T_i$ and $u_i\in W_i$. The reduction of the cyclic line to $\mathbf P^1(\mathbf F_{p_i})$ is the multiplicative line exactly when $t_i'=1$. Indeed $W_i$ reduces to the identity and the prime-to-$p_i$ torus reduces injectively and acts freely. Hence $f=0$ if any $t_i'=1$; otherwise its values factor as
$$
        f(t',u)=\prod_i\zeta_{P_i}^{a_i x_i(t_i'u_i)}
$$
by the Chinese remainder theorem, where $a_i\in R_i^\times$ and $x_i$ is the affine Tate coordinate in that slot. Since every $t_i>1$, $f$ is not identically zero.

## 2. Wild primitivity, inversion, and the support inequality

Let $\mathcal V$ be the rational span of this one actual orbit and $\mathcal S$ the set of its complex $T\times W$ characters. The rotation action on this orbit of lines is free: at a single slot a projective torus acts freely on primitive lines, and the product action has the same property. Evaluating at the one base mark gives a surjection from the regular rational module onto $\mathcal V$. Every complex character has multiplicity at most one. In particular any rational Galois-stable set of occurring characters has dimension equal to its cardinality. Finite Fourier support of $f$ is contained, up to the uniform inverse convention, in the reduction of $\mathcal S$. Indeed if a weight is missing, all its corresponding linear combinations of the points vanish after scalar extension of their Mordell–Weil space. Apply the good logarithm, divide by the common $c_1z$, and reduce. The full finite group order is a unit at $q$, so finite Fourier transform has its usual inversion law. Roots of unity of the group exponent have the same character indexing under reduction.

For $h_i\ge2$, take a nonidentity generator of the last order-$p_i$ subgroup of $W_i$. Its matrix modulo $P_i$ is $1+p_i^{h_i-1}A_i$, up to a scalar, with the reduction of $A_i$ a nonscalar in the unramified quadratic field. It has no fixed rational line in the derivative action on the affine chart. More explicitly, if $A_i$ has entries $a,b,c,d$, its $j$-th power increment on a vector $(x,1)$ changes $x$ by
$$
       j p_i^{h_i-1}\big(b+(a-d)x-c x^2\big)\pmod {P_i}.
$$
The coefficient in parentheses is nonzero modulo $p_i$ for every residue $x$, as a zero would make that line an eigenspace of $A_i$. For a fully étale tuple the values of $f$ along this orbit therefore differ by all the powers of a primitive $p_i$-th root; they sum to zero over the residue field. For a non-étale tuple they are all zero, since the subgroup does not change the residual line. Thus the finite Fourier transform of $f$ has no character trivial on the last subgroup. Doing this for each $i$ shows that all occurring finite frequencies restrict to $W$ as a primitive character on every nontrivial $W_i$. Since the $w_i$ are powers of different primes, these characters of $W$ are precisely its $\varphi(w)$ primitive characters.

At each slot there is a geometric reflection on its torsor sending the point indexed by $g$ to the point indexed by $g^{-1}$ relative to the actual omitted multiplicative line. Indeed choose a primitive generator of that line for the quadratic-order identification and apply the nontrivial order automorphism. It fixes **the full line over $R_i$**, not only its reduction. On the affine chart its projective matrix is then affine $x\mapsto b_i+u_ix$ with $u_i\in R_i^\times$. Reduction modulo $p_i$ is a genuine nonidentity reflection fixing infinity, so $u_i=-1\bmod p_i$. The full involution has $u_i^2=1\bmod P_i$; oddness gives $u_i=-1$ in $R_i$. This proof does not need independent arithmetic reflections on different slots. For every argument of the finite function one consequently has
$$
    f(t',u) f((t',u)^{-1})
        =\xi\prod_i(1-\mathbf 1_{\{t_i'=1\}})
$$
with one nonzero constant $\xi$. The transform of the right side at **every** character $(\alpha,1)$ with trivial $W$ component is nonzero: each local factor is $t_i-1$ at the trivial character or $-1$ at a nontrivial one, up to a common unit, and $q>t_i$. No assertion is made that nontrivial wild characters occur in this particular product.

For a primitive $W$-character $\beta$, write
$$
      S_\beta=\{\alpha\in\widehat T:\ (\alpha,\beta)\in\mathcal S\}.
$$
Taking the transform of the left side shows
$$
       \widehat T=\bigcup_{\beta\ {\rm primitive}}
                                 (S_\beta-S_\beta).                   \tag{3}
$$
Indeed every output frequency $(\alpha,1)$ comes from the difference of two finite frequencies with the *same* wild character, and both finite frequencies lift to genuine occurring characters. This is the reason contributions from different wild characters may not simply be multiplied. The rational Galois action on roots of unity is transitive on the primitive $\beta$; every $S_\beta$ has the same cardinality $b$. All are nonempty as $f\ne0$. The conjugations fixing $\mu_t$ keep the whole tame set pointwise fixed. Hence $S_\beta$ is identical when $\beta$ varies in one such orbit; there are at most $\varphi(g)$ different tame sets. Explicitly, units modulo $w$ congruent to $1\bmod g$ lift to units modulo $\operatorname{lcm}(w,t)$ congruent to $1\bmod t$, by the generalized Chinese remainder theorem. This also proves the assertion when some $p_i$ divides a different $t_j$. Thus $|T|\le\varphi(g)b^2$ by (3), and $R_*=\varphi(w)b$. Since $g\mid w$ we have $\varphi(g)\le\varphi(w)$. These facts prove (1). For $w=1$, (3) itself is a difference-basis statement and the one support set is invariant under negation, giving the asserted additive basis.

In (2), take the full single-slot tame group of order $p+1$. Then $g=1$, so every tame set is the same set $S_0$. Moreover $S_0=-S_0$ because one may invert tame roots while fixing wild ones. Set $b=|S_0|$ and $e=|S_0\cap\widehat T[2]|$. Its $b(b+1)/2$ unordered pairs with repetition have $(b+e)/2$ pairs adding to zero. Since $S_0+S_0=\widehat T$, we get $p+1\le1+(b^2-e)/2$. This proves (2) including $h=1$; it uses genuine coefficient conjugacy and the two separated coprime parts of one local Cartan.

Finally
$$
   |T|\varphi(w)\ge
    \prod_i \frac{p_i+1}{9}\,
    \prod_{h_i>1}p_i^{h_i-1}(1-1/p_i).
$$
The product on the right is $\ge N/10^{\omega(N)}$ since $p_i>37$. For every $\delta>0$, $10^{\omega(N)}\ll_\delta N^{2\delta}$ by separating the finitely many small primes, giving the indicated whole-modulus lower bound. If desired one may transport $B_N$ over $\mathbf Q(\sqrt[3]\Delta)$ to the fixed sign $B_{-1728\Delta}$. The result concerns the true points of the one composite-order marking itself. The constraints are compatible with large Mordell–Weil ranks over these changing composita and do not resolve the unrestricted rational uniformity problem.

## Bibliographic and overlap notes

L. Furiò and D. Lombardo, *Serre's uniformity question and proper subgroups of $C_{\rm ns}^{+}(p)$*, arXiv:2305.17780 (2023, revised 2025), Theorem 1.5. The full-depth local comparison is proved in R2118 cited above. At $h=1$ and one coefficient, the two-sum argument is the [already proved single-prime result](R2119-full-rotation-rank-and-a-two-sum-basis-for-the-marked-neighbors-of-any-original-curve.md); the new content here is the genuine full-modulus marking, primitive wild characters, pure inertia factors in the actual compositum, and the common-root correction $\varphi(\gcd(w,t))$ across different coefficients.
