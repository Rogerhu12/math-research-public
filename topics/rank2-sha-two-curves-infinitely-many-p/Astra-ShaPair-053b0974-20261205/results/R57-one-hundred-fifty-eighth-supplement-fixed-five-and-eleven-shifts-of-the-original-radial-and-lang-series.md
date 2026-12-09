# The four ideal-class sectors of the complete radial and Lang theta readings

**Status: proved intermediate identities on the original complete series.** The common scalar still needs a nonvanishing argument for infinitely many study primes; neither requested completion goal is proved.

Write $k=\mathbf Q(s),\,s=\sqrt{-219},\,d=219,\,M=8d$. Use the original $q=5\bmod8$ ray and the full series $\mathcal S,\mathcal L$ of R57.152. Take $R=\mathbf Z/p^e,\ p^e\mid q-1,\ p>3$. As in the integral old Fourier expansion exclude $p\mid|\mathrm{Cl}_{M}(k)|$ and extend the coefficient ring by the relevant old character values. Set $\mathfrak p=(5,s+1)$, $\mathfrak c=\bar{\mathfrak p}/\mathfrak p$ (norm one). The four reduced forms of discriminant $-219$ are $(1,1,55),(3,3,19),(5,1,11),(5,-1,11)$. The ramified prime $\mathfrak p_3$ of norm three is nonprincipal since every nonrational integer of $k$ has norm at least $219/4$. The identity $((-9+s)/2)=\mathfrak p_3\mathfrak p^2$ makes $[\mathfrak p]$ a generator of the cyclic class group of order four.

For each inducing character pair $(\lambda,(\lambda^c)^{-1})$ of the full old radial weight (R57.152 (9)), field conjugation being denoted by $c$, there is an ordinary class character $\nu$ such that
$$
          \lambda/\lambda^c=\nu\,(\chi_{-4}\circ N_{k/\mathbf Q})^{e_2},
             \qquad e_2\in\{0,1\}.                                      \tag{1}
$$
Group all original terms by $\nu$, keeping the two signed old generators and all old valuation factors. With $f_{E_1}$ the normalized weight-two form,
$$
 \boxed{\ \mathcal S_{\mathbf 1}=0,\qquad
       \mathcal S_\nu=\tfrac13 J(B_q) f_{E_1}(X^{dq})\quad(\nu\ne\mathbf1).\ }  \tag{2}
$$
There is one nontrivial quadratic sector and there are two conjugate quartic sectors.

For the Lang test first take the actual $q+1$ torus Fourier expansion of R57.152. Each nontrivial moving torus term vanishes as a diagonal series, even after projection onto any eigenspace of the good-class shift $\mathfrak c$. In the remaining constant torus term the old quotient (1) has $e_2=0$, and
$$
              \mathcal L_{\mathbf1}=\mathcal L,\qquad
              \mathcal L_\nu=0\quad(\nu\ne\mathbf1).                     \tag{3}
$$
Here $\mathcal L=C_\phi(V_q E-V_{q^2}E)$ retains exactly the two original Miller markings, the two Lang signs and the four branches of zero exponent. These are identities on the actual raw power series and their original bad coefficients.

## The old unit actions, including nonunit valuation strata

Use $\theta=(l+hs)/2,\ r=2B-A,\ N\theta=AB$ in the original $m_0=(-5,5,-13)$ binary section. The physical condition is $A$ odd, $\operatorname{Tr}\theta=152r\bmod d$ and the recovered entries odd. The original full old good-class expansion can be taken separately for every pair of valuations over $2,3,73$. The first unit action by $t/\bar t$ at the odd ramified places leaves $A,B$ unchanged. It multiplies $\theta$ by a unit congruent to one modulo the ramified prime. The trace of that prime ideal vanishes modulo the rational prime. Thus $\lambda/\lambda^c$ is unramified at both 3 and 73. Arbitrary units at one old place can be imposed independently via the Chinese remainder theorem.

At 2 set $v=\theta/A=c_0+c_1\omega$, $\omega=(1+s)/2$, $\omega^2=\omega-55$. The first-leg norm is odd, so $v$ is integral. After division of the three coordinates by the common $A$, let $r'=2Nv-1$. Their residues modulo 8 are
$$
            r'-2c_0,\qquad 2c_0+2c_1-r',\qquad r'+4c_0+2c_1.
$$
They are odd. Their complete pair-character sum $w$ depends only on $v\bmod4$. On units it equals 3 exactly on the three residue pairs $(2,1),(3,0),(3,3)\bmod4$, which form $-\mu_3$; on the other units it is $-1$. On $v=2v'$ it equals 3 if $v'=0\bmod2$, and $-1$ otherwise. This follows by substitution, using $Nv=c_0^2+c_0c_1+55c_1^2$. Thus the full old radial weight is invariant under $\mu_3(1+4\mathcal O_{k,2})$ on $v$. A local unit $t$ on the first ideal leg multiplies $v$ by $1/\bar t$. On $(1+2\mathcal O)/(1+4\mathcal O)$ conjugation sends $1+2z$ to $1+2\bar z$. The ratio has residue $z-\bar z=\operatorname{Tr}_{\mathbf F_4/\mathbf F_2}z\bmod2$. Hence the first character divided by its conjugate is trivial on dyadic units or equals $\chi_{-4}\circ N_k$ there. This proves (1), with unique $e_2$, by removing that global norm character. On the unweighted test the only dyadic requirement is $A$ odd; its dyadic inertia is trivial. The calculation applies to the complete $w$; its three separate terms need not be invariant under $\mu_3$.

## The oriented powers of the split prime five

Start with $G_0=1$ in the Hamilton quaternions. Right multiply by $1+2k,\ 1+2i,\ 1+2k,\ 1+2i$ successively, where $i,j,k$ are quaternion units in this paragraph. Put $\mathcal R_t n=G_t^\dagger nG_t/5^t$, $m_t=\mathcal R_t m_0$. The full coordinates and dyadic translation labels are
$$
\begin{array}{c|r|r|c}
t&G_t\ (1,i,j,k)&m_t&h_t\\ \hline
0&(1,0,0,0)&(-5,5,-13)&0\\
1&(1,0,0,2)&(7,1,-13)&k\\
2&(1,2,4,2)&(7,-11,7)&j\\
3&(-3,10,0,4)&(-13,1,7)&i\\
4&(-23,4,8,4)&(-13,5,-5)&0 .
\end{array}
$$
Each $G_t$ is primitive at 5, its real coordinate is $1\bmod4$, and $h_t$ sums the three axis labels with odd half-imaginary coordinate.

Write the old rational coordinates of $n$ as $r=m_0\cdot n,\ h=(x+y)/2,\ l=13(x-y)/2-5z,\ \theta=(l+hs)/2$. Requiring the new physical point $n'=\mathcal R_t n$ to be integral preserves the old integrality away from 5 and imposes exactly
$$
           r\in\mathbf Z_5,\qquad \theta\in\mathfrak c^t\mathcal O_{k,5}           \tag{4}
$$
at 5. To prove this, identify the odd local quaternion order with $M_2(\mathbf Z_5)$. The two eigenvalues $\pm s$ of $m_0$ are distinct modulo 5, giving an integral eigenbasis. Since $m_t$ is integral, $G_t\mathbf Z_5^2$ is $m_0$-stable, and the cyclic quotient of order $5^t$ puts index $5^t$ on one eigenaxis and one on the other. Nesting fixes the choice as $t$ grows. Integrality of $G_t^{-1}nG_t$ means that $n$ preserves this lattice. Thus the old diagonal slot has unchanged integrality and the two off-diagonal slots have valuation bounds $t,-t$. Indeed $r,\theta$ give integral coordinates at $t=0$ by the inverse formulas of R57.151, whose denominators divide $2d$. The two components of $\theta$ are unit multiples of the two off-diagonal entries: $\theta(m_0\times n)=-s\theta(n)$ and $[m_0,n]/2=m_0\times n$.

For the orientation, follow $\mathcal R_1$ by the proper signed transposition $(x,y,z)\mapsto(y,x,-z)$. The pivot becomes $m'=(1,7,13)$. For the transposed vector put $h'=(x'-2y'+z')/2,\ l'=(11x'+4y'-3z')/2$. Directly,
$$
 \theta'=(3l'+h's)/2=\frac{-9+s}{10}\theta,\quad N\theta'=3AB,\qquad
 n'_{\rm tr}=\frac{r m'+73h'(1,-2,1)+3l'(11,4,-3)}{219}.
$$
The recovered entries require $h'=-r\bmod3,\ 33l'=-r\bmod73$. The new integral plane at 5 gives the full integral lattice for $\theta'$ there, since all the displayed denominators are units at 5. The multiplier $(-9+s)/10$ has ideal $\mathfrak p_3\mathfrak p/\bar{\mathfrak p}$, so the original $\theta$ belongs to $\mathfrak c\mathcal O_{k,5}$. This fixes the signs in (4) at every depth.

For arbitrary $t\ge1$ continue the same nonbacktracking path when required. Exactly two of the six normalized norm-five representatives $1\pm2i,1\pm2j,1\pm2k$ have image an eigenline of the integral $m_t$ modulo 5. One reverses the last step. The other keeps $m_{t+1}$ integral and its product primitive, since the next image is different from the preceding kernel. Thus (4) holds also for the unbounded sequence. No old colour from that later part of the path is required below.

## The complete translated convolution, including the prime 5

Form the shifted series by retaining the first and second **integral** ideals $\mathfrak a,\mathfrak b$ of norms $A,B$. Replace the original product-generator condition by
$$
             (\theta)=\mathfrak c^t\mathfrak a\mathfrak b.                        \tag{5}
$$
Sum over both possible generators if this ideal is principal, and otherwise contribute zero. Keep the old norm congruences for $A,B,r$ and the old conditions on $\theta$ at $2,3,73$. Evaluate the old physical weight $w$ on $n=\mathcal R_t^{-1}n'$ using its actual integral dyadic coordinates. The first-leg factor is still $J(A)$ and the same punctured cone is imposed. In particular there is no insertion $J(5)$ since $N\mathfrak c=1$.

This counts all integral $n'$ on the original shells with exactly their previous local multiplicities. Indeed $A+2B=dj$ yields the old identity $r^2+8N\theta=d^2j^2$; since rotations preserve the norm, $n'$ has norm $dj^2$. The ideal $\mathfrak d_0=(\theta)\mathfrak c^{-t}$ is integral at 5 by (4). It is integral at all the other places by the same lattice requirements as before. Its norm is $AB$. The number of splittings $\mathfrak d_0=\mathfrak a\mathfrak b$ with these norms is exactly
$$
                  \sum_{s_0\mid A,B,\ \mathfrak d_0\subset(s_0)}
                                 \chi_{-219}(s_0).
$$
This is the ideal splitting calculation of R57.152; it is applied to the **integral ideal** $\mathfrak d_0$, independently of its class. At a split prime, clipping the two assigned exponents to the two available exponents counts exactly one plus the minimum of the two rational norm valuations and the two available exponents. At an inert prime the only possible exponents are the prescribed even rational ones, and the alternating sum gives that indicator; at a ramified prime the assignment is unique. In particular at 5 the two available exponents are the two valuations of $\theta$ corrected by the opposite exponents of $\mathfrak c^t$, without any restriction that one of the physical ideals be prime to 5. The condition $\mathfrak d_0\subset(5)$ is precisely $\theta\in5\mathfrak c^t\mathcal O_{k,5}$. Together with $5\mid A,B$, this is the original coordinate divisibility for $n'$, by the integral local isomorphism (4), and the same statement holds for all powers. Thus division by a common $s_0$ gives the same smaller physical shell, with $n'$ scaled by $s_0$ and $J(A)$ changed by its usual additive constant. All fixed old congruences survive this operation in *exactly* the range in R57.152: one may recover them from the integral old coordinates of $n$ at primes distinct from 5, even when $s_0$ is nonunit there. Equivalently insert $s_0\mid j,\ s_0\mid n'$ at those places as in that proof; one must keep $s_0\mid j$ at the primes dividing $d$. For a ramified divisor the nontrivial summand in the displayed sum is zero. At 2, $A$ is odd. At $q$, $\mathfrak c$ is a unit and all old $q$-primitivity and unit conditions hold since $m_t$ has the same anisotropic perpendicular plane as $m_0$. A zero vector on either ideal leg is excluded by that condition.

On each fixed pair of valuations at the old bad places, (5) is the ordinary ray-class translation of the *same* old weight to $([\mathfrak c]^t[\mathfrak a]_{\rm good},[\mathfrak b]_{\rm good})$. To check it using integral good representatives, multiply the fractional translated first good ideal by a principal $(u)$ with $u=1\bmod M$ to make it integral, using multiples at 5 if necessary. Its norm and the new generator are unchanged modulo $M$. The global numerical norms $A,B$, the series index and $J(A)$ continue to come from the two original integral legs. The representative is solely for evaluating the old class weight; this remains valid when the original ideals have arbitrary 5-adic valuations. For target characters use $u=1\bmod Mq$ instead. Consequently the Fourier multiplier on an old character pair is precisely
$$
                    \lambda(\mathfrak c)^t=
                   ((\lambda^c/\lambda)(\mathfrak p))^t.
$$
This applies to each valuation stratum and hence to their finite old degeneracy expressions, including the unramified Euler tails and both signed generator choices. In the unshifted- and shifted-series comparison no uniform Fourier-transform assertion about a nonunit monoid is used.

## Evaluating the translates before projecting

For a dyadic four-colour $h$, set $w_h=4{\bf1}_{c(n')=h}-1$, with $w_0=w$. The pair characters sum to $w$, and the sum of their character values at $h$ is $4{\bf1}_{h=0}-1$. By the actual dyadic action of an odd normalized quaternion (R57.151), $w(n)=w_{h_t}(n')$; division by the common odd $5^t$ has no effect on these pair characters. The angular linear slot is $r=m_0\cdot n=m_t\cdot n'$. At any $q$-primitive positive-index shell relevant to the series it and $m_0\cdot n'$ are nonzero and their ratio is constant on each residual projective line. Each of the three individual pair characters has zero total on *every* such line by the 32-residue uniformity of R57.154. Therefore the slot $r$ can be changed to $m_0\cdot n'$ under each signed angular sum. Coordinate permutations preserve the shell and their induced changes of linear slot have the same property. The three individual sums are thus equal, including for the smaller shells in the divisor expansion. Their vanishing totals clear the constants from $A=-r/2\bmod q$ and from scaling by a divisor. This proves that on the complete radial series the $t$-translate equals
$$
                  \frac{4{\bf1}_{h_t=0}-1}{3}\mathcal S .                      \tag{6}
$$
In particular the four moments $t=0,1,2,3$ equal $\mathcal S(1,-1/3,-1/3,-1/3)$. Since $(\chi_{-4}\circ N_k)(\mathfrak p)=1$, the shift eigenvalues are $\nu(\mathfrak p)^{-1}$. The four eigenvalues label the four ordinary class characters bijectively. Fourier inversion (only division by 4) proves (2). The argument takes the Fourier projection on the complete old $w$ only; it uses the three single-character sums on the physical shell solely to evaluate (6).

For the target, both marked points and the signed quartic functions are fixed. On the integer chart $n'$ the honest test always uses $(x',y')$, the first two coordinates of that vector, so on the fractional $n$-chart it is the pullback by $\mathcal R_t$. To compare the same good-class translation with unrotated test at $n$, note that $\mathcal R_t$ permutes all isotropic projective lines modulo $q$. Every line on each complete physical shell has the same multiplicity (R57.152–154), including its smaller shells with their ideal multiplicities as just proved. Consequently using the unrotated test at $n$ gives the same whole result as the physical test at $n'$; this need not hold for an individual line. More generally for *each* moving torus character $\chi$, the line test is $\chi(4\theta/(r\sqrt2))$ in the notation of R57.152. The line-to-torus map is bijective; hence for nontrivial $\chi$ this diagonal series is zero for every translate $t\ge0$, and for trivial $\chi$ it is the same unweighted series for every $t$. This comparison uses the original pair $P,Q$, including all signs, with no determinant approximation to a new pair of points.

For clarity, the nonconstant characters may introduce eigenvalues of the shift of order larger than four in the moving ray group. For each fixed $\chi$, R57.152 allows its ray expansion on the prime-to-$p$ quotient at $q$. Knowing zero for *all* the translates $t$, take the Fourier coefficients of this sequence on the cyclic group generated by $\mathfrak c$ on that quotient. Its order is a unit in $R$, so every shift eigensum vanishes also after projection. In the constant $\chi$ term invariance at the old primes gives $e_2=0$ in (1), and the four equal moments give (3). The original factor $C_\phi$ and the fixed $f_0$ term in the separate R57.151 joint identity are unchanged.

The nontrivial quadratic class character of $k$ is the genus character for the factorization $-219=(-3)\cdot73$; its automorphic induction has rational quadratic characters $\chi_{-3}$ and $\chi_{73}$. After tensoring by $E_1$ these give the $E_3,E_{73}$ reference pair (with the Gaussian quadratic self-twist where needed). Any power of $\chi_{-4}\circ N_k$ in (1) gives the same tensor via the integral $i$-endomorphism. Formula (2) places the whole actual $J(B_q)/3$ coefficient in this adjoint class sector, and in each quartic sector as well. This equality of normalized finite-coefficient sums does not remove the common $1,\chi_{-219}$ summands in the full endomorphism representation of an inducing pair, nor assert nonvanishing of an individual characteristic-zero period.


## Separating the dyadic quotient with the split prime eleven

In fact the two $e_2$ contributions in (2) can also be separated, without changing the actual form or its normalization. Write $\mathcal S_{\nu,e_2}$ for the sum over that smaller sector. Then
$$
      \mathcal S_{\mathbf1,0}=\mathcal S_{\mathbf1,1}=0,\qquad
      \mathcal S_{\nu,0}=\mathcal S_{\nu,1}=
              \tfrac16 J(B_q)f_{E_1}(X^{dq})\quad(\nu\ne\mathbf1).               \tag{7}
$$
Choose either prime $\mathfrak r$ above 11 in $k$; $-219=1\bmod11$. Follow each of the four $5$-lattices, starting at $t=0,1,2,3$, by its lift of the chosen oriented 11-eigenlattice. At 11 the eigenvalues are again distinct units. The twelve norm-11 representatives are the pure quaternions with vector coordinates the permutations of $(3,1,1)$ with independent signs up to overall sign. They have distinct image lines modulo 11. Indeed equal image would make their ratio on the source integral at 11 (adjugate criterion), and automatically integral at the other places in the Lipschitz order. The resulting norm-one integer quaternion is a signed coordinate unit. Right multiplication by a nonreal such unit would create a nonzero real coordinate, since all three entries of the original pure vector are nonzero. Thus only the common sign can identify the representatives. There are $11+1$ projective lines, and precisely two leave the given $m_t$ integral after conjugation, from its two eigenlines. The table records **both** choices, so it applies to either common orientation of $\mathfrak r$. The entries are the imaginary coordinates of $g$, the 11-step after $G_t$:
$$
\begin{array}{c|rr}
0&(3,-1,1)&(1,-3,1)\\
1&(3,-1,-1)&(1,-1,3)\\
2&(1,3,-1)&(1,-3,-1)\\
3&(3,-1,1)&(1,1,-3).
\end{array}
$$
Apply the eigenspace proof of (4) now at both primes. At 11 the two choices give the opposing valuation shifts; they can be selected separately for each $t$ to give the same factor $\bar{\mathfrak r}/\mathfrak r$. At 5 the additional factor is an integral unit matrix and leaves the $5$-lattice unchanged. Thus the good-class multiplier is $\lambda(\mathfrak c)^t\lambda(\bar{\mathfrak r}/\mathfrak r)$ on every valuation stratum. No restriction on divisibility of $A,B$ by 11 is introduced. At 11 the verification of the integral ideal splitting multiplicities including both shifted valuations is identical to the one for 5. In particular this is an additional physical signed-shell identity, not a formal change of an eigenvalue in (6).

Put $G=G_tg$. The complete weight on the physical integer sphere is $w(\mathcal R_G^{-1}n')$, where the rotations have their usual division by the odd norm. Its mod-8 value may be computed as $w(Gn'G^\dagger)$, since the common odd denominator has no effect on the pair characters. The signed permutations of the coordinate axes act transitively on the eight mod-8 classes of zero colour and on the other twenty-four classes of the same norm modulo 16. For a squared length $3\bmod16$, the eight former classes are the signs of $(1,1,1)$. For each of the eight displayed $G_tg$ an exact dyadic calculation gives
$$
 \sum_{\epsilon_1,\epsilon_2,\epsilon_3=\pm1}
                    w(G_tg\,(\epsilon_1i+\epsilon_2j+\epsilon_3k)\,(G_tg)^\dagger)=0.
$$
For example this calculation can be carried out solely in $\mathbf Z/8$: for $G=(A,v)$ use the vector
$(A^2-v\cdot v)\epsilon+2(v\cdot\epsilon)v+2A(v\times\epsilon)$, and apply the three pair characters. The sums, in row order and including both branches, are $(0,0),(0,0),(0,0),(0,0)$. The sum on all 32 residue classes is zero as well. Conjugation divided by odd norm induces a bijection on mod-8 coordinates of this fixed norm modulo 16, and the complete old weight has sum zero. At norm $11\bmod16$ multiply the coordinates by 3 to reduce to the preceding case; all pair characters are unchanged. Consequently the signed-permutation average of this rotated weight is zero at every allowed residue.

This *average* computes the actual radial reading. For each signed permutation change variables on the entire integral sphere; the resulting anisotropic linear slot can be changed back to the original slot because its ratio is constant on each projective residue line and the rotated weight has sum zero on every such line by R57.154. This holds at every smaller shell in the integral divisor expansion. Dividing by the order 48 of the signed-permutation group is allowed here. Thus every mixed $5^t,11$ moment in the table is the zero series. Since $\chi_{-4}(11)=-1$, its multiplier at 11 is $\nu(\mathfrak r)^{-1}(-1)^{e_2}$. Invert the four norm-five moments on the fixed class group as before. For each $\nu$ this gives $\mathcal S_{\nu,0}-\mathcal S_{\nu,1}=0$, proving (7).

For the unique nontrivial quadratic $\nu$ the inducing systems in (7) are genuinely multiply dihedral. Besides $\chi_{-219}$, their rational quadratic self-twists are $\chi_{73}\chi_{-4}^{e_2}$ and $\chi_{-3}\chi_{-4}^{e_2}$. Indeed each restricts on $k$ to $\lambda/\lambda^c$ and hence swaps the two lines of the irreducible induction. Conversely the kernel of either such nontrivial self-twist gives an inducing quadratic field: a non-scalar intertwiner of the self-twist has opposite eigenspaces, preserved on the kernel and exchanged by its other coset. Thus the $e_2=0$ part is induced also from $\mathbf Q(\sqrt{73})$ and $\mathbf Q(\sqrt{-3})$; the $e_2=1$ part from $\mathbf Q(\sqrt3)$ and $\mathbf Q(\sqrt{-73})$. The two complete original radial blocks give the same normalized scalar on the *same* auxiliary ray. This result concerns the actual old test sums in (7). Nonvanishing of the rank-zero pair alone does not determine that scalar.

For the original $q=157,\ J(5)=1\bmod13$, a direct enumeration of 15168 physical integral triples gives the half-shell radial readings $6,11,11,11,6$ for $t=0,\ldots,4$ (the first is $J(75)=6$). The full unrotated target readings are $8,8,8,8,8$, each $J(108)$ in the original marking. The script also checks the five integral frames and the full dyadic unit calculation. The question of infinitely many study primes with nonzero physical scalar remains open.
