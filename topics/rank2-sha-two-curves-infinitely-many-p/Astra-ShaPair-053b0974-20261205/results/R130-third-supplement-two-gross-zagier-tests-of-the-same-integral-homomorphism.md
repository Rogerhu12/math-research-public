# R130 third supplement: two Gross–Zagier tests of the same integral homomorphism and the relative point index

Work on the **intersection** of the following actual packets, for the 137 row. Use R130, its two integral supplements, and the R126 admissible full-old division data, with $K=\mathbf Q(i)$, a sufficiently large split study prime $p$, an inert division prime $\ell$ and $p\parallel\ell+1$. Impose also the R57/R59 hypotheses for the rank-one positive and rank-zero negative moving varieties and the marked residual Selmer comparison on this same pair. The fixed negative field is $J=\mathbf Q(\sqrt{-311})$. R57 does not assert that its large prime factors $p$ split in $K$. No infinitude for this intersection is used here. All fixed-level indices, fixed clearings and the finitely many primes of the nonzero old algebraic constants in the proof are excluded.

Let $E=E_{137}$, $\tau=\chi_{137}\circ N_K=\eta\eta^c$, $\beta_0=\epsilon_J\circ N_K$, and $\beta=\tau\beta_0$. Let $H/K$ denote the Gaussian ring-class extension of degree $p$ at $\ell$, with Galois generator $\sigma$, corresponding to the deck operator $h$ of $Y\to X$ in R130. In the original notation $D'$ is the degree-corrected single CM lift with its complete old $\eta$-trace. Fix a nonzero integral $r:J_Y\to E$ in the physical elliptic Hom of the coefficient-trace supplement, including both Gaussian places, with $r^\sigma=rh$. For $\delta$ in the old Galois factor its character is $\eta(\delta)$: on the selected CM line the target character is $\rho\tau$, the underlying source is $\rho\eta^c$ times the new ring-class character. The latter is trivial on the old complement and the quotient of old characters is $\eta$. Consequently
$$
 P=r(D')\in E(H)_{\mathrm{free}}^{N=0}.
$$
Indeed $D'$ has character $\eta$ on the old group, and $\sum rh^a=0$. Extend the old trace field by fixed prime-to-$p$ data when comparing the two tests below. Pulling an original trace to a common fine model can introduce a repetition by a fixed integer. We preserve the actual scales of both unaveraged traces, permitting once-for-all denominator clearing.

Write $y=y_{137}$ for R59's fixed quartic fibre, in this same free norm-zero group $M$. The coefficient ring $S=\mathbf Z[i,\zeta_p]$ acts with $\zeta_p=\sigma$. The rational module is a line over $F=K(\zeta_p)$ by R57/R59. All characterwise heights below are taken on the same Hermitian leg $(E(H)_{\mathrm{free}}\otimes_{\mathbf Z[i],\iota}\mathbf C)$, with its conjugate polarized dual and the same chosen complex embedding $\iota$. We do not replace it by an average over the two Gaussian embeddings. We prove $P\ne0$ and compute the two-place index of $P/y$, the scalar $\kappa\in F^\times$ with $P=\kappa y$.

## A different old torus character on the identical map

Use the corrected outgoing $\Pi_j=\operatorname{AI}(\rho\eta^c\theta^j)$ for $1\le j<p$, where $\theta(\sigma)=\zeta_p$, and $x=\zeta_p^j$. Use the same complex CM embedding and the Hermitian idempotent $e_x=p^{-1}\sum_a x^a h^a$ throughout. Rename both Fourier signs simultaneously if using the inverse Artin orientation. The actual trace corresponding to $re_x$ with character $\eta\theta^j$ is
$$
 p\,re_x(D')=\sum_a x^{2a}\sigma^a P=:\mathcal F_{2j}(P).
$$
Here $\sigma P=rh^2(D')$, and multiplication by 2 permutes the deck indices.

For the second test use $\eta^c\beta_0\theta^{-j}=\eta\beta\theta^{-j}$. Use $re_x W_\ell u$ on the **same** coefficient realization. The operator $W_\ell$ is the division normalizer of R130. At 137, $u$ implements the split torus Weyl interchange; at 311 it translates the unramified vector to one neighbour of the maximal vertex; elsewhere $u$ is the identity. Interpret right translations on a common fixed old refinement of the tower. Equivalently incorporate the moved factors into the local CM markings and use the paired dual translations. All correspondences at these two primes have fixed levels and scalar conventions independent of $p,\ell,j$.

Let $D'_{\beta}$ be a single lift at $\ell$ with complete old $\eta^c\beta_0$-weights in these data. Equivalently compute the torus integral on the common refinement before applying $u$, with a full fibre over the moved test's old stabilizer. Its conductor at 311 really includes the residue torus. The fixed away-$\ell$ refinements and traces commute with the deck. They are defined over a fixed old field, and on the new degree-$p$ quotient still $(D'_{\beta})^\sigma=hD'_{\beta}$. Use the original degree correction with an inert good auxiliary prime away from the new fixed levels. Its Hecke trace is zero on every $\Pi_j$, so the correction acts identically after applying the maps. The old group can be taken independently of $H$: its fixed ray fields and auxiliary marks have bounded degrees and $H/K$ has prime degree $p$ totally ramified at $\ell$.

Each of the points
$$
 rW_\ell u h^t(D'_{\beta})=b_t R,\qquad 0\le t<p,                    \tag{1}
$$
is on a *fixed* elliptic Mordell–Weil line. Indeed $(rW_\ell u)^\sigma=rW_\ell u h^{-1}$ and the new Galois actions cancel on every term. The old Galois actions multiply to $\eta\,\eta^c\beta_0=\beta$, by the same Hom character just computed; right translation on the canonical tower commutes with Galois. Rational finite twists have inverse equal to themselves. Thus descent on the elliptic target gives $E^\beta(K)$, identified with $E_{311}(K)$: twisting $E_{137}$ by $-137\cdot311$ and removing the square factor $137^2$ gives this fixed model. In (1) this one fixed isomorphism is understood. In the free group descent from an equality modulo torsion can only cost a fixed prime-to-large-$p$ multiplier from the old trace or the fixed quadratic isomorphism: alternatively take integral degree-zero divisors first, where the equalities are exact. The equality $\sum rh^t=0$ gives $\sum_t b_t=0$.

Here $R$ is a fixed generator over $\mathbf Z[i]$ of the free rank-one group of $E_{311}(K)$, or any fixed finite-index generator with its denominator retained. For a direct analytic rank check one can run the published R57 integer certificate function $\texttt{rankOneCertificate}(311)$: $B=9952$, integer lower sum $330913796/10^8$, tail at most $622/4294967296$ for $L'(E_{311},1)/2$. The sign is negative. Gross–Zagier–Kolyvagin gives rational rank one; over $K$ the opposite conjugation eigenspace is carried to the first by $[i]$, and their sum has index a power of 2. The fixed generator can therefore also be taken rational up to a fixed index. The coefficients $b_t$ are Gaussian integers after fixed clearing. Define
$$
 B_j=\sum_{t=0}^{p-1}x^{-t}b_t,\qquad k_j=B_j/(x-1).                    \tag{2}
$$
The last quotient is integral away from the fixed clearings, by the zero sum. The complete unaveraged $\ell$-trace for the second test is $p\,re_xW_\ell u(D'_\beta)=B_jR$, since $h^aW_\ell=W_\ell h^{-a}$. In the normalization of the *integral* primitive Fourier Hom of R130, evaluation is a cyclotomic unit times $k_jR$, by its coefficient-different formula. In particular the first digit of $k_j$ at a chosen Gaussian place is $-\sum_t t b_t$ in its residue field. This integer derivative includes the full 311 and 137 old data.

## The two complete height formulae

Use the central arithmetic variable $s=1$ and write
$$
 L^+_a(s)=L_K(\rho\tau\theta^a,s),\quad
 L^-_a(s)=L_K(\rho\tau\beta_0\theta^a,s),\quad e=p-1.
$$
The Rankin factors for the first test are $L^+_{2j}$ and the fixed $L(E_1,s)$. For the second they are $L(E_{311},s)=L_K(\rho\beta_0,s)$ and $L^-_{2j}$. Indeed restriction to $K$ and multiplication by $\eta^c\beta_0\theta^{-j}$ gives $\rho\beta_0,\bar\rho\tau\beta_0\theta^{-2j}$; conjugate the ideals of the second Hecke series. R57 supplies $L^{+\prime}_{2j}(1)\ne0$ and $L^-_{2j}(1)\ne0$. Both derivatives occur on the chosen $\rho$-slot. The other components have zero rational Mordell–Weil rank, for $E_1$ and for the R57 negative companion respectively.

We spell out why the *same* global scalar multiplies the two formulae apart from their specified local and orbit factors. Use the general Gross–Zagier height formula of Yuan–Zhang–Zhang, in Cai–Shu–Tian (2-4), with the same Haar measures and a vector paired with its polarized dual. Over characteristic zero one can factor the $\Pi_j$ component through its rational automorphic abelian variety with external coefficients in the chosen embedding. Write $f_j$ for its test and $\alpha_j$ for the elliptic coordinate over the common CM field such that $r e_x=\alpha_j f_j$; the second test is $\alpha_j f_j W_\ell u$ with the *same* $\alpha_j$. Existence follows by the rational isotypic decomposition, elimination of the orthogonal packets by Hecke, and the multiplicity-one line of complete old/deck type. The absolute height scaling on the selected inducing slot is the action of $\alpha_j^\dagger\alpha_j$; after the coefficient embedding it is a positive scalar. Both toric points have zero complementary slot as just shown. Thus this scalar multiplies both heights equally. Equivalently apply Weil restriction and the product polarization: the new $p$ coordinates of the induced map are $rh^a$; their Gram matrix is the circulant with entries $rh^{a-b}r^\dagger$, having $x$-eigenvalue $D(x)$ from the polarized Fourier supplement. Fourier projection of a point divides its full character sum by $p$, and summing the $p$ orthogonal coordinate heights multiplies by $p$. Fixed old factors and the same depth of the two $\ell$-orbits occur on both sides. This argument uses the rational CM summands only in the complex comparison; the lattice and the points (1) remain integral. It makes no hypothesis on the valuation of $D(x)$, a Hida period, or an isogeny.

On the common level the invariant Hom norm of $f_j W_\ell u$ paired with its dual equals that of $f_j$, by the invariance under two simultaneous right translations. The area, adjoint $L$-value, Archimedean factor, and $\ell$-level normalization agree. At $\ell$ both depth-zero characters occur in the restriction to the unramified torus and are exchanged by $W_\ell$; the two normalized local integrals equal $1-\ell^{-1}$ as computed in the polarized Fourier supplement. At 2, $-311$ is a rational 2-adic square, $\eta_2=\eta_2^c$, and the new unramified odd character on the ramified quadratic torus is trivial. Both tests use the actual compact dyadic line. At 137, $-311$ is a local square and $(\eta\theta^j)^c=\eta^c\theta^{-j}$, including its values on both uniformizers. Conjugating the split torus in the integral by $w_{137}$ interchanges the characters and leaves the complete local normalized factors equal. The original signed newvector has its ramified $\eta$ component on the second diagonal (R108). In the first diagonal Kirillov coordinate the toric unit character is unramified; the newvector zeta integral equals its degree-one standard factor at the corresponding unramified parameter. It is nonzero for every $j$, since the unramified inducing parameter is unitary and the geometric ratio at the center has absolute value $137^{-1/2}$. The same calculation holds for its transported vector. The fixed 3-level is projected to its spherical line. At every other unramified spherical place the complete normalized local factor is one, except for the changed test at 311.

At 311 the original test is spherical with normalized factor one. Here $K_{311}$ is unramified quadratic, $\theta_{311}=1$, $\chi_{137}(311)=1$, and the $\Pi_j$ spherical trace is zero. The character $\beta_0$ on the projective residue torus is the nontrivial quadratic: on units it is the Legendre symbol of their norm, trivial on rational residue scalars. Of its $312$ neighbour translates the diagonal spherical coefficient is one and every off-diagonal coefficient is $-1/311$ by the degree-two tree recurrence. With torus mass one the raw signed integral is $1/311$. The unramified Ad and quadratic Euler factors, and the now ramified Rankin factor there, give the normalized factor $311/312^2$, by the same explicit tree and $L$-factor computation as R59 at its moving inert prime. In unaveraged sums the actual new 311 orbit has 312 members before any fixed stabilizer repetitions; its two orbit sums supply the square. On a finer common old cover write $a_+$, $a_-$ for the actual two fixed old raw trace/normalized-average ratios, including any fixed clearings. The ratio of the two complete orbit-square and local factors is then $C_0=(a_+/a_-)^2\,312^2/311$. Equivalently the new 311 contribution by itself is $1/311$ in the active/calibration ratio after counting its new full orbit. Every old constant in this description is nonzero, fixed, and a unit at all sufficiently large $p$.

Consequently there is a common positive scalar $T_j$, allowed to depend on $r,p,\ell,j$, such that the two separate unaveraged Gross–Zagier equalities are
$$
 \begin{split}
 \|\mathcal F_{2j}(P)\|^2
  &=T_j a_+^2\, L^{+\prime}_{2j}(1)L(E_1,1),\\
 |B_j|^2\widehat h(R)
  &=T_j a_-^2\,\frac{311}{312^2}\,L'(E_{311},1)L^-_{2j}(1).
 \end{split}                                                            \tag{3}
$$
Here the common product includes both full new orbit factors $p^2$, the adjoint denominator and all common local factors, including the generally $j$-dependent 137 one if retained. Positivity is for the conjugate test pair; the local nonvanishing and central hypotheses imply that $P\ne0$ and $B_j\ne0$ for every $j$.

## Comparison with the actual R59 quartic point

For $y$, R59 (4) with the same $\sigma$-Fourier orientation gives
$$
 \|\mathcal F_{2j}(y)\|^2
 = C_{137}\,\ell\, \mathcal A_E^{-1}
                 L^{+\prime}_{2j}(1)L^-_{-2j}(1).
$$
The negative factor has the *opposite* index here. In the embedding $\iota_{2j}$ selected by this Fourier sum, $\|\mathcal F_{2j}(P)\|^2/\|\mathcal F_{2j}(y)\|^2=|\iota_{2j}\kappa|^2$. Therefore
$$
 |\iota_{2j}\kappa|^2
 =\frac{C_0\,\mathcal A_E\,\widehat h(R)\,L(E_1,1)}
 {C_{137}\ell\,L'(E_{311},1)}
 \frac{|B_j|^2}{L^-_{2j}(1)L^-_{-2j}(1)}.                              \tag{4}
$$
Only after taking the product over $j=1,\ldots,e$ can one identify the two products of negative values, each $L(A^-,1)$ for the actual R59 twisted augmentation variety. The product of the left sides is $|N_{F/\mathbf Q}\kappa|$, and that of $|B_j|^2$ is $|N_{F/\mathbf Q} B_1|$. The fixed factor $\widehat h(R)L(E_1,1)/L'(E_{311},1)$ is a nonzero algebraic unit outside fixed primes: divide the rank-zero and the rank-one elliptic leading coefficients by their respective real periods and the latter also by the height of a rational generator. Rationality follows by modular symbols and Gross–Zagier for the rank-one curve (equivalently rank-zero and rank-one CM BSD up to a fixed algebraic factor). The real periods of the twists $E_1,E_{311}$ differ by a nonzero algebraic factor: they are periods of the same square lattice after algebraic differential scaling, with at most a power-of-two Betti index. A fixed finite index in $R$ affects only fixed factors.

For clarity the required *individual squared* moving real period has the normalization
$$
                  \Omega_{A^-}^2/\mathcal A_E^e
                     \quad\hbox{an algebraic $p$-unit}.              \tag{5}
$$
R59's primary-order supplement (6) proves this with $\Omega_A\Omega_{A^-}$ in the numerator. To pass to (5), over $K$ $[i]$ on the elliptic coordinate of $I\otimes E$ preserves the augmentation lattice and is independent of the chosen component. Complex conjugation sends it to $[-i]$, so it exchanges the two integral Betti eigenspaces isomorphically. It acts invertibly on the Néron differential lattice after base change to the splitting extension, unramified at $p$; its determinant is an algebraic unit. The fixed twist isomorphism $A^-\to A$ also preserves the local differential lattices up to units, and identifies the real Betti eigenspace with the negative one, up to the same 2-primary real-component convention as in R59. Thus $\Omega_{A^-}/\Omega_A$ is an algebraic $p$-unit. The R59 calculation of $\Sha(A^-)[p^\infty]=0$, its actual Tamagawa at $\ell$ of valuation one, and rank-zero CM BSD give $v_p(L(A^-,1)/\Omega_{A^-})=1$. Equations (4),(5) yield the integral comparison
$$
 \boxed{\displaystyle
 v_p\!\left(|N_{F/\mathbf Q}(P/y)|\right)
   =v_p\!\left(|N_{F/\mathbf Q} B_1|\right)-2
   = v_{\mathfrak P}(k_1)+v_{\mathfrak P^c}(k_1).}                     \tag{6}
$$
Indeed $N_{F/\mathbf Q}(1-\zeta_p)=p^2$; the two coefficient residue degrees at the split study prime are one. Equivalently the sum of the two local indices of $P$ in the genuine norm-zero lattice equals that for the original $y$ plus the sum of these two nonnegative indices of the prescribed calibration point. The latter belongs to a fixed rank-one elliptic group, although its Fourier coordinate uses the actual moving Hom. Analytic rank one gives nonzero $B_1$ and a fixed generator $R$. It does not calculate the two valuations of $k_1$. Equations (3)–(6) eliminate the period of the moving division-level parametrization from this index comparison. They do not determine the individual Galois-conjugate indices or assert that an original first digit is nonzero for infinitely many study primes.

Sources: R108 (signed 137 orientation), R126/R130 and its coefficient-trace and polarized Fourier supplements (true maps and integral points); R57's integer rank-one certificate, simultaneous packet and R59's actual quartic Gross–Zagier point, including its primary-order supplement (4)–(7). Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, ANT 8 (2014), §§2B and 3A–3D, in particular (2-4) and Proposition 3.12, https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf. The Tamagawa and Néron lattice conventions in the final computation are precisely those of the R59 primary-order supplement.


## Verification and source boundaries

The exact rank-one function used above is the existing [R57 negative311 certificate](R57-negative311-certificate.mjs), immutable blob db8822efbd60821ba1116e686e9f427d3eb1ee54. Root verified the source hash and independently ran its unchanged function at 311: B=9952, scaled lower sum 330913796/100000000, tail at most 622/4294967296. The original checks for 42607 retain R57's prior attribution. No new study prime follows from this fixed rank-one check.

Root and the dedicated reviewer read the complete proof, the actual R59 primary-order period statement (6), and the indicated published Gross–Zagier formulas. The new squared-period comparison uses the integral CM automorphism on the original augmentation lattice. The infinitude of the intersection in the opening hypotheses and the two valuations of the actual coefficient k are not proved here. Subsequent single-star or first-digit arguments must be stated separately.
