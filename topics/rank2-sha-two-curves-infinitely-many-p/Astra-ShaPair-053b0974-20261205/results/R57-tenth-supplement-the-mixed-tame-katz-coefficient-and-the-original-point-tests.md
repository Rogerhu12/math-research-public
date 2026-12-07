# The mixed tame Katz coefficient on the two original CM point lattices

Fix $K=\mathbf Q(i)$, $d=137$ or $219$, and set $A=311d,\ B_0=d,\ B_1=5A$. Write $\psi_C$ for the Gaussian Hecke character of $E_C:y^2=x^3-C^2x$, using the ideal convention $\psi_C((\alpha))=\alpha$ for $\alpha\equiv1$ modulo its conductor. Take $p$ sufficiently large, split in $K$, and fix one embedding at $p$. Fix an original two-prime packet $s,\ell$ for the point-lattice comparison of R57 and R64, of common depth $m=p^a\mid s+1,\ell+1$. Both primes are inert in $K$ and obey the original old-field and local gates. Write $G=\langle u\rangle\times\langle v\rangle=C_m^2$ for the two actual tame ring-class quotients at $s,\ell$, in that order, using the same Artin labeling for the two tests. Set $N_w=1+w+\cdots+w^{m-1}$ and $R_m=\mathcal O[G]/(N_u,N_v)$. We use the Gaussian coefficient completion for the elliptic points, then extend scalars to $\mathcal O=W(\overline{\mathbf F}_p)$ on the chosen split factor to use the integral Katz measure. Residue extension does not change the order or the ideal membership in the original coefficient ring. The map $R_m\to\mathcal O/m$ sending $u,v$ to 1 is denoted by $\epsilon_m$.

The point hypotheses at this packet are the actual two identities, over the full Gaussian coefficient ring,
$$
 \ker N_u\cap\ker N_v = R_m V_1,\qquad V_0=F_m V_1 .
 \tag{1}
$$
The first group is the saturated two-norm Mordell--Weil lattice of $E_A(H_sH_\ell)$, with its fixed old components, and is free of rank one on the indicated point. Here $V_0$ is the original negative $d$ test on the compact curve of discriminant $2\cdot311$, with its full old quartic packet. $V_1$ is the negative $5A$ test from the fixed modular map, on the **same** $E_A$, with its old quartic projection at 5. Use the actual complete cells and the transports of the point-lattice theorem. For $a=1$ its two-source construction proves (1) by taking $s$ in the specified set and then choosing $\ell$ by Chebotarev, with no short bound on $\ell$. At greater depth (1) and the primitive simultaneous lower-level trace are precisely the hypotheses needed from the higher-depth point-lattice theorem. Distinct orders of the two nontrivial local components of a character are allowed. Assumptions concerning both auxiliary primes being short belong to the separate short-packet result.

Let $F^\dagger$ apply Gaussian conjugation to the coefficients and invert $u,v$. This uses both Gaussian components before specializing at the chosen place. Let $J=(u-1)(v-1)$ and $\mathcal N=N_uN_v$. We will construct two elements $\Theta_C\in\mathcal O[G]$ for $C=B_0,B_1$. There are a fixed nonzero algebraic scalar $D_d$, independent of $p,s,\ell,m,\chi$ and a unit away from a fixed finite set, and explicit elements $\mathcal E_5\in\mathcal O[G]^\times,\ c\in\mathcal O$ such that
$$
 J H_0=\Theta_d,\qquad J H_1=\mathcal E_5\Theta_{5A}-c\mathcal N,\qquad
 D_d H_0=(F_m F_m^\dagger)H_1,\qquad H_1\in R_m^\times .
 \tag{2}
$$
Here multiplication by $J$ identifies $R_m$ with $J\mathcal O[G]$, so the first two equations specify $H_0,H_1$ uniquely. The center correction $c$ is a unit if $p^a\parallel s+1,\ell+1$. The unit conclusion for $H_1$ uses two separate Tamagawa factors and the actual order-$p$ new-point lattice, including when $m>p$.

## The characterwise comparison of the two fixed tests

For each $\chi$ nontrivial at both $s$ and $\ell$, the negative rank-one factor of both Gross--Zagier formulas is $L'(\psi_A\chi,1)$, with positive factors $L(\psi_d\chi^{-1},1)$ and $L(\psi_{5A}\chi^{-1},1)$. We use the Fourier labels of the negative point $V$, so the actual $\chi$-component of $V_1$ is nonzero by (1). Gross--Zagier on its fixed modular source gives nonzero negative derivative and positive $5A$ value. The two $\chi$-points belong to the same height line on $E_A$; the ratio of their Hermitian heights is exactly $(FF^\dagger)(\chi)$. Indeed the Hermitian conjugate of $F(\chi)$ is $\overline F(\chi^{-1})$ on a complex embedding. This use of complex embeddings is legitimate for the actual coefficient determined by (1): the rational $K[G]/(N_u,N_v)$-orbit of $V_1$ has full rational rank by faithful scalar extension, hence contains $V_0$; faithful extension and uniqueness in (1) recover its coefficient. The common $1/|G|$ from a chosen Fourier idempotent cancels, as does its square in the height. This applies also if the old point is zero on that line.

For clarity, the normalization in the quotient is the one of R59 primary (4) and the fixed-source comparison of R57. Write $c_j^{\rm old}$ for the fixed gross--zagier multiplier on source $j$, including its polarized map, old toric periods, area and archimedean factor, with the Euler factors displayed below kept out. Equivalently $c_j^{\rm old}$ is the coefficient in its height formula after removing the common two-neighbour factors and explicitly displayed split Euler polynomial. At each new prime $q=s,\ell$ both independent nontrivial characters have conductor exponent one, whatever their $p$-power orders. The full old-normalized projective neighbour has ratio $q/(q+1)^2$ with the two copies of $q+1$ restored by the complete toric sum, in both formulas. At the nonsplit fixed old places any unramified odd anticyclotomic character is trivial. At the common split old places the new Kirillov test on the ramified slot has valuation zero on the unit stratum. The only additional split conductor is 5 in the second map. Its shifted Kirillov integral is supported at units and its fixed primitive Gauss sum belongs to $c_1^{\rm old}$. Removing the split unramified negative Euler factors gives
$$
 E_5(A,\chi)=\prod_{\mathfrak q\mid5}
           (1-\psi_A(\mathfrak q)\chi(\mathfrak q)/5).
$$
The original unsimplified fixed height formulas therefore give
$$
 F_m F_m^\dagger(\chi)=D_d\,
 \frac{L(\psi_d\chi^{-1},1)}
      {E_5(A,\chi)\,L(\psi_{5A}\chi^{-1},1)},\qquad
 D_d=c_0^{\rm old}/c_1^{\rm old}.
 \tag{3}
$$
Both fixed multipliers are nonzero. This identity retains the polynomial at 5; replacing it by its augmentation would change the mixed characters. The complex scalar is fixed by the two maps, with all other auxiliary factors identical. Algebraicity also follows from one nonzero actual old mixed component by (3) and algebraicity of both normalized central values with a common elliptic period. If every old mixed component at every packet vanishes, both $F_m$ and the old Katz elements below vanish identically and any fixed algebraic unit represents the same equality of ideals. In applications where the absolute fixed-source period formula is used, it directly specifies the same scalar as in (3). The group-ring lift $\mathcal E_5$ is obtained by replacing each $\chi(\mathfrak q)$ by the corresponding actual Frobenius class of $G$; evaluate Frobenius by the same arithmetic ideal convention in the character and in this lift.

## The full integral Katz measure

Fix a single good Néron differential on $E_1$, its positive real Gaussian period $\Omega$, and an ordinary formal-group isomorphism with $\widehat{\mathbf G}_m$ defining $\Omega_p\in\mathcal O^\times$. These data are held fixed for both twists. Choose a conjugation-stable integral modulus $\mathfrak c$ containing both fixed conductors and $s\ell$; its other prime divisors are fixed independently of the packet. Katz's theorem supplies an integral element $\mu_{\mathfrak c}\in\mathcal O[[\mathrm{Gal}(K(\mathfrak c p^\infty)/K)]]$. In the ideal convention the exact tame interpolation at $\nu$ of type $(1,0)$ is
$$
 \int\widehat\nu\,d\mu_{\mathfrak c}
 =\Omega_p(1-\nu(\mathfrak p)/p)
           (1-\nu^{-1}(\bar{\mathfrak p}))\,L_{\mathfrak c}(\nu^{-1},0)/\Omega.
 \tag{4}
$$
Here $L_{\mathfrak c}$ omits every Euler factor dividing $\mathfrak c$. Bertolini--Darmon--Prasanna, *p-adic L-functions and the coniveau filtration on Chow groups*, §3.1, Theorem 3.1.1, equation (3.1.1), gives this normalization: the discriminant power is zero and the factorial is $0!=1$. For integrality and this normalization in one statement see Castella, *Generalised Kato classes on CM elliptic curves of rank 2*, §2.1, Theorem 2.1.1, or Katz as formulated by de Shalit, II.4.14. In Castella's idelic and geometric-reciprocity convention the ideal values of his character are $\nu^{-1}$. Since its conductor divides $\mathfrak c$, it is unramified at $p$, and the additive character has conductor zero there. Its unramified epsilon factor is 1. In the Euler formula of that theorem the numerator $L(0,\chi_\mathfrak p)$ restores the omitted $\mathfrak p$-factor, the reciprocal denominator contributes $1-\nu(\mathfrak p)/p$, and the remaining omitted factor at $\bar{\mathfrak p}$ contributes $1-\nu^{-1}(\bar{\mathfrak p})$. The two formulations thus give (4) on the **full ray group**, without splitting its finite $p$-torsion. See also Agboola, *On certain special values of the Katz two-variable p-adic L-function*, §10.2, for the integral group-ring projection.

Let $\nu=\psi_C\chi^{-1}$. We obtain (4) simultaneously for all $\chi$ by weighting $\mu_{\mathfrak c}$ by the $p$-adic avatar of $\psi_C$ and pushing forward along the inverse of the actual ring-class quotient map to $G$. Each coefficient is an integral over the original fiber. This construction divides by no group order. Since $\psi_C\psi_C^c=\mathbf N$, $\chi^c=\chi^{-1}$, and $\mathfrak c$ is conjugation-stable, reindexing ideals in the convergent Dirichlet series and continuing gives
$$
 L_{\mathfrak c}(\nu^{-1},z)=L_{\mathfrak c}(\psi_C\chi^{-1},z+1).
$$
This identity has no functional-equation, conductor, or tame Gauss multiplier. Write $\alpha_C=\psi_C(\bar{\mathfrak p})$ for the ordinary unit root under the fixed embedding. The two Euler factors in (4) are the same, equal to $1-\alpha_C^{-1}\chi(\bar{\mathfrak p})$. Their group-ring lifts are units: every element of the $p$-group $G$ specializes to 1 in the residue field and $a_p(E_C)\equiv\alpha_C\bmod p$. For all sufficiently large $p$, the Hasse bound and the even trace, a consequence of full rational two-torsion, exclude $a_p(E_C)\equiv1\bmod p$.

Every extra fixed prime $\mathfrak r\mid\mathfrak c$ where $\psi_C$ is unramified contributes the lift of $1-\psi_C(\mathfrak r)\chi^{-1}(\mathfrak r)/N\mathfrak r$. It is a unit away from fixed exceptions since $\lvert\psi_C(\mathfrak r)\rvert=\sqrt{N\mathfrak r}>1$. The same argument gives $\mathcal E_5\in\mathcal O[G]^\times$. Divide the measure by the indicated units, restoring the extra fixed Euler factors. For $q=s,\ell$, the rational principal ideal $(q)$ has $\psi_C((q))=-q$ and norm $q^2$. If $\chi_q$ is trivial then its value at $(q)$ in the other ring-class group is 1. If $\chi_q\ne1$, the Euler factor is absent already in the primitive value. Consequently the resulting **integral** element has all the following evaluations, including at the trivial character:
$$
 \Theta_C(\chi)=\frac{\Omega_p}{\Omega}L(\psi_C\chi^{-1},1)
     \prod_{\substack{q=s,\ell\\\chi_q=1}}(1+q^{-1}).
 \tag{5}
$$
Here and below $\Omega_p L/\Omega$ means multiplication of $\Omega_p$ by the chosen $p$-adic embedding of the algebraic number $L/\Omega$.

## The two axes and the central correction

A nontrivial local ring-class character of odd $p$-power order at one of the two inert primes has tame conductor exponent one and reverses the sign of the original positive factor. To check the sign directly, take the additive character of the unramified quadratic local field with conductor zero. For a nontrivial character of $\mathbf F_{q^2}^\times/\mathbf F_q^\times$, the normalized Gauss sum is its value or inverse at a nonzero trace-zero element, with the sign convention of the additive character. Indeed the zero-trace line contributes $(q-1)\chi(b)$, and each nonzero-trace line has character sum $-\chi(b)$; their additive characters sum to $-1$. Since $b^2\in\mathbf F_q^\times$ and $\chi$ has odd order, its value is 1. The unramified unitary factor $\psi_C((q))/q=-1$ at conductor exponent one reverses the unramified sign. At a fixed old conductor the change from an unramified $\chi$ contributes its value at the conductor and different (or its inverse). The conductor and different are conjugation-stable; conjugate split factors cancel and nonsplit factors have trivial odd anticyclotomic unramified value. At every other unramified prime the local signs stay the same. Thus, with exactly one new conductor prime the self-dual central value is zero for both positive sources. With two primes the signs return to positive. At the trivial character the original value of $E_d$ is zero, while $L(E_{5A},1)\ne0$ by the fixed $5A$ calibration. Formula (5) now gives
$$
 c=\mathcal E_5(1)\frac{\Omega_p}{\Omega}L(E_{5A},1)
                   \frac{(s+1)(\ell+1)}{m^2s\ell}.
 \tag{6}
$$
This is integral away from fixed primes and is a unit at exact common depth. Its two factors divided by $m$ are ordinary rational integers. Both $\Theta_d$ and $\mathcal E_5\Theta_{5A}-c\mathcal N$ restrict to zero on each full axis, including the center: calculate at all characters and use injectivity for the torsion-free group algebra in characteristic zero. In $S=\mathcal O[C_m]\otimes\mathcal O[C_m]$ the corresponding kernels intersect in the tensor of the two augmentation ideals (split off the coefficient module $\mathcal O$ via the identity section in each factor). Multiplication by $w-1$ identifies $\mathcal O[C_m]/(N_w)$ with the augmentation ideal. This gives the unique $H_0,H_1$ of (2). Evaluating at every pair of nontrivial $m$-th roots, $J$ is nonzero and (3), (5) give $D_d H_0=F_mF_m^\dagger H_1$. Evaluation at the mixed characters is injective on $R_m$ after inverting $p$, and $R_m$ is $\mathcal O$-free. Thus the equality is integral.

## The new quotient is a unit in the whole order

Take any first-layer mixed slope with character $\xi$ of exact order $p$, nontrivial on both coordinates. For $m>p$, trace the same true complete cells in each coordinate to the order-$p$ quotients, using the lower-depth primitivity in (1). The lower-level identity says that the new projected point $P_{1,r}$ is $(\zeta_p-1)$ times a primitive point in the rank-one rational augmentation lattice of $E_A$, at both Gaussian places. The auxiliary primes can have $v_p(q+1)>1$; the two inertia groups at this layer have order $p$. We detail the length input since the Bloch--Kato or BSD theorem for a rational conjugacy orbit is not an assertion about one interpolated value at one place.

Use the actual degree-$p$ reflection field and the two rational augmentation varieties $C_r^-$ for $E_A$ and $C_r^+$ for $E_{5A}$. The two-place computation is (4)--(5) of the point-lattice result, with the fixed modular test substituted on both sides, as in R62 (3) and R59 primary (4)--(7). The product of the old GZ factors at 5 is a $p$-unit. In particular the valuation of the product of the two analytic factors, divided by the negative regulator and both Néron volumes, is $2+v_p N_{K(\zeta_p)/\mathbf Q}(\beta)$ for $P_{1,r}=\beta w$ relative to a primitive generator at both Gaussian places. Here $v_p N(\beta)=2$. Both $C_r^-$ and $C_r^+$ have Tamagawa valuation one at each of $s,\ell$, so the total Tamagawa valuation is four. This uses the diagonal $E[p]$ in the ramified-order-$p$ component group, with rational Frobenius eigenvalues $+1,-1$. Torsion, all other component groups, the fixed modular map and the fixed inter-twist period factors are units. The rank-one CM $p$-part BSD theorem on $C_r^-$ and the rank-zero CM $p$-part BSD theorem on $C_r^+$ give a sum of nonnegative primary lengths $2+2-4=0$. In particular the rank-zero variety $C_r^+$ has trivial $p$-primary group. The rank-zero theorem alone now gives its full orbit valuation
$$
 v_p\!\left(\frac{\prod_{j=1}^{p-1} L(\psi_{5A}\xi^{-j},1)}
                       {\Omega(C_r^+)}\right)=2 .
 \tag{7}
$$
Only the two positive Tamagawa factors remain in (7). The rational identity of $L$-functions follows by induction from the augmentation representation of the dihedral reflection field; it includes each $j$ once.

We spell out the single period factor needed here. Write $F$ for the degree-$p$ reflection field, with one real embedding and $(p-1)/2$ pairs of complex embeddings. On $\mathrm{Res}_{F/\mathbf Q}E_{5A}$ the differential determinant of an integral basis at $p$ differs from the product differential by a $p$-unit, since $p$ is unramified in $F$. The real measure is consequently the measure of one copy of $E_{5A}(\mathbf R)$ times $(p-1)/2$ complex areas, up to algebraic $p$-units (including the discriminant and powers of 2). On integral tangent lattices the trace to $E_{5A}$ is onto: the finite étale trace modulo $p$ is a sum of surjective finite-field traces. Thus the determinant of its kernel is the quotient determinant up to a $p$-unit. At infinity the real sheet maps by identity under the trace; it gives a continuous group section, including on connected components. Hence the real Néron period of the connected augmentation kernel is $\mathcal A_{E_{5A}}^{(p-1)/2}$ up to an algebraic $p$-unit. This argument does not use the isogeny splitting by the diagonal projection $p^{-1}N$. The area $\mathcal A_{E_{5A}}$ divided by $\Omega^2$ is a fixed algebraic number, a unit outside the fixed twist/differential primes, by the Gaussian lattice and the fixed quadratic change of differential. In particular (7) also holds with $\Omega^{p-1}$ in its denominator at the chosen $p$-adic embedding.

For every $j=1,\ldots,p-1$, (2) before its unit assertion and the integral construction above give
$$
 v_p\!\left(L(\psi_{5A}\xi^{-j},1)/\Omega\right)
 =v_p\!\left((\mathcal E_5\Theta_{5A})(\xi^j)\right)
 \ \ge\ v_p(J(\xi^j))=2/(p-1).
$$
The factor $\mathcal N$ vanishes at this mixed character. The period $\Omega_p$ and the particular two split Euler terms at 5 are units. These $p-1$ inequalities are all taken in **one** embedding into $\mathbf C_p$. By (7) they sum to equality. Each is therefore an equality, without any assumption that period-normalized individual embeddings are Galois conjugates. Thus $H_1(\xi^j)$ is a unit. In the integral order $R_m$ every $m$-th root reduces to 1; the ring is finite and local, with unique maximal ideal $(p,u-1,v-1)$. This proves that $H_1$ is a unit in the whole order, even when only the order-$p$ slope has been used. The same proof works after interchanging the chosen split primes and choosing the corresponding ordinary CM embedding.

Finally write $\Theta_d=\sum_{0\le i,j<m}b_{ij}u^i v^j$. In $\mathcal O/m$,
$$
 \sum_{i,j}ij\,b_{ij}=\epsilon_m(H_0)
 =D_d^{-1}\epsilon_m(H_1)\,
       \epsilon_m(F_m)\epsilon_m(F_m^\dagger).
 \tag{8}
$$
Indeed the two formal first partial derivatives at $(1,1)$ are invariant modulo $m$ under replacing $u^m,v^m$ by 1, and the mixed derivative of $JH_0$ is the augmentation of $H_0$. The mixed derivative of $c\mathcal N$ is $c(m(m-1)/2)^2\equiv0\bmod m$. This proves equality of the two principal ideals in (8), including their truncated valuations, and equality $(H_0)=(F_mF_m^\dagger)$ in the entire order. At the two Gaussian completions the Hermitian augmentation combines one factor at each place. If $b,b'$ are the two augmentation valuations truncated at $a$, then the valuation on the left is $\min(a,b+b')$. If the real phase identifies both with $b$, its additive order is $p^{\max(0,a-2b)}$; the original single point augmentation has additive order $p^{a-b}$. A nonzero point at fixed depth can therefore have zero Hermitian reading at that same depth. Every successful nonzero original value of (8) supplies the original point read through (1) and R64. Equations (2), (7), and (8) leave open exhibiting such a value outside any prescribed finite set of study primes.

Primary sources for (4) and integrality are [Bertolini--Darmon--Prasanna, §3.1](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP5-hl.pdf#page=12), [Castella, §2.1](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf#page=7), and [Agboola, §10.2](https://web.math.ucsb.edu/~agboola/papers/bsd11.pdf#page=45). For the original primary-order clauses in (7) see [Burungale--Skinner--Wan, §2.3.2](https://doi.org/10.1007/s40316-026-00278-x) and [Burungale--Flach, Corollary 8](https://arxiv.org/abs/2206.09874). The two-prime calculation, period, and ramified augmentations in this session are R62 (blob 0683be6a96fb90148bb0c6d55600e8d2329b01f1) and R59 primary (blob 4c01192412f65159ad916e57be66d7c8777f32ea); (1) at order $p$ and the complete old marks are in the integral two-variable point-lattice manuscript (blob d0b6409df62dc6f131a9bdb550ef784d0c48b377).


## The augmentation at different admissible pairs

Write $m=p^a$ and multiply the local invariant of the Tate cup by $m$, as in R83 (1). Strengthen the choice of the two primes in the double-depth theorem by requiring that $G^-$ on $E_A$ have primitive local Kummer image at both, and that R63's two covectors $L_s,L_\ell$ form a basis of $(E_d(\mathbf Q)/m)^\vee$, for each of the two original $d$. These conditions are compatible with primitivity of the modular donor. At $s$ prescribe nonzero reductions for $G^-$ and at least one of $P_1,P_2$, by the independent residual CM types; at $\ell$ prescribe the nonzero reading on a nonzero mod-$p$ vector in the kernel of the first positive row, together with the negative generator and the existing donor tests. The fixed base rational point remains primitive over $H_{s,m}$: if its $p$-division lies there, absence of $E[p]$ there makes it invariant, hence rational over $K$; the same holds for a primitive rational class over $K$ by degree two. In the true point span on each curve the required readings each exclude a proper affine subspace; independence from every other vector on that curve is unnecessary. The double-depth proof's residual translation argument over the full $p^a$-division and $\mu_{p^{a+1}}$ fields allows these extra tests. Nonzero determinant modulo $p$ gives a basis over $\mathbf Z/m$. Squared-Frobenius, the marked finite--singular isomorphism and pairing with the primitive negative local point preserve that determinant up to units.

For every such pair,
$$
 \operatorname{ord}_{\rm add}\epsilon_m(F_m)
       =\operatorname{ord}_{\rm add}(\Gamma_p\bmod m).                 \tag{*}
$$
In fact R83 (1) gives
$L_\ell(b_{s,a})=\Gamma_p\big(L_s(P_1)L_\ell(P_2)-L_s(P_2)L_\ell(P_1)\big)$.
R63 (1)--(2) at the full precision of R64 identifies this value with the Tate pairing of the singular part of the *actual* $B_{\ell s,a}$ with $\delta_m G^-$ at $\ell$. The reversed local reading has the opposite sign. Each pairing is an isomorphism on the singular line, by the primitive negative localization. Thus the two singular values have the additive order on the right in (*). To see that this is the order of the class, multiply it by that order. The resulting multiple is usual everywhere. At $s$ it is also strict: over the totally ramified local cyclic extension its restriction comes from the Kummer class of the actual twice-derived point, whose reduction modulo $m$ is zero by $\sum_{j=0}^{m-1}j\equiv0\bmod m$ on the inertia translates. Other conductor fields are split at the Gaussian place, the formal group there is $m$-divisible, and the unramified line injects under totally ramified restriction; passage from the rational prime to the quadratic place costs only two. The negative curve has rank one, finite full Sha and no $p$-primary torsion or Sha for all sufficiently large $p$; its usual $m$-Selmer group is generated by $\delta_mG^-$, which has primitive localization at $s$. The multiple is therefore zero. The original negative class has precisely the order of its singular values. Equation (1) of the double-depth point-lattice theorem gives (*).

The single-support scalar here is R83's geometric Mordell--Weil bivector, with its $[i]$ rephasing and actual fixed $-311$ quartic test. The arithmetic part of (1), independent of the subsequent ordinary fixed-parent evaluation in R83, uses both study splitting types: the finite--singular map, strictness, real Kummer lines and exact-depth detecting primes are R64's. Equivalently, in the finite-primary branch of exponent $p^e$, use auxiliary tests of depth at least $a+e$: the upper class reduces to the lower $\delta_m$ class by the unaveraged norm identity, and on the Sha quotient the coefficient transition is multiplication by $p^e$, so these lower tests belong to the rational point lattice. Their normalized covectors span its dual. For an arbitrary lower test reciprocity against these deep rows identifies its rational bivector formula since those rows separate the whole finite Selmer group. To separate, detect the true order-$p$ socle of a nonzero Selmer class together with the negative generator, over the full division fields and fixed cyclotomy; a central CM scalar different from one on the residual factors gives injectivity there. At the checking prime the finite Frobenius plus line is a direct summand over $\mathbf Z/p^a$, so its residual socle survives. These are the cohomological arguments of R83; they do not require the formal ordinary character used in its last part. In the infinite-primary branch R64 gives zero. The normalized local pairings are compatible since the two Weil values under reduction satisfy $e_m([p]x,[p]y)=e_{pm}(x,y)^p$. This identifies the same scalar across pairs at different exact depths. No equality of the polynomials for different supporting primes is asserted.

In particular, at sufficiently large split $p$, R89 (1) turns (*) into
$$
 \min\{a,v_p(\epsilon_m(F_m))\}=
 \begin{cases}
 \min\{a,\tfrac12\operatorname{length}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]\},&
                 \Sha(E_d/\mathbf Q)[p^\infty]\text{ finite},\\
 a,&\Sha(E_d/\mathbf Q)[p^\infty]\text{ infinite}.
 \end{cases}
$$
The left side is the largest exponent at most $a$ of divisibility by $p$ in $\mathbf Z_p[i]/m$. The two sides of (*) are additive orders, so a nonzero reading has order strictly greater than one. At inert $p$, (*) alone makes no assertion that the finite length equals twice the valuation.

Sources: R63 (1)--(6), blob 490d1f634c40d464034d9ff0aac0b6245f748345; R64 (1), 186ddf3bbb2eab84d012016eb4903ff78adf4971; R83 (1), f3a49b62c033cfcd6e2a54251ec092ef1e187d31; R89 (1), 6e111313c9d0416de30239d29e80332f8b8ec219.


### The two Gaussian valuations in the strengthened package

The two Gaussian components of $\epsilon_m(F_m)$ have the same truncated valuation. Indeed the original class $B_{\ell s,a}$ is defined over $\mathbf Q$. Its restriction to the Galois dihedral field used for the two complete cells is invariant under complex conjugation, which exchanges the two Gaussian idempotents when $p$ splits. The restrictions of the two components therefore have equal additive order. Restriction and the Kummer map are injective at this precision by the torsion assertion in the double-depth theorem. That theorem's donor twice-derived point is primitive in each Gaussian component. The identity of derived points thus identifies each component's order with the order of the corresponding augmentation. Equation (*) then gives
$$
 v_p(\epsilon_m(F_m)_{\mathfrak p})
 =v_p(\epsilon_m(F_m)_{\bar{\mathfrak p}})
 =\min\{a,v_p(\Gamma_p)\},
$$
where the left valuations are truncated at $a$. This does not require the donor itself to be conjugation-fixed. At inert $p$ coefficient conjugation preserves the unique unramified valuation.

Consequently, for split $p$, the actual original mixed coefficient in (8), on these strengthened packages, has truncated valuation
$$
 \min\{a,2v_p(\Gamma_p)\}
 =
 \begin{cases}
 \min\{a,\operatorname{length}_{\mathbf Z_p}
             \Sha(E_d/\mathbf Q)[p^\infty]\},&\text{if the primary is finite},\\
 a,&\text{if it is infinite}.
 \end{cases}
$$
The arithmetic point comparison (*) is valid for both study-prime types. The Katz construction and the last use of R89 in this manuscript are for split $p$. If a finite primary is already known, its finite length permits choosing a larger depth and a new strengthened pair with nonzero mixed reading. This uses the previously established common $\Gamma_p$, not an unproved identification of coordinates belonging to different pairs. No primary finiteness hypothesis is discharged by this comparison.
