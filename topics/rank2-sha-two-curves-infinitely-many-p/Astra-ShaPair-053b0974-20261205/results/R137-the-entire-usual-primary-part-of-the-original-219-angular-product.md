# R137. The entire usual primary part of the original 219-by-3 angular product

**Proved intermediate result.** All local conditions are the usual elliptic Kummer conditions. The infinite-prime conclusion in the topic README is not asserted.

Let $K=\mathbf Q(i)$ and retain the complete signed vector $\Phi$, the fixed neighbour $g_3$, the quadratic character $\eta$ at the specified prime above $73$, and the full eight-value angular table $H_Q$ of R18. Thus
$$
 \Pi=\operatorname{AI}_{K/\mathbf Q}(\rho\tau_3\eta^c),\qquad
 \eta\eta^c=\tau_{219}\tau_3,\qquad \chi=\chi_{73}.
$$
For $L=\Re,\Im$ put
$$
 \mathcal B_{219,Q,L}=\prod_{x\in\mathbf F_Q^\times/\mu_4}
                          x^{L(H_Q(x))}
       \quad\text{in }\mathbf F_Q^\times/\mu_4 .
 \tag{1}
$$
The good auxiliary primes here satisfy $Q\equiv1\bmod8$ and avoid the fixed bad old places. No residual Frobenius condition at a study prime is imposed on $Q$.

There is one finite set $\mathcal S_0$ of study primes, independent of $Q$, the auxiliary division prime and all depths, with the following property. If $p\notin\mathcal S_0$, $a\ge1$, and the usual $\Sha(E_{219}/\mathbf Q)[p^\infty]$ contains an element of order $p^a$, then both elements (1) are $p^a$-th powers whenever $p^a\mid Q-1$. Consequently
$$
 \#\Sha(E_{219}/\mathbf Q)[p^\infty]=\infty
 \ \Longrightarrow\
 p\nmid \operatorname{ord}(\mathcal B_{219,Q,\Re})
          \operatorname{ord}(\mathcal B_{219,Q,\Im})
 \quad\text{for every such }Q.                                  \tag{2}
$$
A nonzero original angular logarithm modulo $p^a$ at one $Q$ bounds the exponent of the entire primary group by $p^{a-1}$ and hence proves its finiteness. This replaces the square-root depth loss in R107 for this original table. It does not prove the required nonzero logarithms.

## 1. The fixed fine old model and its exact trace

We apply the integral geometric argument of R129 on the original $219$ representation, rather than extracting a linear assertion from the square $H_Q^2$. The changed old places and inactive axis must be checked.

At $2$ use the full toric-unit level and $1+4\mathcal H_2$ as in R126, with the actual R18 toric line. The character $\eta_2$ is trivial on units but has value $-1$ on $1+i$; this uniformizer value remains in the weighted trace. It cancels the corresponding transformation of $\Phi$ when a global generator is changed. At $73$ take the kernel of the bottom-right quadratic character of the signed $K_0(73)$ line. At $3$ take the inverse image of the scalar matrices modulo $3$ in $\mathrm{GL}_2(\mathbf Z_3)$, with its central scalars retained. Pull back the original $\chi_{-3,3}(\det)$-twisted spherical vector to this level and keep the same marked neighbour $g_3$. This vector is invariant under the indicated level because the determinant of a scalar residue is a square.

The projective $3$-level is torsion free: after multiplying a representative by a scalar it is in $1+3M_2(\mathbf Z_3)$, and the logarithm of a representative of finite projective order is scalar. The definite stabilizers are finite modulo the centre, so this kills all effective stabilizers. The resulting integral graph is the thickness-one graph used in R118 and R129. We do not replace its vertex vector by the four-neighbour sum $\Phi^*$ and then sum over $g_3$ again.

Here is the count on this same fine model. Embed $i$ at $3$ by
$$
 i=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
 \qquad g_3=\begin{pmatrix}3&0\\0&1\end{pmatrix}.
$$
For a torus unit $a+bi$,
$$
 g_3^{-1}(a+bi)g_3=
       \begin{pmatrix}a&-b/3\\3b&a\end{pmatrix}.
$$
Belonging projectively to the scalar level modulo $3$ is equivalent to $b\in9\mathbf Z_3$. The fine local torus quotient is therefore
$$
 |(\mathcal O_K/9)^\times/(\mathbf Z/9)^\times|=12.
$$
The coarse neighbour stabilizer requires only $b\in3\mathbf Z_3$ and has index $4$. Thus the fine marking introduces a factor $3$ at this fixed place. The signed kernel at $73$ introduces a factor $2$; at $2$ the toric unit index is $1$. Global $\mu_4$ has image of order $2$ in the $3$-quotient and trivial quadratic sign at $73$. The number of fine fixed old sheets is consequently
$$
                         h_{\rm old}=12\cdot2/2=12.             \tag{3}
$$
Since $i$ is not in the fine stabilizer at $3$, the varying split conductor-$Q$ fibre over each old sheet has the full $Q-1$ slopes. There are $12(Q-1)$ fine points, compared with $2(Q-1)$ points in R18's coarse $\operatorname{Pic}(\mathbf Z+3Q\mathcal O_K)$ packet.

The ratio is not merely a cardinality calculation. At $3$ each of the three finer lifts has the same value: their difference is in the compact neighbour stabilizer, its determinant twist has trivial sign, and $\eta_3=1$. At $73$ the two changes of sign in $\eta(t)\Phi(tg_3g_Q)$ cancel. At $2$ the full toric character, including its uniformizer, cancels as above. All angular labels are the original ones. Thus for the unaveraged fine trace
$$
 \sum_{\text{fine }t}\eta(t)\Phi(tg_3g_Q)[e(t)]
                           =6H_Q                                  \tag{4}
$$
in the entire Gaussian group ring. Each angular coefficient has $48$ fine terms above its eight coarse terms. The normalized old average would give $H_Q/2$ instead; throughout the proof we use the unaveraged trace. The constant $6$ is independent of all varying primes and depths.

## 2. The integral single quotient

Write $m=p^a$. At a split study prime work in either Gaussian embedding with $R=\mathbf Z/p^a$; at an inert study prime work in $R=\mathbf Z_p[i]/p^a$, retaining its coefficient involution. Exclude the fixed primes of the old indices and the content of $\Phi$.

Choose a division prime $\ell$ inert in $K$, congruent to $-1$ modulo $m$ and all fixed old congruences, and different from the other primes in use. On the full discriminant-$2\ell$ Shimura curve with the preceding old model use the product $A$ of connected-component Jacobians and the product principal polarization. Its division-uniformizer action $W$ has square one on the fixed central summand. Indeed rational scalar transport is in the old dyadic torus units, scalar at $3$, and has $\chi_{73}(\ell)=1$ at $73$. This also accounts for the determinant components.

Put $f=\Phi$ on the even vertices and zero on the odd vertices, $f_\nu=f+\nu Wf$ and $\xi_{\nu,a}=\partial^*f_\nu\bmod m$, for $\nu=\pm1$. Since $a_\ell(\Pi)=0$,
$$
 \partial\partial^*f_\nu=(\ell+1)f_\nu,\qquad
 \xi_{\nu,a}\in H_1(\mathscr G,R),\qquad
 (\xi_{\nu,a},H_1(\mathscr G,\mathbf Z))=0\bmod m.
 \tag{5}
$$
It is primitive: a zero residual gradient would make $f_\nu$ constant on each component. A fixed good inert Hecke prime, for instance $7$, acts by zero on this vector; a fixed power acts by $(7+1)^k$ on componentwise constants after their finite determinant permutation is killed. Excluding the fixed prime divisors of this number and the content of $\Phi$ contradicts constancy.

The integral Raynaud construction, single-copy matrix-algebra argument and polarization of R129 now give
$$
 j_{\nu,a}\in A[m],\qquad \operatorname{Fr}_\ell j_{\nu,a}=\nu j_{\nu,a},
 \qquad
 q_{\nu,a}:A[m]\longrightarrow V_{\Pi,m}.                       \tag{6}
$$
Here the literal gradient copy is $V_{\bar\Pi,m}$. The positive outgoing value eigenvalue is $a_s(\Pi)$, its covariant chain has eigenvalue $\chi_{73}(s)a_s(\Pi)=\bar a_s(\Pi)$, and the Weil-dual quotient has the original eigenvalue. This is the full positive-coset convention of the R118 correction; neither $\Phi$ nor an angular label is conjugated. The unique lift with period coordinate $\xi_{\nu,a}$ is obtained by $(\operatorname{Fr}_\ell+\nu)/(2\nu)$ on the inertia-invariant lift. Its order is exactly $m$.

For completeness, the uniformity in $\ell,a$ in this application is geometric. The incidence cokernel is torsion free, all units over the strict unramified local field are $m$-divisible, and (5) kills the valuation obstruction. On the Hecke eigenspace the integral characteristic relations give $M_2(R)$ by the R129 polarized matrix calculation. The two CM characters are residually distinct outside a fixed finite set and are exchanged by rational conjugation. The distinguished Frobenius eigenspace of this two-dimensional representation is a direct line. Consequently its orbit is one free primitive copy and its polarization dual is the surjection (6). No isogeny degree depending on $\ell$ is divided out. Multiplication by $p^b$ on a curve admissible at precision $a+b$ respects these choices.

After the same $\eta$ trace, the quotient over $K$ has axes
$$
              W_{0,a}=\bar\rho\tau_3\bmod m,\qquad
              W_{+,a}=\rho\tau_{219}\bmod m.                    \tag{7}
$$
Thus the reference curve is $E_3$, not $E_1$. Put $W_{-,a}=W_{+,a}^{\vee}(1)$. At $\ell$ the projected local Kummer class lies in the same mixed line as in R129; both its CM projections are isomorphisms of free $R$-lines, since rational $\ell$-Frobenius interchanges them by units. Pairing with $j_{\nu,a}$ reads the graph valuation
$$
 \langle\operatorname{sp}D,f_\nu\rangle
       =\sum_{\text{fine }t}J(e(t))\eta(t)\Phi(tg_3g_Q)
       =6\sum_x J(x)H_Q(x).                                   \tag{8}
$$
The componentwise degree correction uses the fixed inert Hecke operator above and evaluates to zero. Formula (8) is valid term by term before the full fixed old trace.

## 3. Usual local conditions and the conductor-one mother

Let $P_0$ be the fixed-old, conductor-one mother on this model; conductor one here refers to the varying prime, so the true $g_3$ and its fine markings remain. At $\ell$ its graph value is the full conductor-one toric period. It is zero in characteristic zero by R18's toric comparison and $L(E_{219},1)=0$, including the translated $3$-vector. At other good non-study places its Kummer class is unramified.

At study places $A$ and the target elliptic curves have good reduction and the fixed old field is unramified. The map on finite $p^a$-torsion in (6) extends to finite flat groups for every $a$, by the low-ramification theorem used in R129, with $e=1<p-1$. The resulting flat image is the usual elliptic Kummer image. This holds both for ordinary split and supersingular inert $p$ and commutes with coefficient idempotents. At each fixed old bad place the full target $H^1$ is zero for all sufficiently large $p$ at level one, hence at every layer by the coefficient filtration. These are exclusions depending only on the fixed curves and old fields.

R18 records $L(E_3,1)\ne0$ with the original period normalization. Its registered rank-zero finite-$\Sha$ input removes only finitely many further primes, after which the usual Selmer group on $W_{0,a}$ is zero for every $a$. Therefore the projected mother is a usual class
$$
                 z\in\operatorname{Sel}(K,W_{+,a}).
$$
Its entire localization at $\ell$ is zero: the original local class is in the mixed line, whose inactive coordinate is zero and whose two projections are units. This assertion uses the whole local Kummer line, not only a vanishing singular row.

## 4. The mother vanishes when an order-$p^a$ Sha class exists

We give the dependency check for the all-depth argument, including inert study primes. A rational usual Sha element of order $m$, lifted through the $m$-Kummer sequence, has nonzero image in $\Sha[p]$ under multiplication by $p^{a-1}$. Together with two saturated rational Mordell–Weil classes it supplies three independent residual directions in the usual $m$-Selmer. Restriction to $K$ and projection to either of the conjugate CM axes preserve these three independent directions, as in R129. Localization at the unique $K$-place over $\ell$ is one finite row; its kernel on these directions contains two independent primitive coordinates.

Suppose $z\ne0$ and write $z=p^{a-b}\widehat z$ with $1\le b\le a$ and nonzero residual $\widehat z$. The coefficient cohomology sequences give this expression since global coefficient invariants vanish. Choose a usual dual class $w$ strict at $\ell$, whose appropriate conjugate residual coordinate is independent of $\widehat z$.

For a split comparison prime $s$, with $s\equiv1\bmod m$, write $v,\bar v$ for its two places,
$$
 A_v=\eta(v)^{-1},\qquad B_v=\eta(\bar v)^{-1},\qquad
 L_s=C_s^+-A_v-B_v.
$$
Trace the conductor-$s$ child first by the **sum** over the prime-to-$p$ kernel. If $n=p^{v_p(s-1)}$ and $d=(s-1)/n$, the exact norm and reduction identities are
$$
 N_\Gamma P_s=L_sP_0,\qquad
 \bar P_s=dB_v\bar P_0\text{ at }v,\qquad
 \bar P_s=dA_v\bar P_0\text{ at }\bar v .                       \tag{9}
$$
All fixed $3,73,2$ marks are transported together. They commute with the good $s$ correspondence, so their full trace preserves these identities. In particular the old $3$ packet is not traversed a second time. Inverse cosets must transport the full norm, both horizontal parents and the child by the same central diamond; (9) is the positive convention.

The actual extension $A(\bar K)/\ker q_{\nu,a}$ supplies the descended derivative cocycle of R129 (5). The necessary hypothesis is either that $L_s$ is zero on the coefficient module or that the mother has an invariant division lift. Its singular row at $v$ is
$$
 A_v\bigl(1-s(B_v/A_v)F'^{-1}\bigr)(F'-1)\bar u,               \tag{10}
$$
where $F'$ acts on the twisted fibre; at $\bar v$ interchange $A_v,B_v$. This formula follows from $C_s^+=A_vF'+sB_vF'^{-1}$ and the two reductions in (9). It holds over $R$ at all depths. It retains the same rational inertia generator at both places with their conjugate ray orientations.

For the contradiction choose $\chi_{73}(s)=-1$ and $\operatorname{Fr}_s=1$ on $E_{219}[m]$. Then $A_v=-B_v$, the inactive $E_3$ axis has Frobenius $-1$ (the norm is $s=1\bmod m$), and $L_s$ kills both axes. The active singular row in (10) is $2A_vp^{a-b}$ times the finite value of $\widehat z$; the inactive row is zero. Such old signs and elliptic actions are simultaneously available. The fixed old normal field has degree prime to large $p$ and is unramified at $p$. For split $p$ the two ordinary inertias give the two Cartan factors; for inert $p$ the height-one Gaussian formal module gives the full unramified quadratic Cartan. Each corrects an old Frobenius lift to the required elliptic action. These are exactly the image arguments of R129, with $\chi_{137}$ replaced by $\chi_{73}$ and the fixed rational twist $\tau_3$ retained.

Restriction of residual cohomology to the old and $m$-torsion field is injective: first use the prime-to-$p$ old degree, then the Cartan's central $-1$ and its nontrivial scalar action. The independent Kummer coordinates consequently have full translation image modulo $p$, and at higher precision by Nakayama.

At split study primes choose the four conjugate increments so that $\widehat z$ and $w$ have unit values at $v$ and zero at $\bar v$. The sum of local invariants is then nonzero of valuation $a-b$. At inert study primes use the rational semilinear involution $J=c\sigma$ on the active axis and take $w=\sigma y$ with $y$ strict, $J$-fixed and residually independent of $\widehat z$. At one and the same Frobenius lift write $(Z,Z',Y)$ for $(\widehat z,J\widehat z,y)$ modulo $p$. The sum at the two places, up to fixed nonzero factors, is
$$
                       A ZY^p+B(Z')^pY
                       \quad\text{in }\mathbf F_{p^2}.        \tag{11}
$$
Here $A,B\ne0$ include the old signs and conjugate local orientations. The projection to $(Z,Y)$ is surjective. If $Z'$ is independent, take $Y=1,Z'=0,Z\ne0$. Otherwise $Z'=\alpha Z+\beta Y+\gamma$ on the fixed coset; for $Y=1$, (11) is a polynomial of degree at most $p$ with nonzero linear coefficient, so is nonzero somewhere in the $p^2$-element field. This is the same-field argument of the inert R129 supplement, before any trace to $\mathbf F_p$. Chebotarev realizes the required single Frobenius in both cases.

All remaining local invariants vanish. The dual class is strict at $\ell$. Away from $\ell,s$ the descended class and the dual class are usual perpendiculars: the Kummer condition descends across the unramified conductor-$s$ extension, by surjectivity of good elliptic norms and local duality, also at $p$; fixed old bad targets vanish as above. Global reciprocity contradicts (10) or (11). We have proved
$$
                         q_{\nu,a,*}\kappa_m(P_0)=0             \tag{12}
$$
for every admissible $\ell$, either sign, and either coefficient convention.

## 5. An arbitrary original angle and the entire primary subgroup

Fix now any good $Q$ with $m\mid Q-1$. Choose a division prime $\ell\ne Q$ in the same old congruences where one primitive usual dual Mordell–Weil class of $E_{219}$ has unit finite localization. Such primes exist by the final Chebotarev argument in R129: over the old and torsion field its nonzero residual Kummer coordinate has full Cartan-stable translation image; in the rational conjugation coset, multiplication of a Frobenius lift by a translation changes the value at its square by $1+c$. This has nonzero projection to either CM axis, for both split and inert study primes. Exclude the fixed saturation primes of this chosen point.

Equation (12) gives a $G_K$-invariant $m$-division lift of the mother in the actual quotient extension. Thus the derivative descent (9)–(10) applies to $s=Q$ without assuming any special Frobenius action there. Its singular value at each place over $Q$ is zero because the factor $(F'-1)\bar u$ is zero. The resulting class is usual away from $\ell$.

The odd anticyclotomic conductor-$Q$ extension splits completely at the inert rational $\ell$: its unramified Frobenius is fixed by conjugation, which acts on the odd ray group by inversion. Hence localization at $\ell$ is the projected Kummer class of the actual derivative of $P_Q$ and lies in the same mixed line. Pair its active axis with the chosen usual dual point. The only possible local invariant is at $\ell$; global reciprocity and the unit finite value force its singular coordinate to vanish. The mixed-line projection is a unit, so the full graph row (8) is zero.

Because $6$ is invertible in $R$, this says
$$
                 \sum_x J(x)H_Q(x)=0\bmod p^a                \tag{13}
$$
for every original logarithm $J:\mathbf F_Q^\times/\mu_4\to\mathbf Z/p^a$. At split study primes carry this out at both coefficient embeddings and subtract the two equalities to obtain separate zero real and imaginary logarithms. At inert study primes $1,i$ are a free basis over $\mathbf Z/p^a$, so the single equality over $R$ gives the same two conclusions. Origin shifts contribute the exactly zero augmentation, and a generator change is a unit. The prime-to-$p$ fibre was summed, never divided.

This proves the finite-layer assertion. An infinite usual primary group of finite cotype has elements of every order $p^a$. Taking $a=v_p(Q-1)$ proves (2); no square-root loss remains. Conversely a nonzero logarithm rules out an order-$p^a$ Sha element, so the group has bounded exponent. A primary group of finite cotype and bounded exponent is finite.

The fixed exclusions used above consist only of the old model and character indices, the primitive vector and fixed degree correction, the two fixed elliptic bad-place groups, the finite rank-zero $E_3$ group, the chosen Mordell–Weil saturation indices, and the fixed residual CM exceptions. None depends on $Q,\ell,a$.

## 6. Exact remaining horizontal statement

Together with R129 for $137$, this gives the following sufficient criterion for the user's goal: the orders of the four original angular products, as $Q$ varies over the stated good primes, have infinitely many distinct prime divisors. Mere unbounded order is not sufficient, since powers of a fixed finite set can grow.

More explicitly, suppose only finitely many study primes are successful for either curve and include them and all fixed exclusions in $\mathcal S$. Then every original angular order is supported on $\mathcal S$. For any compatible progression satisfying
$$
 Q\equiv9\bmod16,\qquad Q\not\equiv1\bmod r
                    \quad(r\in\mathcal S,\ r\text{ odd}),
 \tag{14}
$$
all odd $\mathcal S$-parts of $\mathbf F_Q^\times/\mu_4$ are absent and its $2$-part has order two. Both original tables have even coefficients, by their actual two-lift formula, so all four products in (1) and its $137$ counterpart are the identity. Proving one nonidentity original product on every such progression would therefore finish the first goal. On the plus $137$ subprogression, R136 reduces this to a nontrivial value of $G_+(0)^8$. We have not proved this horizontal assertion.

## Registered inputs and provenance

The actual $219$ form, its full old local types and eight-value trace are [R18](R18-fixed-gaussian-definite-form-and-original-first-toric-residue.md); its original rational-angle presentation is the [R18 supplement](R18-supplement-the-same-first-residue-as-a-four-square-product.md). [R134](R134-the-original-219-by-3-table-as-a-signed-jacobi-correlation.md) and its [old-factor supplement](R134-supplement-the-degree-three-reference-and-the-complete-old-factors.md) identify the same source and retain its four neighbours. They are not an extra iteration in (4).

The thickness-one model and geometric normalization are [R118](R118-a-normalized-single-residual-quotient-at-the-auxiliary-division-prime.md), its [positive-coset correction](R118-supplement-positive-coset-and-dual-cm-axes.md), and the old-level description in the [R126 finite-row supplement](R126-supplement-the-actual-finite-frobenius-row-and-inert-descent.md). The integral quotient, norm cocycle, usual finite-flat descent and all-depth reciprocity arguments used after their new old-place checks are the [split R129 proof](R129-the-entire-split-primary-part-of-the-original-angular-product.md) and [inert R129 supplement](R129-supplement-whole-primary-and-compatible-scalar-at-inert-study-primes.md). These registered results are used with the corrected covariant eigencharacter. The only changed fixed trace count is computed in (3)–(4), rather than copied from the $137$ model.
