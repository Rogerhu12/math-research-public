# The actual Gaussian Atkin–Lehner components and their elliptic-unit first coefficients

This is a reference calculation on the actual four-place packets of the twenty-third supplement. It keeps the Gaussian optimal marking, the original dyadic transfer, the integral elliptic-unit classes and their local coefficient rings. The original genus evaluation remains a separate functional.

## Part I. Components at the optimal Gaussian marking

Use the four-place packet of the twenty-third supplement, with its nonzero localized pairings at $12$ and $34$ and all other off-diagonal pairings zero. Write $S=\{1,2,3,4\}$, and let $m=p^a$ be the exact common $p$-part of the four $q_i+1$. Fix one allowed study embedding and one Gaussian character $\eta$ of order $m$ at every $q_i$. Let $f^K$ be the integral primitive quaternionic test vector in the Gaussian dyadic line, and $x_K$ the optimal Gaussian class used there. For each $i$, let $W_i$ be right translation by a uniformizer normalizing the local embedding of the unramified quadratic field. Its square is central, and the central character is trivial. On the local pair of characters $\eta_i^{\pm1}$ it interchanges the matching lines. For $J\subset S$ put $W_J=\prod_{i\in J} W_i$, and let $g_J$ be the reduction of $(W_J f^K)(x_K)$. The local character for the toric sum is always the inverse of the actual right character of the vector. Thus all four local repetitions cancel before the integral period is reduced. Since $K=\mathbf Q(i)$ has class number one, the resulting period in every orientation is this single value.

One has
$
 \{J:g_J\ne0\}=\{\varnothing,\{1,2\},\{3,4\},S\},
 \qquad g_J=g_{S\setminus J}.
$
In particular at least two genuinely different simultaneous Atkin–Lehner eigenspaces with two plus signs and two minus signs occur on the residual form, with unit evaluations at the Gaussian marking. The four $q_i$ were chosen above genuine complex conjugation in the fixed old field, so $\chi_{137}(q_i)=+1$ and the other original twist has sign $-1$ there. This is the two-and-two distribution required by the weak signed-genus reciprocity theorem.

To prove the assertions, abbreviate $\eta_J=\prod_{i\in J}\eta_i$ with trivial other components. The change of local matching in the Gaussian period replaces its two Rankin factors by
$
        L_K(\psi\eta_J^2,1)\quad\hbox{and}\quad
        L_K(\psi\eta_{S\setminus J}^2,1),
$
up to inversion of the original generators. At the four $q_i$ the matching local factors are always $(q_i-1)/q_i$; at 2 the angular character is trivial and the fixed Gaussian vector is unchanged. Norms of the polarized vectors are preserved by translation, and the ray fibers and their measure are the same. Consequently Cai–Shu–Tian (2-1) compares their product exactly with the squared absolute value of the new single evaluation, using the same factor as at $\varnothing$.

Each new place changes the sign of a single Gaussian central value by $-1$. Indeed the local inducing character in unitary normalization has unramified part with value $-1$ at $q_i$. The anticyclotomic $p$-power character on the unramified quadratic extension has conductor exponent one, is trivial on rational scalars, and takes value one on a trace-zero element: the latter class has order two modulo the scalars. The Fröhlich–Queyrut local root number for this character is therefore one; the unramified twist multiplies it by $-1$. The induction constant and the other original local signs are unchanged. The dyadic uniformizer class of a projective unramified odd-order character is trivial, and the base global sign is plus. Thus every odd-support Gaussian central value vanishes. In particular $g_J=0$ for odd $|J|$.

For a pair $J$ rerun the primitive cyclic trace-kernel calculation of the twenty-third supplement with two places. At each place it has the same residual transverse local condition, the same single rational Tamagawa digit and no new $p$-torsion. The old local conditions and period comparison are unchanged. At the pairs $12,34$ the two-by-two localization matrix is invertible. Hence the corresponding fully transverse Selmer group vanishes. Burungale–Tian and Burungale–Flach, followed by the individual Finis lower bound, give valuation $2/\varphi(m)$ for every such two-place primitive value divided by $\Omega_E$, at the chosen study embedding. At a cross pair the two-by-two matrix is zero, and this residual Selmer group has dimension two. The full-support integral Gaussian quotient for these two places cannot be a unit. If it were a unit, every full-order value, including all coefficients in every primitive Galois orbit, would have valuation exactly $2/\varphi(m)$. In particular they are nonzero. Rank-zero modularity and the rank-zero BSD formula for the actual trace kernel, with its two Tamagawa digits and unit period quotient, would give zero Mordell–Weil rank and trivial $p$-primary Sha, contradicting the nonzero residual Selmer group. The same argument applies at either coefficient embedding and uses the unit test on the entire local integral group algebra quotient. At all full-order characters of a cross pair the valuation is therefore strictly greater than $2/\varphi(m)$, or the value is zero.

For completeness the comparison of the two conjugate evaluations at each orientation retains the marking. Choose a rational normalizer $j\in B^\times$ inducing the nontrivial automorphism of $K$. Multiply by a Gaussian idèle to make its good spherical components preserve the chosen lattices and its four moving components agree with the chosen $W_i$, up to local Gaussian units. At 2 the action of the normalizer on the one-dimensional $K_2^\times$-invariant line is $+1$. This sign can be checked in the algebra ramified only at 2 and infinity: there the original nonzero Gaussian period has one point, since $L(E,1)^2\ne0$ and all matching local factors are nonzero, and the rational quaternion $j$ acts trivially on its evaluation. All odd local components can be corrected into the spherical level by the Gaussian idèle, and the weight-two infinite component is trivial. The normalizer at 2 is the same coset modulo $K_2^\times$ for the moving algebra. Correcting $j$ at a moving place contributes only a $p$-power root of unity to the matching character, hence one after reduction. Applying the involutions to the oriented toric periods now gives $g_{J^c}=g_J$. More explicitly the conjugation relation uses the class representatives and replaces the Gaussian torus parameter by its conjugate; its inverse character was chosen at every orientation, and $x_K$ represents the sole old Gaussian class. Complex conjugation of $f^K$ itself is a common scalar multiple of $W_S f^K$ by global multiplicity one and the local one-dimensionalities. That scalar is a unit at the chosen place by the simultaneous primitive normalization. Thus the two conjugate evaluations occurring in the squared period have proportional residues $g_J,g_{J^c}$; the product is a unit exactly when $g_J\ne0$. The preceding valuation calculation and the two known units at $\varnothing,S$ prove the support assertion.

The commuting operators $W_i$ preserve the integral fine-level module. The residual vector descends at each $q_i$ to maximal level since its right character reduces to one. Write $e_\nu=2^{-4}\prod_i(1+\nu_i W_i)$ there. The exact residue calculation gives
$
  16(e_\nu\bar f^K)(x_K)
     =(1+\nu_1\nu_2\nu_3\nu_4)(g_\varnothing+\nu_1\nu_2g_{\{1,2\}}).
$
Both entries in the last parenthesis are nonzero before addition, so in odd characteristic their sum and difference cannot both vanish. Among the six distributions having exactly two minus signs, two have $\nu_1\nu_2=+1$ and four have $\nu_1\nu_2=-1$. This proves the simultaneous eigenspace assertion, including its explicit test.

The result also gives global nonzero vectors with the original dyadic test in these eigenspaces. Indeed a fixed integral operator at 2, obtained by a translate followed by projection onto the Gaussian toric line, sends the original $k_2^\times$-invariant line to the Gaussian line by a fixed nonzero scalar. Its denominator and that scalar are units outside a fixed set of study primes by irreducibility and toric multiplicity one in the fixed dyadic type. It commutes with every $W_i$. Thus nonzero evaluation above implies that the corresponding projection of the original dyadic vector is nonzero and has a unit at some fixed dyadic translate of $x_K$. The evaluation summed over optimal embeddings of $k=\mathbf Q(\sqrt{-30003})$ with its original genus character is a separate functional. Its nonvanishing remains to be proved.


## Part II. The original first mixed coefficients as localization determinants

Let $K=\mathbf Q(i)$, $E:y^2=x^3-x$, and use the Gaussian Hecke character $\psi$ and elliptic period $\Omega_E$ of the twenty-third supplement. The calculation below concerns the actual elliptic-unit Euler system for this fixed rank-zero curve. It gives a first-digit identity at either type of study prime. In its four-place application it determines the squares of the ratios of the Gaussian marked amplitudes, without identifying the genus functional of $k=\mathbf Q(\sqrt{-30003})$.

Let $p>3$ be sufficiently large. Fix one Gaussian coefficient place at $p$, put $O=\mathcal O_{K,\mathfrak p}^{\wedge}$ and $k_p=O/p$. For inert $p$ this is the unramified quadratic ring; for split $p$ use the selected factor of the Gaussian decomposition. Write $T$ for the corresponding rank-one $O$-summand over $G_K$ of $T_p({}^tE)$, using the principal polarization, and $V=T/p$. Take a finite set $S$ of allowed rational primes inert in $K$, prime to the fixed bad primes, with $p\mid q_i+1$. Put $m_i=p^{v_p(q_i+1)}$. The maximal $p$-ray field of conductor $\prod_{i\in J}(q_i)$ over $K$ has group $G_J=\prod_{i\in J}\langle\gamma_i\rangle$ of orders $m_i$. The global class number and the Gaussian units contribute no $p$-part, and the quotient by rational residue scalars is the entire local $p$-quotient. In fixing each generator and embedding we use the same choices on all subsets. Another member of $S$ splits completely in the one-prime ray field: its Gaussian ideal has a rational generator and every other angle is projective. The local extension at $q_i$ on adding $i$ is totally ramified.

Use the actual Gaussian integral finite sum $K_J\in\mathcal O[G_J]$ with values $\Omega_E^{-1}L_K(\psi\xi^{-1},1)\prod_{\xi_i=1}(1+1/q_i)$, as in the twenty-third supplement. Here and below a fixed unramified enlargement for integral coefficients is harmless. Write $N_i=\sum_{j=0}^{m_i-1}\gamma_i^j$. After removing the faces by $\prod_{i\in J}(1-N_i/m_i)$, divide by $\prod_{i\in J}(\gamma_i-1)$ in the quotient by the $N_i$ as in that supplement. Let $M_J$ be the residue of its augmentation. Thus
$
 M_J=\sum_{\mathbf j}\left(\prod_{i\in J}j_i\right)[\gamma^{\mathbf j}]K_J
 \pmod p,\qquad M_\varnothing=L(E,1)/\Omega_E\pmod p.
$
In particular $M_\varnothing$ is a unit outside fixed study primes. A factor $N_i$ in the integral formula for the removed faces has zero mixed reading, because $\sum j=m_i(m_i-1)/2$ is divisible by $p$.

### The actual local readings of the Euler system

Use the normalized, twisted elliptic-unit Euler system of the fifteenth supplement, now for $d=1$. First twist Kato's units on the full $p$-ray tower by the integral generator of $H^1(E(\mathbf C),\mathbf Z)$, and only then restrict to the cyclotomic tower retaining each tame level. A smoothing ideal prime to the chosen finite set can be removed integrally: choose Frobenius $-1$ on $E[p]$, of norm 1 modulo $p$, so that the twisted smoothing operator is a unit modulo group augmentation. This choice exists by Gaussian CM inertia also at a split study prime, using the two study places for scalar $-1$. Write $z_J\in H^1(K(J),T)$ for the resulting unaveraged class. Rubin's derivative $C_J\in H^1(K,V)$ restricts to $\prod_{i\in J}D_i z_J\bmod p$, where $D_i=\sum_{j=0}^{m_i-1}j\gamma_i^j$. Use Rubin, *Euler Systems*, Lemma 4.4.13(ii) and Theorems 4.5.1 and 4.5.4. Admissibility follows from $\operatorname{Fr}_{(q_i)}=-q_i\equiv1\bmod p$ on $V$ and $\mathbf N(q_i)=q_i^2\equiv1\bmod p$.

At $i$ fix coordinates $f_i,s_i$ for the finite and singular components. Use the $V$-value at a lift of residue Frobenius in the local ray kernel for the first coordinate, and the value at a tame lift of the chosen $\gamma_i$ for the second. The intrinsic transverse class has $f_i=0$. For the actual derivative classes,
$
 f_i(C_J)=0\quad(i\in J),\qquad
 s_i(C_J)=t_i f_i(C_{J-i})\quad(i\in J),                         \tag{1}
$
with $t_i\in k_p^\times$ independent of the other members of $J$. For the first equality, the integral local class $z_J$ is unramified even at this conductor place. Indeed the unramified lattice $T$ has its tame singular quotient contained in $T(-1)^{\mathrm{Fr}=1}$, which vanishes since its Frobenius on $T$ is $-q_i\ne q_i^2$. Total ramification leaves the residue field unchanged. On the local unramified class $D_i$ acts by $\sum j=0\bmod p$. The other factors can permute the split places and do not change this argument. This uses the actual rational-inert packet: every other tame ray is completely split here. In a general Euler-system packet an extra unramified local extension of p-power degree can leave an unramified restriction kernel, so the finite coordinate would not follow from this argument. The restriction of $C_J$ to the local ray kernel is therefore zero. The second equality is the finite-to-singular comparison in Rubin's Theorem 4.5.4. In the common coordinates of his Definition 4.5.3 the polynomial $Q_{(q_i)}$ is the nonzero constant $-1\bmod p$, since the Euler polynomial is $1-X\bmod p$ on this rank-one module. Different bases only change the unit $t_i$.

There is a common scalar quotient of the $p$-relaxed local conditions, with kernel the usual ones. Its reading $L_p$ on the classes satisfies
$
 \frac{L_p(C_J)}{L_p(C_\varnothing)}
          =\left(\prod_{i\in J}\epsilon_i\right)\frac{M_J}{M_\varnothing},
       \qquad \epsilon_i\in\{1,-1\}.                                  \tag{2}
$
The fixed signs record inverse Artin conventions in taking the identity coefficient and may be absorbed in the choice of angular coordinates. Here are details keeping the local periods and the change of depth. At an inert study prime take $p\exp^*$ in the fixed Néron frame. The Betti identity coordinate in the induced lattice of $\operatorname{Res}_{K(J)/K}E$ in Burungale--Flach, Propositions 3.1 and 3.3, gives the regular tuple $u(p+1)K_J$ exactly as in the fifteenth supplement. All completions over $p$ equal $K_p$. Neither the Shapiro map nor the identity Betti vector divides by the group order. The one omitted study Euler factor is $1+1/p$.

At a split study prime take the Gaussian summand and the study completion at which it is the étale line, so its dual has the connected formal direction in the local duality pairing. The selected summand at the other study completion is connected; there its entire residual $H^1$ is finite. Indeed the nonanomalous unit root $\alpha$ is different from 1 modulo $p$, by full rational two-torsion and Hasse for all large $p$, and there are no local residual invariants for the representation or its Tate dual. Thus at the étale place the full $H^1$ has dimension one and its finite subgroup is zero. At the inert study place the full local $H^1$ has dimension two over $k_p$, with a finite line by the elliptic Kummer condition. In both cases $p\exp^*$ is integral: the connected dual elliptic logarithm has lattice $pO$, and the unramified local different is trivial. This argument also works over the unramified extensions of $p$-power degree at the split study places, since the unit root remains nonanomalous in their residue fields. Local residual classes lift to integral cohomology at the indicated base completion since $H^0$ of the residual Tate dual is zero.

For split $p$ use a chosen embedding of $K(J)$ at that study place. The regular tuple is obtained by taking all conjugates of the Bloch--Kato reading in the unramified closure; it need not live on completely split local places. The same induced integral Betti identity coordinate and BF period comparison apply. The two removed study Euler factors, multiplied by $p$, give a group-ring factor of the form
$
        (1-\alpha^{-1}X)(p-\alpha X^{-1})
$
up to swapping the two inverse Frobenius labels. The augmentation is a unit whose value modulo $p$ is $1-\alpha$; the two prime ideals above $p$ have inverse Artin images in the angular ring. Thus this fixed-augmentation factor is sufficient even though it need not act by a scalar on the original regular tuple. Modulo $p$ the face pushes of $K_J$ are zero. Acting by all $D_i$ yields, up to the fixed angular signs, $M_J\prod_i N_i$, on which every group-ring factor acts by its augmentation. The termwise comparison at the chosen completion therefore descends to (2). The empty reading is a unit; these explicit local maps do induce the one-dimensional quotient just described. This proves (2) for either study splitting type.

### The determinant

Write $c=C_\varnothing$ and $w_i=f_i(c)$. We take the $q_i$ with all $w_i\ne0$. These tests can be imposed together with the four-prime conditions of the twenty-third supplement. To see this, Shapiro identifies the selected Gaussian axis with the corresponding induced $E[p]$-system over $\mathbf Q$ after extending the residue coefficients if necessary. The empty class has nonzero nonfinite localization at $p$ by (2), whereas the previously prescribed one-place classes and all the fixed point classes are finite at $p$. The empty class therefore supplies a translation independent of those previously specified for its own residual representation. More explicitly over a larger residue field one may take the coordinates of that class in a basis over $\mathbf F_p$ and retain a linear functional of the coordinates with a nonfinite base localization. Over the torsion field the residual images are simple; Sah's scalar $-1$ or the prime-to-$p$ residual quotient gives injective restriction. Prescribing a nonzero value on the plus line of a rational Frobenius above complex conjugation gives nonzero evaluation at $(q_i)$: on squaring one obtains $1+c_{\mathrm{Gal}}$, and the resulting plus vector projects nontrivially to the selected Gaussian axis. This condition can be added each time a new $q_i$ is selected, without changing the transverse block prescription, the fixed old ray or the six original point tests.

Let $b_i\in H^1(K,V)$ be the base class usual everywhere except for a relaxation at $q_i$, normalized by $s_i(b_i)=1$. The usual group and its dual vanish: this follows from the ground rank-zero calculation over $\mathbf Q$, restriction to $K$, and multiplication by $i$ interchanging the rational plus and minus spaces (then project to the chosen Gaussian summand). The rational one-prime class in the twenty-third supplement restricts with nonzero singular part, has zero transverse Frobenius coordinate, and supplies this normalized $b_i$. In particular $X_{ii}=0$, where $X_{ij}=f_i(b_j)$. For any distinct $i,j$ the entry is the corresponding rational finite localization times a unit from the row and a unit from the column: unramified quadratic restriction multiplies the rational plus reading by two, and the selected Gaussian projection of the rational Frobenius line is nonzero. Thus the specified cross-block zero entries are retained. With the rational finite/singular Tate bases the matrix is skew-symmetric up to these diagonal unit scalings, by global reciprocity.

The space relaxed at $p$ and $J$ and usual elsewhere has basis $c,(b_i)_{i\in J}$. Indeed the local quotient at $p$ is one-dimensional and detected by $c$, the singular coordinates are detected individually by the $b_i$, and a class in the joint kernel is in the zero usual group. Write
$
  C_J=A_J c+\sum_{i\in J}u_{J,i}b_i,\qquad A_\varnothing=1 .
$
For $J\ne\varnothing$, with $w_J=(w_i)_{i\in J}$, one has the exact residue identities
$
 \begin{split}
 A_J&=(-1)^{|J|}\det X_J\ \prod_{i\in J}t_i,\\
 u_J&=(-1)^{|J|+1}(\operatorname{adj}X_J)\,w_J
                       \prod_{i\in J}t_i .                            \tag{3}
 \end{split}
$
Here $X_J=(X_{ij})_{i,j\in J}$. There is no nonsingularity condition on $X_J$ or any of its proper submatrices. To check the assertion induct on $|J|$. The second formula is forced componentwise by (1):
$
 u_{J,i}=t_i\left(A_{J-i}w_i+\sum_{j\in J-i}X_{ij}u_{J-i,j}\right).
$
Expand by the $i$th row the determinant of the matrix obtained from $X_J$ by replacing its $i$th column by $w_J$. Equivalently its determinant is
$\det(X_{J-i})w_i-X_{i,J-i}\operatorname{adj}(X_{J-i})w_{J-i}$;
this is a polynomial identity, valid also for singular submatrices. It gives the claimed $i$th component, including the one-element case $u_{\{i\},i}=t_iw_i$. The first formula then follows from $0=A_J w_J+X_Ju_J$ by (1), the adjugate identity, and any nonzero component of $w_J$. This proves uniqueness even for singular subsets.

By (2) the $A_J$ are the original first mixed coefficients with a common empty normalization and one angular sign per member. In the sparse four-place configuration this gives
$
               M_{\{1,2\}}M_{\{3,4\}}=M_\varnothing M_S
                  \quad\text{in the residue field}.                   \tag{4}
$
In particular no unknown period, determinant of a chosen cohomology basis or companion modular form occurs in (4).

For the Gaussian Atkin–Lehner marking in Part I, put $g_0=g_\varnothing$, $g_{12}=g_{\{1,2\}}$. The primitive value for $J$ with fully supported exponents $2a_i$, divided by $\Omega_E\prod_{i\in J}(\eta_i^2(\gamma_i)-1)$, has residue $M_J$ by the integral full-support quotient. The four denominators in the two products compared by Waldspurger therefore cancel literally. The comparison on the one Gaussian torus has identical volume, quaternionic norm, dyadic data and the four factors $(q_i-1)/q_i$ for both choices. The global normalizer and complex conjugation in Part I identify the conjugate ratios with the same ratios on reduction. Thus (4), at the four selected full-order directions, gives
$
                   (g_{12}/g_0)^2=1 .
$
For these packets the Gaussian evaluations of the simultaneous $W_\nu$-projections are consequently nonzero on exactly one of the two four-element sets
$\{\nu:\prod_i\nu_i=1,\ \nu_1\nu_2=\pm1\}$.
Depending on this remaining sign, two or four of these have the original two-and-two visibility. The calculations use the original elliptic units and the original Gaussian point. They do not determine the period of the genus character on its optimal $k$-classes.

Sources: the fifteenth supplement for the integral elliptic-unit twist, the regular Betti coordinate and the inert-study local logarithm; Rubin, *Euler Systems*, Lemma 4.4.13(ii), Definition 4.5.3, Theorem 4.5.4 and Corollary 4.5.5, https://www.wstein.org/people/rubin/book/hEulerSystems.pdf ; Burungale--Flach, Propositions 3.1 and 3.3, https://arxiv.org/pdf/2206.09874 ; the twenty-third supplement and the Gaussian Atkin–Lehner marking for the actual four-place choice and the marked squared-period comparison.


Project references: [four-place Gaussian unit and exact primitive coefficient lattice](R57-twenty-third-supplement-a-unit-at-the-optimal-gaussian-cm-point-on-four-prime-packets.md), fef470e3; [actual period normalization](R57-twenty-second-supplement-the-actual-four-prime-quaternionic-period-normalization.md), 29768f1e; [weak-prime usual Selmer reciprocity](R57-twenty-fifth-supplement-signed-reciprocity-at-the-weak-inert-primes.md), bb642ef5; and [the integral elliptic-unit twist and original inert local reading](R57-fifteenth-supplement-the-original-inert-moment-and-the-twisted-elliptic-unit-derivative.md), 7eaa34c5. The known two-place primitivity is used as input; the new assertions are the specified marked W-components and the exact compatible coefficients in Part II.
