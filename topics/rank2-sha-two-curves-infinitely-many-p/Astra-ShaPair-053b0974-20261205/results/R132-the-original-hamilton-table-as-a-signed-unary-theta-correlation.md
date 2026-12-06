# R132 — The original one-value Hamilton table as the signed correlation of two unary theta sections

Use the original $E_1$, $P=P_{137}$ and $U(0)=1$ of R42–R43. Their common doubled lattice is $2\Omega\mathbf Z[i]$. At each sufficiently large $Q=\pi\bar\pi\equiv1\bmod8$ use the R85–R87 ordinary Igusa frame on the $\pi$ side and the two opposite generators $S_P,S_U$ of R87 (8) at depth one, with respective degrees $4\cdot137,4$. In the split translation eigenspace $X$ at $\bar\pi$ write $i_Q$ for the image of $i$, and set $\delta=11-4i$ and $r_0=i_Q$. At $137$ use $i\mapsto37$ on the first diagonal. Put
$$
 e=(Q/137),\qquad s_Q=\frac{a_Q(\Pi)}{\bar\pi+e\pi}\in\{1,-1\}.
$$
Here $\Pi=\operatorname{AI}_K^\mathbf Q(\rho\eta^c)$, with the outgoing *function* eigenvalues of the certified R108 table. The ratio is a sign since the two Gaussian roots are multiplied by two quadratic signs with product $e$. Its denominator is nonzero. The target is the literal $H_Q$ of R108, with its primitive Gaussian normalization. For $a\bmod Q$ abbreviate
$$
 p_a=P_{\rm ar}^{\rm op}(aS_P),\qquad u_a=U_{\rm ar}^{\rm op}(aS_U).
$$
Both are true values in the rigidified torsion frame, including $p_0=0$, $u_0=1$.

There is a fixed $A\in\mathbf Q(i)^\times$, independent of $Q$, with
$$
 H_Q(x)=\frac{2}{A e s_Q\bar\pi}
       \sum_{a\in\mathbf F_Q^\times}p_a\,u_{r_0 a/(\delta_X x)}
 \quad (x\in\mathbf F_Q^\times/\mu_4).                                     \tag{1}
$$
The quantities on the right are invariant under each fourth root of unity on the argument of each unary. The formula uses the opposite side and a shared original frame. Changing the coherent choice of the two numerators in R87 (8) together merely reindexes the sum. The fixed normalization $A$ can also be defined by the finite Hecke-space comparison below; it occurs *before* taking any toric absolute square.

For a group logarithm $j:\mathbf F_Q^\times/\mu_4\longrightarrow\mathbf Z/m$, $m$ prime to the fixed exceptional denominators and to $Q$, it follows, in the reduction of the integral division field, that
$$
 \sum_x j(x)H_Q(x)
   =\frac{\bar\pi-1}{2A e s_Q\bar\pi}
              \sum_{a\in\mathbf F_Q^\times}j(a)\,p_a.                        \tag{2}
$$
In particular the prefactor is a unit at any sufficiently large study prime dividing $m$ for which $p\nmid N_{K/\mathbf Q}(\pi-1)$. The denominator $Q$ presents no problem when $m\mid(Q-1)/4$. These formulas do not establish infinite nonvanishing of either side of (2).

## The unmarked degree-one row, with its central ball retained

The reference here is the fixed degree-one section $U(z)=\sigma(z+T)e^{-\zeta(T)z}/\sigma(T)$ of R42. R108's reference resolvent is the other function $y/x$; its weight-two interpolation will not be used. The fixed $P$ is the signed unary square factor in R43 (1), with $P^{(4)}(0)=32640$. The fixed ordinary forms give bounded Amice measures $\mu_U,\mu_P$ by the same R43 sigma construction. The genuine reference annular identity is
$$
 \mu_U|_{Q\mathbf Z_Q}=\bar\pi^{-1}[\pi/\bar\pi]_*\mu_U .
$$
In fact R45's first identity (5) for $\mu_U\boxtimes\mu_U$, restricted to $\mathbf Z_Q^\times\times Q\mathbf Z_Q$, retains only the signed horizontal letter $\operatorname{diag}(\bar\pi,\pi)$, of sign $+1$. After removing the common nonzero factor $[\bar\pi]_*\mu_U^\times$ this gives the displayed identity. This factor's fourth moment is a unit since $U^{(4)}(0)=2$ and the contribution of the nonunit ball has valuation at least four. Thus the $Q^j$ central ball has mass $\bar\pi^{-j}$, and $\mu_U^\times$ has mass $1-\bar\pi^{-1}$. The signed $P$ row has zero mass on both the central balls and the first unit annulus by R45.

For $D=4$, repeat the R87 single-section Weyl proof. All Fourier-grid, isometry and finite-characteristic arguments there apply unchanged; the foregoing exact annular identity has sign $+1$. Uniform rigidification off the divisor follows from the same four Gaussian multiplication ratios; at the origin the original value is $1$. Equivalently evaluate the uniform common scalar in R87 (5) at the zero label. Its two sides are $\bar\pi^j\mu_U(Q^j\mathbf Z_Q)=1$ and $c_{U,Q,j}U(0)$, forcing $c_{U,Q,j}=1$. In particular
$$
 \bar\pi^j\mu_U(a+Q^j\mathbf Z_Q)=U_{\rm ar}^{\rm op}(aS_{U,j}).
$$
The construction of $S_{U,j}$ is R87 (8) at $D=4$, so on the doubled geometric lattice the ratio of its numerator to that for $P$ is precisely $137$. For $P$ keep the genuine $c_{P,Q,j}$, with $c_{P,Q,j+1}=e c_{P,Q,j}$. At depth one this gives $\sum_{a\ne0}p_a=0$, $\sum_{a\ne0}u_a=\bar\pi-1$.

## The exact crossed lattice and its compact Hamilton type

Use $C_0=1$ in the algebraic identities of R99, independently of its optional integral clearing, and set $m_{F,a,j}=\mu_F(a+Q^j\mathbf Z_Q)$. Write
$$
 W_j(c)=\bar\pi^j\sum_{a\bmod Q^j}m_{P,a,j}m_{U,ca,j}.
$$
The original product has $W_0=0$. Subtracting the multiples of $Q$ using the two annular identities gives the actual unit-cell measure; pushing the clopen cells forward gives R99 (9),
$$
 \sum_{c'\equiv c\bmod Q^j}W_{j+1}(c')=(\bar\pi+e\pi)W_j(c)-e W_{j-1}(c)
 \quad(j\ge1).
$$
The sum of $W_1$ on the unit classes is zero because the $P$ unit mass vanishes.

R99 (3)–(4) and the signed lattice calculation of R100 apply to the tensor $P(2\Omega z_1)U(2\Omega z_2)$ with $D=\operatorname{diag}(4\cdot137,4)$. They use only the two positive degrees divisible by four, the genuine unary normalizations just verified, and integral unimodular changes at the good places. In geometric translation coordinates the new lattice on the $X$ side is
$$
 \mathbf Z_Q^2+Q^{-j}\mathbf Z_Q(1,137 c).
$$
The normalized chirp is exactly the indicator of this lattice multiplied by $Q^{-j/2}$: the dual modulations and translations specify its support and constancy, and at zero only the zero displacement contributes. The opposite-direction Weyl sign is one by the same doubled-lattice parity calculation. The normalized theta sum is therefore the function $f(g)=\Theta(\omega(g)\phi)$ of R100 evaluated at this lattice, times $c_{P,Q,j}Q^{j/2}/\bar\pi^j$. Its archimedean compact special-unitary group fixes the Gaussian. For one fixed $J$ divisible by $4$ and by four times the exponent of the unit groups of a sufficiently deep fixed old modulus, the rational rotation $(\bar\pi/\pi)^{j/2}$ for $J\mid j$ is a square, is identity at the old level, and contributes its actual archimedean scalar. This cancels $Q^{j/2}/\bar\pi^j$ exactly, by R100's rational binary Weil calculation. Its split unit determinant correction fixes the lattice. Thus at these levels $W_j(c)=c_{P,Q,j} f(d_{j,c})$, $d_{j,c}$ the determinant-one representative of the lattice rescaled by the indicated square.

In geometric coordinates the Hermitian form is proportional to $\operatorname{diag}(137,1)$. The $K$-linear map $\operatorname{diag}(\bar\delta,1)$ is an isometry to the standard Hamilton Hermitian plane. At $Q$ it changes the slope of the expanded lattice to $r=\delta_X c$ since $137/\bar\delta_X=\delta_X$. At $137$, the geometric $X$-coordinate in R43 (3) has unary factor supported at valuation $-1$, with character $\operatorname{Leg}(137t)$ on that annulus. The change by $\bar\delta$ is a unit at $i=37$ and preserves the line. The other coordinate has factor $1_{\mathbf Z_{137}}$. Thus determinant-one upper Iwahori matrices act by $\operatorname{Leg}(d)$, with $d$ the lower-right entry: under inverse substitution the denominator-$137$ first variable is multiplied on its numerator by $d$, and the second coordinate stays integral. If the rational-frequency coordinate $137t$ is used, the first annulus is the unit annulus and the corresponding standard-to-frequency scaling is $\delta$; these are the same local isometry. At every other odd prime the old finite vector is spherical.

At $2$ both actual unary finite vectors are $1_{\mathbf Z_2}$ by R67 §1 and R42 §1. The local isometry just used preserves the standard two-coordinate vacuum line: choose $\sqrt{137}\equiv1\bmod4$ in $\mathbf Z_2^\times$, then $\bar\delta/\sqrt{137}\equiv-1\bmod4$ is a norm-one rotation preserving the unshifted unary lattice line by the elementary unipotent/Fourier computation of R67; the integral square-root squeeze changes neither lattice nor characteristic. For the standard Hamilton norm-one group the precise old eigenvalue on the subgroup of elements with real coordinate $1\bmod4$ and even remaining coordinates is $(-1)^{(z+w)/2}$, where $z,w$ are the $j,ij$ coordinates (R42 §1, verified there on topological generators). Gaussian fourth roots of unity fix the standard norm-one vacuum exactly, by rational invariance on the standard all-unmarked tensor, evaluated at zero, and the odd spherical and real compact Gaussian factors.

Let $K_2^0=\mathbf Z_2[i]^\times(1+4\mathcal H_2)$ with $\mathcal H$ the Hurwitz order. For $g\in K_2^0\cap B^1$ write $g=tu$ with $t$ a Gaussian unit and $u\in1+4\mathcal H_2$. By a Gaussian fourth root make the real coefficient of $t$ odd and the imaginary coefficient even. The two $j,ij$ coefficients of $u$ are congruent modulo four and even (including half-integral Hurwitz coordinates). The corresponding coefficients of $g$ are still congruent and even, its $i$ coefficient is even, and its real coefficient is odd. Adjust the sign to make the latter $1\bmod4$. The displayed R42 character is $+1$. This proves invariance on the entire intersection; factoring its elements as a product of two separate norm-one elements is unnecessary.

Let $K^0$ be the product of $K_2^0$, $K_0(137)$ and the other spherical compacts; let $\xi(k)=\operatorname{Leg}(d_{137}(k))$. Extend $f$ to $F$ on the finite ideles of $B^\times$ by
$$
 F(b h k)=\xi(k) f(h)\quad
 (b\in B^\times(\mathbf Q),~h\in B^1(\mathbf A_f),~k\in K^0)
$$
and by zero off this set. The archimedean weight is zero. If two such expressions represent the same point, the norm of the rational comparison is a positive rational unit at every finite place, hence one; the remaining difference is in $B^1\cap K^0$ with exactly the indicated character. This proves well-definedness. Rational central rescaling and the action of the finite unit centre give central character $\chi_{137}$ in this normalization.

The complete $2$-adic torus uniformizer has eigenvalue $+1$ on this extension. For $t=1+i$ viewed as a rational quaternion, $L_t R_{t^{-1}}$ is a rational unitary isometry, a quarter rotation in one coordinate and identity in the other. At every finite place it preserves the original two unary lines. At $137$ any needed quarter rotation preserves the Legendre line since $(37/137)=1$, and at $2$ it is unary Fourier on the unshifted vacuum. At infinity it preserves the Gaussian line. The product of the phases is exactly one: evaluate rational theta invariance after an archimedean Weyl displacement $(z,0)$ with $P(2\Omega z)\ne0$. On the one hand its original value is nonzero since $U(0)=1$; on the other the displaced point is left fixed or rotated by a fourth root, which leaves the value and the Gaussian norm unchanged. Thus Egorov on all translates gives $f(t^{-1}ht)=f(h)$. To convert this to the action of the idele supported at $2$, remove the rational $t$ on the left. The other finite factors are integral torus units and the only sign, at $137$, is $(1-37/137)=1$. The set supporting the extension is preserved, so the equation holds everywhere. This obtains the precise full torus used in R108; invariance on norm-one units alone would not give it.

There is also a direct verification that the full function is in the nullspace of $T_3$. The norm component of the support distinguishes the two parities at the inert prime $3$: a rational norm of valuation one there has dyadic unit $3\bmod4$ after normalization, while norms of the allowed dyadic compact lie in $1+4\mathbf Z_2$. Thus the sum over three-adic neighbours is identically zero on the support component. On the opposite component the four neighbours lie in the first. The sum is the odd-vertex compact average of the local spherical test on the even vertices. More explicitly, use the hyperbolic integral basis for the hermitian plane at $3$ (the unramified norm surjects onto the units). The split special unitary group acts in the one-variable $K_3$ Schrödinger space of the norm-form Weil representation. Upper unipotents act by $\psi_3(buN(x))$ with $u$ a unit, and the Weyl element is self-dual Fourier for the unit-scaled trace pairing. Invariance under the odd-vertex stabilizer $\operatorname{diag}(3^{-1},1)\mathrm{SL}_2(\mathbf Z_3)\operatorname{diag}(3,1)$ implies invariance under the upper root with parameter $3^{-1}\mathbf Z_3$ and the lower root with parameter $3\mathbf Z_3$. The first forces support in $3\mathcal O_{K_3}$ because norm valuations are even; the second forces Fourier support in $\mathcal O_{K_3}$, hence invariance under translation by $\mathcal O_{K_3}$. Only zero satisfies both. The average therefore vanishes. Alternatively the cofinal split spectrum and R100's projective CM classification yield $T_3=0$ on every spherical constituent. By the exact 142-coordinate nullity certificate of R108 we now have $F=A\Phi+B\bar\Phi$ with fixed complex constants: both vectors span the two-dimensional kernel and their $T_5$ eigenvalues are $4i$ and $-4i$.

## Separating the conjugate by a determinant-one operator

We use the original outgoing function conventions throughout. For $J\mid j$ the scalar-adjusted determinant-one representative of the expanded lattice has the same value under the extension $F$ as the literal matrix of determinant $Q^{-j}$. Indeed one can multiply the latter by $Q^{j/2}$ centrally at $Q$ and correct by an integral determinant unit there. The scalar discrepancy with the cofinal rotation has unit norm on $X$; choosing the determinant-one correction only changes the right integral factor. All resulting central characters have value one because $4\mid j$ and the central character is quadratic. The same assertion holds after any fixed remote determinant-one translates at a good split prime $l\ne Q$.

Take any even angular character $\gamma$ modulo $Q^j$ and sum the equality with weight $\gamma(c)$ on the entire unit group. A fixed slope reindexing by $\delta_X$ multiplies all three sums by the same scalar. The functions $\Phi,\bar\Phi$ have the same full old toric type $\eta$ (it is quadratic). Thus their two cofinal sums are, up to the common angular, index and level normalization, the full $\eta$-weighted toric periods for the given $\gamma$ or its inverse, according to slope convention. To see this directly, the two split units at $Q$ act on the slope by their ratio, the stabilizer is given by congruence of this ratio modulo $Q^j$, the full old unit actions have the stated type, and every Gaussian ideal can be principalized. Global units change the component ratio by $\pm1$; this is why every even $\gamma$ is allowed. This is the probability-Haar calculation of the single-genus supplement to R100. The calculation also applies after the following remote operator since the integral torus permutes its summands.

Let $\mathfrak l=(\alpha)$ be the Gaussian prime corresponding to the chosen translation space at the remote place, $\alpha$ primary. Put $\epsilon_\pm=(\Re\alpha\pm37\Im\alpha\mid137)$ and $\epsilon_l=\epsilon_+\epsilon_-$. In the original R108 convention $\eta(\mathfrak l)=\epsilon_-$, since the ramified diagonal is the second one. Write $x$ for the value of the moving angular character on the remote shift $(\alpha/\bar\alpha)_{Q,X}$; choosing reciprocal angle inverts it in every term. Use the determinant-one operator
$$
 E_l=l^{-1}\sum_{b\bmod l}R(n(b/l)),\qquad
 n(b)=\begin{pmatrix}1&b\\0&1\end{pmatrix}.
$$
On the spherical lattice its precise action is
$$
 E_l=l^{-1/2}(T_{l^{-1},1}+T_{1,l})-l^{-1}T_{l^{-1},l}
$$
evaluated on that lattice. This follows by separating the second-coordinate unit and nonunit cases. The geometric isometry at this good prime rescales the root parameter by a unit and preserves the sum. By R87's signed unary reciprocity the first-axis expansion at $\mathfrak l$ on the actual graph sum contributes $\epsilon_l\alpha x/\sqrt l$, and the second-axis contraction contributes $\bar\alpha x/\sqrt l$. Here is the calibration necessary to use these single-axis changes. In the one-row model $T_{l^{-a}}$ inserts the normalized opposite chirp at every archimedean displacement. Adjacent positive $a$ have scalar ratio $\epsilon_{F,l}\sqrt l/\bar\alpha$ by the R87 annular identity. Rational rotation of that one coordinate by $\alpha/\bar\alpha$ carries consecutive normalized lattice indicators to one another with the same scalar independently of $a$, including zero, since all remote old unary lines and the Gaussian are eigenlines. Comparing at a displaced point with nonzero section fixes that scalar. At the graph prime the rotation sends the slope to $(\bar\alpha/\alpha)_{Q,X}c$ or its inverse, with unit determinant norm and no new phase. The full calculation is R100's single-genus supplement (2)–(3); all old operators in the present pair are those of the $137$ unary and the unmarked $U$ unary just proved. Consequently $1-E_l$ multiplies this physical toric sum by
$$
 1-(\epsilon_l\alpha+\bar\alpha)x/l+\epsilon_l x^2/l.                       \tag{3}
$$

In contrast to any square-norm inference, this operation keeps the signed periods linear. In a spherical constituent of central character $\chi_{137}$ and outgoing eigenvalue $a_l$ use $h=\operatorname{diag}(l^{-1},1)$. The $l+1$ one-step neighbours are $n(b)h^{-1}$ and the remaining $\operatorname{diag}(1,l)$. Multiplying by $h$ gives $n(b/l)$ and the central $l$ times $h^2$. Therefore $1-E_l$ has toric multiplier
$$
 1-a_l\eta(\mathfrak l)x/l+\epsilon_l x^2/l.
$$
Indeed translation by $h$ gives $\eta(\mathfrak l)x$ by replacing its uniformizer by the global generator; the same moving shift occurs on the original graph. For $\Phi$ the linear coefficient is precisely $\epsilon_l\alpha+\bar\alpha$, since $a_l=\epsilon_+\alpha+\epsilon_-\bar\alpha$. For $\bar\Phi$ it is $\alpha+\epsilon_l\bar\alpha$. Choose one remote, sufficiently large split $l\ne Q$ with $\epsilon_l=-1$. Such primes exist by Dirichlet, and the nonreal Gaussian generator gives $\alpha-\bar\alpha\ne0$. Comparison with (3) proves that $B$ times the $\bar\Phi$ toric sum vanishes, at every even character of every cofinal such level.

Both table functions on unit slopes are even: the rational torus unit $i$ multiplies the slope by $-1$ and the old signed character has total factor one. Finite Fourier inversion therefore gives vanishing of that same $B\bar\Phi$ term at every unit slope. If $B\ne0$, conjugation gives the vanishing of the $\Phi$ term there as well, hence of all $W_j$ at cofinal levels. This is impossible. For fixed sufficiently large split $Q$ the R43 full toric comparison gives that the principal Mellin transform $M_P$ of the actual unit row is nonzero (the registered $\mu$-invariant of its square is finite). That of $U$ is nonzero since its mass is $1-1/\bar\pi$. The unit-ratio pushforward thus has nonzero transform $M_P((1+T)^{-1}-1)M_U(T)$. To see that cofinal levels suffice, for a fixed node sum descendants down from all cofinal levels. These sums satisfy the order-two recurrence with characteristic roots $\bar\pi,e\pi$. Their ratio is not a root of unity by their valuations at the two Gaussian primes. Two consecutive zeros on the subsequence of step $J$ force the complete descendant sequence to vanish. Thus vanishing on all cofinal levels forces every $W_j$ to vanish, and the annular subtraction in R99 (1) would give zero unit-ratio measure. Consequently $B=0$ and $A\ne0$. The scalar $A$ is Gaussian-rational: on any one nonzero cofinal node the comparison gives $A=W_j/(c_{P,Q,j}\Phi)$; the two unary rows are algebraic in the common opposite division field, and its Galois group permutes both unit labels or nonunit labels simultaneously. Their complete sum defining $W_j$ is in $K$. The finite normalizers $c_{P,Q,j}$ and the certified $\Phi$ value are in $K$ as well.

## Recovering depth one and the exact first angular moment

Write $L_j(r)=\mathbf Z_Q^2+Q^{-j}\mathbf Z_Q(1,r)$ and represent it by the corresponding full-idele lattice matrix at $Q$. In the R108 primitive coordinates the *sub*lattice $Q^jL_j(r)$ is used. For $4\mid j$ it has the same $\Phi$ value by the central character. Write $\phi_j(r)$ for this sublattice value and $\phi_0=\Phi(1)=0$. The root value is zero: the full original old $\eta$-toric period at conductor one is precisely the root value up to nonzero volume by class number one and the full old torus lines, and its squared value vanishes by the R108 toric formula and $L(E_{137},1)=0$. Equivalently this entry is zero in the explicit R108 finite certificate. The same root vanishing holds on the horizontal translates if they are used to select a base direction.

The one-step outgoing Hecke relation for these sublattices is
$$
 \sum_{r'\equiv r\bmod Q^j}\phi_{j+1}(r')=
       a_Q(\Pi)\phi_j(r)-e\,\phi_{j-1}(r).
$$
The returning step is the central $Q$ times the parent, hence the indicated factor $e$. For the descendant sum from a given first neighbour to level $J$, let $h_0=1,h_1=\bar\pi+e\pi$, $h_{n+1}=(\bar\pi+e\pi)h_n-eQ h_{n-1}$. With root value zero, the $W$ sum is $h_{J-1}W_1(c)$; the $\phi$ sum is $s_Q^{J-1}h_{J-1}\phi_1(\delta_X c)$. The factor $Q$ in this second-order descendant recurrence accounts for the $Q$ lifts of the parent. The common $h_{J-1}$ is nonzero in characteristic zero because the characteristic roots $\bar\pi,e\pi$ have non-root-of-unity ratio. Accordingly
$$
 W_1(c)=A\, e\,s_Q\,c_{P,Q,1}\,\phi_1(\delta_X c).
$$
Here $c_{P,Q,J}=e\,c_{P,Q,1}$ because $J$ is even, and $s_Q^{J-1}=s_Q$. No division by this descendant factor is made in the study residue ring. On the other hand, applying depth-one unary reciprocity to the full defining sum gives
$$
 W_1(c)=\frac{c_{P,Q,1}}{\bar\pi}
                \sum_{a\ne0}p_a u_{ca}.
$$
The moving signed scalar of the $137$-row thus cancels *exactly*. R108's marked off-apartment line is $r_0=i_Q$, and its angular variable is $x=r_0/r$ with the two identical old lifts included. Substituting $H_Q(x)=2\phi_1(r_0/x)$ proves (1).

Finally sum against $j(x)$, replacing the quotient sum by one fourth of the full unit sum. The factor $j(r_0/\delta_X)$ drops out by the zero mass of $p_a$. Writing $b=ca$ gives $-j(c)=j(a)-j(b)$, and the $j(b)$ term drops out for the same reason. The remaining factor is $\sum_b u_b=\bar\pi-1$. This proves (2) with its sign, its quarter-root multiplicity and its original opposite-axis torsion frame. Algebraic integrality at any good study place away from $Q,2$ and a fixed finite set follows by the original R85 Gaussian multiplication ratios, applied also to the degree-one theta section with fixed torsion divisor. Thus the reduction and division in (2) are legitimate there. The individual source sum on the right, and in particular its frequency of nonvanishing as $Q$ and the study prime vary, remain to be determined.
