# The anticyclotomic plane, its primitive strict class and a torsion-length criterion for the original curves

Keep [R36](R36-the-three-variable-global-determinant-and-the-original-gaussian-normal.md), its two original Gaussian characters, $p$ inert in $K=\mathbf Q(i)$ with $\eta(p)=-1$, $M=\mathbf Q(\sqrt{30003})$, $F=KM$, and the selected primes $w,w'$. Write $\mathscr D$ for its determinant, $A=L[[Z]]$, $k=L((Z))$, and $s_d=2+\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$ for $d=a=137,b=219$. Take the sufficiently large study primes to which R20 and R23 apply.

**Theorem.** The entire two-dimensional anticyclotomic plane lies in the zero locus:
$$
                      \mathscr D(0,Z,H)=0.                              \tag{1}
$$
Over $k[[H]]$ the strict Selmer complex on that plane is a rank-one free module in each of degrees one and two, with zero differential. Its degree-one line lifts the primitive strict combination of the two original Gaussian cofactor sources. The first $H$-obstruction of that combination vanishes. With the $r,u_0$ of R36 one has the integral-axis identity
$$
               Q_p(Z)=-u_0(Z)r^{-1}
                        \partial_{\mathrm{ur},w}\mathscr D(0,Z,0).       \tag{2}
$$
Here the local restriction at $w$ of the global tangent on the right is nonzero and unramified.

Let $\mathscr S_0$ be the same strict complex on $C=H=0$ over $A$, and put
$$
        t_p=\operatorname{length}_A H^2(\mathscr S_0)_{\rm tors}.
$$
This is a finite **even** integer and
$$
     t_p\ge s_a+s_b-2,\qquad
     Q_p(Z)=u_1(Z)\,Z^{t_p}\,h_c(e,e),\qquad u_1\in A^\times,            \tag{3}
$$
where $e$ is a primitive generator of $H^1(\mathscr S_0)$ and $h_c$ is the cyclotomic Bockstein paired with $e$ using the self-duality described below. In particular, $t_p=2$ implies that both original usual primary groups are finite, and $t_p\le4$ implies that at least one is finite, without any nonvanishing hypothesis on $h_c(e,e)$. These implications use the even $s_d$ of R20, equivalently the known $p$-parity theorem for these root-number $+1$ curves. No bound $t_p\le4$ for infinitely many $p$ is established here.

There is a formula for $t_p$ involving only the two individual original sources and their genuine global complexes. Define
$$
 h_d=\operatorname{length}_A H^2(G_{K,S},\bar\psi_d\rho_Z),\qquad
 b_d=\operatorname{ord}_Z A_d(Z)-h_d ,
$$
where $\rho_Z$ is the actual anticyclotomic deformation over $A$, and $A_d$ is the coefficient of R23's original local Rubin class in a primitive basis of the common signed line (equivalently use the minimum order of its two local coordinates). Then $h_d,b_d$ are finite nonnegative integers and
$$
                     t_p=h_a+h_b-|b_a-b_b|.                            \tag{4}
$$
The minimum-order convention makes (4) independent of the trivializations and of smoothing by units.

## 1. The alternating polarization over the real quadratic field

Over $A_2=L[[Z,H]]$ take $\theta=\vartheta\rho_Z\rho^J_H$ and $V=\operatorname{Ind}_{F}^{M}\theta$. For genuine complex conjugation $c$ above a real place of $M$, one has $\theta\theta^c=\chi_{\rm cyc}|_{G_F}$: the two principal anticyclotomic characters are both inverted by $c$, and the two original elliptic characters multiply to the cyclotomic character. At $c$, which can be chosen of order two, the determinant of induction is $-1=\chi_{\rm cyc}(c)$. It follows that $\det V=A_2(1)$ on all of $G_M$. The exterior product supplies a perfect **alternating, bilinear** polarization over $A_2$ with the identity coefficient involution. At $Z=H=0$, Mackey identifies $V$ with $V_p(E_a)|_{G_M}\otimes L$. The Mordell–Weil rank over $M$ is four by quadratic descent and the two original ranks. The local condition below makes a different Selmer complex.

There is a single prime $v_M$ of $M$ over $p$, and it splits as $ww'$ in $F$. Locally $V=V_w\oplus V_{w'}$. At $v_M$ use $V^+=V_{w'}\subset V$ as the local Greenberg submodule, meaning that the map to $R\Gamma(M_{v_M},V_w)$ is required to vanish. The line $V^+$ equals its own annihilator under the alternating polarization, and identifies with $(V/V^+)^*(1)$. Shapiro gives exactly the R36 strict-at-$w$, relaxed-at-$w'$ cone. At each finite place of the fixed $S$ away from $p$, the central coefficient and its Tate dual have zero invariants: after a finite extension giving good reduction, Frobenius eigenvalues have complex absolute value the square root of the residue cardinality. Nontrivial finite inertia causes no exception. Local Tate duality and the local Euler characteristic at residue characteristic different from $p$ give acyclicity of the full local complex at the center; derived Nakayama gives acyclicity after completion in $Z,H$. Thus full and zero local complexes there agree in the derived category, with zero duality error term. At the real places the modified Tate complexes are acyclic since $2$ is invertible. The local data meet self-dual Poitou–Tate duality. In particular, the original usual $H_f^1$ at $p$ is not being substituted for $V^+$.

For clarity about the sign, the cup products, their transpositions and perfect duality with these Greenberg submodules are those of Nekovář, *Selmer complexes*, §§6.3, 6.5, 6.7 and 7.8.3–7.8.4. The local orthogonal line is exact, and the above acyclicity removes the other finite error terms. Apply the lattice statement and then base change to the characteristic-zero formal rings of R36. The resulting derived pairing of the Selmer complex $\mathscr S$ with itself into $A_2[-3]$ equals its *negative* graded transpose in the derived category, by the alternating coefficient pairing. This is the bilinear form of the duality; treating anticyclotomic inversion as an additional involution after inducing to $M$ would change the assertion. As a check on conventions, for inputs of degrees one and two the Koszul transpose has sign $(-1)^{1\cdot2}=+1$, and for degree-one $x,y$ the chain condition is $B(dx,y)=B(x,dy)$. Thus $B(x,dy)$ is alternating in $x,y$. The primary reference is [Nekovář, Astérisque 310 (2006)](https://www.numdam.org/item/AST_2006__310__R1_0/).

## 2. The generic-axis kernel and its genuine lift

Over $A$ let $D_d:A^{n_d+1}\to A^{n_d}$ be the two R20 global matrices restricted to the Gaussian anticyclotomic axis, and $J_d$ their localizations. Their full cofactors $c_d$ can be normalized by units to be the original Robert columns. Each $J_dc_d$ is nonzero over $k$ by the signed Rubin interpolation in R23, so each $D_d$ has full row rank over $k$, and $h_d<\infty$. By Smith form $c_d=Z^{h_d}k_d$, up to a unit, for a primitive generator $k_d$ of $\ker D_d$. Fix a primitive vector $v$ spanning the saturation of the common signed line in the free $A$-local module of rank two. Write $J_dk_d=\ell_d v$, so $\operatorname{ord}\ell_d=b_d$. Let $g$ generate $(\ell_a,\ell_b)$. With the Shapiro sum normalization of R36 the primitive right kernel on this axis is generated by
$$
                    e=(\ell_b/g)k_a-(\ell_a/g)k_b.                     \tag{5}
$$
Both individual global $H^2$ vanish after passage to $k$, and their two local images span precisely one line. Hence on the $k$-axis the actual strict cone has cohomology of dimension one in each of degrees one and two.

Set $B=k[[H]]$, a flat base change from $A_2$ by localizing at $(H)$ and completing. The perfect cone over $B$ has a minimal model $B\xrightarrow{d}B$ in those degrees. Represent the derived perfect pairing by a chain pairing on this free complex and average it with its negative graded transpose. They are homotopic by §1, so the resulting strictly graded-skew chain pairing is still perfect. Its degree-$(1,2)$ entry is a unit, since it induces an isomorphism on the residue-field minimal complex. For a degree-one basis vector $x$, $B(x,dx)$ is both its own negative and the product of this unit with the scalar $d$. Thus $d=0$. This proves (1), since $A_2$ embeds in $k[[H]]$, and proves the rank assertion. In particular (5) lifts to the strict complex to all $H$-orders over $k[[H]]$. This does not assert a primitive lift over $L[[Z,H]]$ without inverting $Z$.

Concretely, in the first-order induced Galois action over $K$ the two cofactor rows exchange via $\ell_J$ by R36 (3). Choose cochains $e_a,e_b$ for the two components of (5). On restriction to $G_F$, in the Gaussian idempotent basis, the first-order global equations for a lift have the form
$$
                d\dot e_a=-\ell_J\cup e_b,\qquad
                d\dot e_b=-\ell_J\cup e_a .
$$
These formulas use the positive coefficient convention. The first-order local trivialization at the selected strict place is part of the lift in the cone. A lift, including that trivialization, exists by the preceding argument; two such lifts differ in first order by a class in the one-dimensional strict kernel over $k$. This asserts a lift of the genuine combination (5), not separate strict lifts of the Robert columns.

## 3. The integral torsion length and the two derivatives

On $A$ choose a square presentation $N$ of $\mathscr S_0$ as in R36. Write $n$ for its size and $f$ for a primitive left null row. Its right null column $e$ is primitive. The ideal of its $(n-1)$-minors equals $(Z^{t_p})$, by Smith form and its generic corank one. The adjugate satisfies
$$
                    \operatorname{adj}N=uZ^{t_p} ef,\qquad u\in A^\times. \tag{6}
$$
Indeed the primitive right and left kernels each split over the DVR, and the minimum valuation of the entries on the left is $t_p$. The PT pairing on cohomology identifies $A e=H^1(\mathscr S_0)$ with $\operatorname{Hom}_A(H^2(\mathscr S_0),A)=Af$. This follows directly by dualizing the two-term free complex, including its torsion. Write the scalar operation on $H^1$ given by evaluation against this dual row after the connecting homomorphism for $C^2=0$ as $h_c(e,e)=\langle e,\beta_c e\rangle$. For any matrix lift $N(C)$ in R36, $\beta_c e$ is the cokernel class of $N'_C e$. Changes of lifts add an element of the image. Thus $fN'_C e$ is $h_c(e,e)$ up to an $A$-unit. Jacobi's polynomial identity $\partial_C\det N=\operatorname{tr}(\operatorname{adj}N\cdot N'_C)$ and R36 (2) prove (3), with the stated unit even at $Z=0$. The same identity and (1) give $h_H(e,e)=0$ and $h_{\rm ur}(e,e)=-r h_c(e,e)$ with common PT convention. Equation (2) follows directly from $\partial_{\rm ur}=\partial_H-r\partial_C$. In conjunction with R33 (1) and its finite local formula (6), the corrected vertical $J$-valuation measures this unramified-at-$w$ derivative, including the factor $Z^{t_p}$ and the R33 Gross logarithm.

The skew chain pairing also proves that $t_p$ is even. On the minimal free model over $A$, the degree-$(1,2)$ pairing is invertible by reduction at $Z=0$. Using it to identify the target with the dual of the source, the differential is an alternating matrix by §1. Over a DVR with $2$ invertible, congruence reduces such a matrix to rank-two alternating blocks with a single common elementary divisor per block and a zero part. One can eliminate a nonzero entry of minimum valuation in its row and column pair, then continue on the orthogonal complement. All finite elementary divisors therefore occur in pairs.

At $Z=0$, each original relaxed global $H^1$ has dimension $s_d$, equals its usual subspace, and maps onto the common one-dimensional local Kummer space by R20 and [#17 R13 §1](../../Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md). Surjectivity uses a nontorsion rational point and its CM multiples. Shapiro sums the two images at $w$. Its strict kernel has dimension $s_a+s_b-1$. In Smith form over $A$, with one generic null direction, the number of positive elementary-divisor exponents is thus $s_a+s_b-2$. Their sum gives the inequality in (3). The usual groups enter here through the actual rank and Kummer-line computation for the original curves.

## 4. Computing the length without a mixed height

We give two consistent valuations of the two columns of (6) indexed by the local target. The strict presentation on the Gaussian axis has top rows $\operatorname{diag}(D_a,D_b)$ and bottom rows $(J_a\,\,J_b)$. To make a submaximal minor contributing to one of these columns of the adjugate, delete one of the two local rows and one global input column. If that input belongs to the $a$ block, the minor is, up to sign, the corresponding entry of $c_a$ times the surviving local coordinate of $J_bc_b$. This follows by expanding first along the $a$ block, where exactly $n_a$ input columns remain. Deletion in the $b$ block gives the interchanged formula. The minimum valuation of all these entries is consequently
$$
               \min(h_a+h_b+b_b,h_a+h_b+b_a)
                   =h_a+h_b+\min(b_a,b_b).                             \tag{7}
$$

On the other hand, the local-target part of the primitive functional $f$ evaluates a vector of $H^1(F_w,\theta)$ by pairing it with $\operatorname{loc}_{w'}e$ via the perfect local duality of the two summands over $M_{v_M}$. Indeed the boundary $H^1(F_w,\theta)\to H^2(\mathscr S_0)$ in the strict localization triangle is adjoint, up to the common local Tate sign, to restriction of the orthogonal Selmer complex to the complementary local line. This is the naturality of the dual localization triangles in PT (Nekovář §§6.3, 6.7, 7.8.4); in the local split model it pairs the quotient $V_w$ directly with $V_{w'}$. The center local $H^0,H^2$ vanish for each summand, so the resulting local pairing is perfect on the two free $A$-modules in degree one. Because PT takes the primitive $e$ to the primitive $f$ up to a unit, the minimum order of those two entries of $f$ is exactly the divisibility of $\operatorname{loc}_{w'}e$.

At $H=0$, the element interchanging $w,w'$ over $K$ preserves the Gaussian parameters. Evaluation at the two cosets of $F/K$ gives the sum at $w$ and the difference at $w'$ of the *same* two original localizations, after their common identification. Formula (5) consequently gives $\operatorname{loc}_{w'}e=(2\ell_a\ell_b/g)v'$ up to a unit, where $v'$ is primitive. Its order is $\max(b_a,b_b)$. By (6) the minimum in (7) also equals $t_p+\max(b_a,b_b)$. This proves (4).

Formula (4) uses the actual anti-axis fine global torsion lengths and the local divisibilities of the individual primitive sources. It does not treat the group-ring cofactor divided by $Z^{h_d}$ as an integral class before restriction to the one-variable DVR. Establishing $h_a+h_b-|b_a-b_b|\le4$ for infinitely many $p$ would suffice for the original goal. None of the arithmetic or duality arguments above provides that horizontal bound.
