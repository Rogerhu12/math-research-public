# Near half the degree for a single receiving factor, uniformly in the prime count and the tower height

Use [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md) with its fixed actual exceptional pair $(E,p)$, prime set $\mathcal T$, reference prime $u$, and notation. In particular $s=p^{m-1}$, $w=p^{h-1}$, $a_m=s^3/w^2$, $n=p+1$, $N=\Delta_1$, and $[K_m:\mathbf Q]=|N|a_m$ at $m\ge h$. Write $Q_{t,m}$ for [the nondivisible image](R2119-nondivisible-classes-over-the-original-projective-fields-for-all-sufficiently-large-exceptional-pairs.md) in the fundamental localization of
$$
                      \Sha(K_m,J_t)[p]/p\Sha(K_m,J_t)[p^2] .
$$
Set
$$
       c_p=\frac12\left(1-9(24/n)^{1/3}-656/n\right).
$$

**Theorem.** For every $\varepsilon>0$, for all sufficiently large $X$ and all sufficiently large $m$ **independently**, the proportion of $t\in\mathcal T$ up to $X$ with
$$
                          \dim Q_{t,m} < (c_p-\varepsilon)[K_m:\mathbf Q]   \tag{1}
$$
is less than $\varepsilon$. Moreover for any given infinite set of indices $\mathcal I$, for a set of relative natural density one of individual $t$,
$$
               \limsup_{\substack{m\to\infty\\ m\in\mathcal I}}
                         \frac{\dim Q_{t,m}}{[K_m:\mathbf Q]}\ge c_p .      \tag{2}
$$
The density-one set can depend on $\mathcal I$. This gives a coefficient tending to $1/2$ as $p$ grows, for the single receiving factor. It does not give a lower limit for fixed $t$.

The point is that an absolute second-lift form at the fixed receiver $u$ need have no compatibility as $m$ changes. We treat its pullbacks as arbitrary skew matrices. Only the differences use the compatible global arithmetic.

## 1. A large source with controlled row degrees

Use the valuation $\nu$ of weights $(1,w,w)$, with the finite-level truncations of §1 of the matrix of fractions. Let
$$
                F(L)=\#\{(a,b,c)\in\mathbf Z_{\ge0}^3:a+wb+wc<L\}.
$$
For positive $L$,
$$
             L^3/(6w^2)\le F(L)=L^3/(6w^2)+O_w((L+1)^2).
$$
The unit boxes based at the counted points cover the positive simplex and fit inside the simplex of height $L+1+2w$.

Let $I_m\subset R_m^k$ be the inverse image by $\phi_m$ of the additive finite characters split at $u$. It is a left submodule. By (1) of [the original projective module](R2119-a-large-free-corestriction-module-over-the-original-projective-fields-alone.md) and the $|N|a_m/s$ places over $u$,
$$
            \operatorname{codim} I_m\le\delta k a_m+O(s^2),\qquad
                       \delta=\frac{2|N|}{nk}\le\frac4n .
$$
Order monomials in the free module first by increasing weight, then by coordinate, finally by any order within that weight and coordinate. Let $d_j$ be the minimum weight of a first nonzero monomial of an element of $I_m$ in coordinate $j$, capped at $s$ and taken as $s$ for an empty set. Each of the $F(d_j)$ earlier monomials in that coordinate is absent as a leading monomial, with no truncation below weight $s$. Echelon counting gives
$$
                  \sum_j (d_j/s)^3\le6\delta k+o(1),\qquad
                  \sum_j d_j/s\le (6\delta)^{1/3}k+o(1).                 \tag{3}
$$

Keep the $r$ coordinates with $d_j\le s/3$, losing at most $162\delta k+o(1)$ coordinates. Choose a row for each, of the indicated leading position, and lift by ordered monomials to form $P_m\in M_{r,k}(R)$. Write $D_m$ for the diagonal of powers of the first generator minus one of exponents $d_j$ on these retained rows. Then $T_m=D_m^{-1} P_m$ has nonnegative entry degrees and has a right inverse of nonnegative entry degrees over $D_R$. Indeed the submatrix on the retained columns reduces modulo positive degree to an upper triangular matrix over the residue division ring with nonzero diagonal. Use pivot elimination.

Pull back the absolute form $B_{u,m}$ to $R_m^r$ by $P_m$ followed by $\phi_m$ and lift its skew matrix to a skew matrix $A_m$ over $R$. The matrix exists by $\Gamma_m$-invariance and the regular pairing, and a lift can be made skew by antisymmetrization. Put
$$
                     H_m=D_m^{-1} A_m (D_m^*)^{-1}.
$$
These skew matrices over $D_R$ can have entries of arbitrarily negative degree.

## 2. A limiting nonsingularity test

Fix any nonprincipal ultrafilter on the indices $m$, and take the constant value of $r$ on a set belonging to it. We shall use the following assertion. Let $\mu$ be the weak limiting probability on the compact parameter set of $\Theta_t$ in the matrix of fractions. There is a closed set $E$ of $\mu$-measure zero such that for any $\Theta\notin E$ and any matrices $\Theta'_m$ tending to $\Theta$ along the ultrafilter,
$$
                     H_m+T_m\Theta'_m T_m^*                               \tag{4}
$$
has inverses with entries of degree bounded below on a set belonging to the ultrafilter. This assertion also allows an additive error matrix tending to zero in the valuation.

Here are the details. Form the division ring $\mathscr D$ of sequences in $D_R$ whose degrees are bounded below along the ultrafilter, modulo sequences whose degrees tend to positive infinity along it. In these definitions a bound holds along the ultrafilter if it holds on a set belonging to it. Any nonzero class has a fixed finite degree along the ultrafilter and is inverted componentwise there. This gives the integer valuation and embeds $D_R$ as the constant sequences. Symbols commute, by the commutative symbols of $D_R$, and $*$ acts on symbols by the sign of their degree. The graded fractions include those of $D_R$. Invertibility of a matrix over $\mathscr D$ gives the claimed bounded inverse property for representatives: lift the inverse, then correct a product equal to the identity plus entries of positive degree by elimination with unit pivots.

First change basis by congruence on $H_m$ with both change and inverse of nonnegative degrees. Split off a block with inverse entries tending to zero, leaving a bounded block. For this, if the minimum entry degree tends to negative infinity, pivot on a diagonal of that minimum, or on a pair giving a two by two block if no diagonal attains the minimum. In the latter case both off-diagonal entries attain it and scaling the rows to minimum degree zero gives invertible reduction. The inverse entries of the pivot block have degrees at least the negative of the minimum. The congruence eliminating the cross terms thus uses coefficients of nonnegative degrees. Repeat on the remaining skew matrix, making each finite choice on a set belonging to the ultrafilter. The procedure stops in at most $r$ steps. If some minimum fails to be bounded below along the ultrafilter it tends to negative infinity there, so this covers all cases.

After the same change of rows on $T_m$, retain in $\mathscr D$ the rows corresponding to the bounded block. Denote these by $T$ and the residual bounded skew matrix by $H$. The rows of $T$ remain independent, by the bounded right inverse. In the perturbed matrix the divergent block still has inverse tending to zero, since the perturbation is bounded. Its Schur correction to the bounded block tends to zero as well. Consequently it suffices to take
$$
                     E=\{\Theta:H+T\Theta T^*
                                      \text{ is singular over }\mathscr D\}.
                                                                            \tag{5}
$$
For an empty bounded block take the empty set. Invertibility is open by the same unit-pivot argument, so this set is closed in the parameter space. This construction proves the assertion concerning (4) apart from the measure.

## 3. Measure zero over the larger division ring

By (2) of the matrix of fractions, $\mu$ is invariant under addition of $C Z C^*$ with $Z$ a skew matrix over $B$. The rows of $T C$ are independent over $\mathscr D$ since $C$ has a right inverse over $D_R$. We check for every fixed skew shift $H'$ that
$$
                         H'+(T C) Z (T C)^*
$$
is invertible over $\mathscr D$ almost surely for additive Haar $Z$. This implies $\mu(E)=0$ by averaging (5) and using translation invariance.

The radical proof of §3 of [the density calculation](R2119-uniform-positive-density-of-receivers-with-large-nondivisible-sha-over-the-wild-tower.md) works here with two modifications. For clarity, at any sample of deficient rank split off the radical by a fixed congruence over $\mathscr D$. For a nonzero radical basis row $x$ set $y=x T C\ne0$. Let $b$ be its minimum entry degree. Perturb $Z$ within the coset given by changing its entries in degrees at least a large odd $j$. Since $N$ preserves the filtration, the increment in the radical diagonal entry has degree at least $j+2b$. Its symbol at this degree is a nonzero linear function of the allowed perturbations.

Indeed use a single diagonal increment $f-f^*$ in a $B$-coordinate attaining that minimum, with $f\in R$ homogeneous to first order of weight $j$. In $N$-coordinates it acts by the diagonal of conjugates. Thus the symbol is a sum of the $N$-transforms of the initial polynomial with nonzero coefficients at the minimum entries, using the sign rule for $*$ and commutation of symbols in $\mathscr D$. These transforms on weight-$j$ polynomials are independent over the fraction field of the enlarged symbols for large $j$. To see this use variables $X,Y,Z_0$ of weights $1,w,w$ with the first on the axis. The polynomials can be written
$$
                  X^j P(Y/X^w,Z_0/X^w),\qquad \deg P\le\lfloor j/w\rfloor .
$$
An element of $N$ acts by a sign on $X$ and the plane action on $Y,Z_0$. The resulting points for the two ratios are distinct, since equality would give an element acting by a scalar on the adjoint space, as $w$ is odd. Only the identity does so. Interpolation at the finitely many distinct points is possible in degrees at most $|N|-1$ by products of affine linear polynomials. The corresponding full-rank minor remains nonzero over the enlarged field. Thus some monomial gives nonzero symbol, proving the claimed linear test over $\mathbf F_p$.

With conditional probability at least $1-1/p$ this symbol is nonzero. In the split basis the Schur correction has degree at least $2j-O(1)$, with the sample and basis fixed. Hence for arbitrarily small such neighborhoods the rank increases with probability at least $1-1/p$. Rank strata are measurable by the pivot conditions. If a deficient rank stratum had positive measure, surround it by an open set of measure less than $p$ times its measure. The indicated refining cosets inside this open set have disjoint maximal members covering the stratum, giving a contradiction on summing the bounds. This proves the almost-sure assertion and the measure claim of §2.

## 4. A finite rank estimate uniform in the receiver

Consider any sequence of primes $t=t_m\in\mathcal T$ different from $u$ with $\Theta_t$ tending along the ultrafilter to a point outside $E$. They need not be fixed. We ensure splitting at $t$ separately in each of the $r$ rows. For each row of $P_m$ there is a nonzero left multiplier in $R$ of degree $b_j=O(s^{2/3})$ putting the image of the row into the characters split at $t$. Indeed on the coefficients of degree at most $L$ these splitting conditions are at most $|N|a_m/s$ scalar linear equations. Choosing $L$ a sufficiently large constant times $s^{2/3}$ gives more variables by the bound for $F(L)$, without truncation for large $m$. All constants are independent of $t$. Let $V_m$ be the diagonal of these multipliers and put
$$
                    D'_m=V_m D_m,\qquad e_j=d_j+b_j .
$$
The rows $V_m P_m$ now map to the common finite splitting space at $u,t$, and all left linear combinations give the corresponding maps from the entire regular source. Write $A'_m$ for a lift over $R$ of the matrix of the pullback of $B_{t,m}$ by these rows. On this source the difference of the two absolute forms is the pulled-back $D_{tu,m}$. By (1) of the matrix of fractions we have
$$
    (D'_m)^{-1} A'_m ((D'_m)^*)^{-1}
                    = H_m+T_m\Theta_t T_m^*+\text{error}
$$
with error of degree at least $s-w-2\max e_j\to+\infty$. This uses $d_j\le s/3$. By §2 the normalized matrix has an inverse of bounded-below degree along the ultrafilter. Hence, for some fixed $M\ge0$,
$$
                        \nu((A'_m)^{-1}_{ij})\ge -e_i-e_j-M .             \tag{6}
$$

We detail the conversion of (6) to a finite rank. Put $L=3s$. Map rows over $R$ by $A'_m$ and truncate the output in coordinate $j$ at degree $L+e_j+M$. Inputs taken in coordinate $i$ from ordered polynomials of degrees below $L-e_i$ map injectively into those quotients. Indeed if all outputs have at least the indicated degrees, multiplication by the inverse gives input degrees at least $L-e_i$ by (6). Thus the cokernel after truncating all outputs at $L$, and hence also after reduction to $R_m$, has dimension at most
$$
                    \sum_j\big(F(L+e_j+M)-F(L-e_j)\big).
$$
Here we use the whole source over $R$ for the cokernel and then its reduction, since all terms of weight at least $3s$ die at level $m$. Dividing by $a_m$ gives
$$
        \sum_j\left(9\frac{d_j}{s}+\frac13\left(\frac{d_j}{s}\right)^3\right)
                            +o(1)\le \big(9(6\delta)^{1/3}+2\delta\big)k+o(1)
$$
by (3) and $b_j=o(s)$. The scalar rank of the pulled-back form is the ordinary rank of the row map since the regular permutation pairing is perfect. This bounds the rank of the actual $B_{t,m}$ from below, and the latter on finite split classes is bounded above by $\dim Q_{t,m}$ by (4) of the simultaneous splitting calculation. Charging the discarded rows gives
$$
              \frac{\dim Q_{t,m}}{a_m}\ge
                     \big(1-9(6\delta)^{1/3}-164\delta\big)k-o(1)           \tag{7}
$$
along the ultrafilter. Since $k\ge |N|/2$ and $\delta\le 4/n$, division by $|N|$ gives at least $c_p-o(1)$ for large $p$.

## 5. The two quantifiers

For (2) fix a nonprincipal ultrafilter containing $\mathcal I$. Its one closed exceptional set $E$ has measure zero under the limiting distribution of $\Theta_t$. Thus by weak convergence the primes with $\Theta_t\in E$ have relative natural density zero. For any other prime distinct from $u$, use the constant sequence in (7). This proves (2).

If the uniform assertion fails, take $m_i\to\infty$ strictly increasing and $X_i\to\infty$ with at least a fixed positive proportion of primes satisfying (1), omitting $u$. Use a nonprincipal ultrafilter containing these indices $m_i$ and the corresponding $E$. Choose an open neighborhood of $E$ whose closure has measure less than half that positive proportion. Such a neighborhood exists in the compact metric parameter space by shrinking metric neighborhoods of the closed null set. By weak convergence, for every sufficiently large $i$ there is a prime counted in (1) with $\Theta_t$ outside the neighborhood. Select one at each such index. Its matrices have an ultrafilter limit in the closed complement of the neighborhood by compactness. Formula (7) for this sequence contradicts (1). This proves the theorem.
