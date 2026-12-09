# R1462 — 同一原始截面的秩零反对称输入与单一原秩二输出

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-an-alternating-rank-zero-tensor-and-one-original-rank-two-output-on-the-same-binary-row.md)。以下保留全部证明正文。

# An alternating rank-zero tensor and one original rank-two output on the same binary row

Let $K=\mathbf Q(\delta)$, $\delta=i\sqrt3$, $\omega=(-1+\delta)/2$, and $E_d:y^2=x^3+d$. We use $E_1$ with lattice $\Lambda=\Omega\mathcal O_K$, holomorphic differential $dz$, $R=\Omega/3$, and $A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$. Our physical linear transformation and angular projection are
$$
 B=\begin{pmatrix}1&-2\\2&1\end{pmatrix},\qquad
 (B_*F)(z,w)=F(z+2w,-2z+w),\qquad \Pi=P_1P_2 ,
$$
where $P_i$ averages over the six rotations of coordinate $i$. The degrees are $(72,72)$ before $B_*$ and $(360,360)$ afterward. In this article $F$ always denotes a full binary theta section before either separate projection. We write $s_0(z)=G(3z)$, where $G(z)=\sigma(3z)/(3\sigma(z))$, and retain $b_0(z)=h_{-20000}(\delta z)$, $b(z)=h_{-200}(\delta z)$ with the fixed Hermite frames of [R1406](R1406-the-third-fixed-rank-two-cubic-curve-and-the-two-positive-binary-axes.md).

There is a fixed such row $F$, and a fixed physically normalized unary $r$ belonging to $E_{-32}$, for which
$$
 \Pi F=c_N(s_0\boxtimes r-r\boxtimes s_0),\qquad
 \Pi B_*F=c_O b_0\boxtimes b,\qquad c_N c_O\ne0.                    \tag{1}
$$
The constants allow each of the classical unary sections its established own normalization. Both equalities concern the whole two-variable series. Moreover $F$ and $B_*F$ have simultaneous rotational character one. Thus each of their one-coordinate angular averages is already its displayed two-coordinate average. This allows arbitrary tests in the complementary variable. In particular an ordinary bad prime for $E_{-200}$ gives two exact centered contractions after $B$; the two ordinary rank-zero inputs before $B$ have nonzero central masses.

## The second use of the first dyadic column

At two use the eight-dimensional space fixed by the Weyl operators $D_{4\mathcal O_2}$, with its two-dimensional vacuum $V$ fixed by $D_{2\mathcal O_2}$. The four cells $D_{g/2}V$ are indexed by $\mathcal O_K/2=\mathbf F_4$. The character of $D_{2t}$ on that cell is the commutator of $D_{2t}$ with $D_{g/2}$. This distinguishes the four cells. In the vacuum all vectors are even. The integral operators $D_g$, $g\in\mathbf F_4$, have square one and their commutator on $V$ equals $(-1)^{[g,h]}$, where $[\ ,\ ]$ is the nondegenerate alternating form on the two-dimensional $\mathbf F_2$-space. This follows from the original Weyl pairing: the index-two half-shift pairing is the $E[2]$ Weil pairing. Equivalently $D_1$ is diagonal with signs $+,-$ in the original vacuum basis and its cubic conjugates give the two remaining Pauli operators. For $g\ne0$ the two signs of the reflection $t\mapsto-t$ on $D_{g/2}V$ are its two lines $D_{g/2}\ker(D_g\mp1)$: moving from $g/2$ to $-g/2$ costs $D_{-g}$ with collinear half-pairing one, and $D_{-g}=D_g$ on $V$.

Use $u_+=e_0+c e_1$ in scalar one and $u=e_0-c e_1,\ v=c e_0+e_1$ in scalar five, $c=(1+\sqrt3)/\sqrt2$. Write $G_g$ for the actual degree-eight vacuum component belonging to $(D_{g/2}+D_{-g/2})u_+/2$, and $E'_g$ for the scalar-five dyadic component $(D'_{g/2}+D'_{-g/2})u/2$. Take the three indices in $\mu_3$. We fix their cyclic order in subsequent physical formulas by $G_g(\omega z)=G_{\omega g}(z)$. Inserting rational Weyl lifts identifies these half shifts with the corresponding conjugate lifts in the elliptic variable, as in R1406. Equivalently one can impose this cyclic order by transporting the component at $1$ by rotation. Then $G=\sum_g G_g$ up to one common factor, which we absorb in all three terms. Each is the unique even line in its cell, with nonzero coefficient; at $g=1$ the coefficient follows directly from $D_1$ on $e_0,e_1$, and the other two are its unit rotations.

The original row $H_S$ at two, after $B$, is $\sum_g E'_g\boxtimes D'_gv$. Under projection of the second vacuum onto $u$ or $v$ the two first vectors are $c_R,c_D$ respectively. Normalize at $g=1$ after dividing by $2c/(1+c^2)$ or $(c^2-1)/(1+c^2)$. They are distinct cubic Fourier combinations of the three $E'_g$, with no zero coefficient in either vector. These are precisely the first vectors of the two *ordered* output products of R1406. The second vacuum and its projection constants here only identify $c_R,c_D$; the new test has a second copy of the first column. Put $c_R\boxtimes c_D$ at two.

At three put the odd low vector in **each** output coordinate. In the physical degree-360 basis it is $A_-=e_{-\delta}-e_\delta$, on a common nonzero vacuum line. Here $e_a$ is the reduced translate by $a\Omega/9$ of the $E[3]$-fixed base section on this local factor. Its nine lines are indexed by $a\bmod3\mathcal O_K$. This is the odd low orbit $f_{-1/3}-f_{1/3}$ of the finite three-adic model, in both positions. The two physical lifts on this collinear orbit have one common scale, and their signs are opposite. At five keep **all** of $w_5(i,j)=\mathbf1_{i+2j=0}$, $i,j\in\mathbf F_5$, and elsewhere keep the two original unramified vacua. This prescription defines $B_*F$ and its unique native preimage in the scalar-one theta model. Indeed $B$ is a local automorphism on the finite models away from five. At five the graph is exactly the image of the unchanged pair of scalar-one unit balls by the original substitution. The adelic linear change at infinity is the same $B^t$ and preserves the Gaussian with the indicated scalar change. Alternatively the reduced multipliers for $B^t$ pull back the native product line to the scalar-five product, and the graph imposes its full determinant-five descent. Thus the two physical frames can be chosen by the same global substitution as for R1406.

Since the dyadic lines are separately even and each three-adic line is odd, rational sign projection selects the odd-odd part at five. In the notation of R1406 it has only $Jv_5\boxtimes v_5$ and $v_5\boxtimes Jv_5$. Its unnormalized overlaps are $\sum_j v_5(j)^2$ and $-\sum_jv_5(j)^2$. For either fixed $c_R$ or $c_D$ the first-coordinate cubic rotation and the odd low vector uniquely choose one of those two quinary lines; the matching lines for $c_R,c_D$ are opposite. This is exactly the original first-coordinate table: in degree 360 the full first factor for $c_R$ is $b_0$, and for $c_D$ it is $b$. Applying this table in each coordinate gives the second equality of (1) with a nonzero constant. In particular we did not replace the graph by its odd part before taking the preimage.

The whole output is an eigenvector for simultaneous $\omega$ and simultaneous $-1$. The separate dyadic choices and three-adic low lines are one-dimensional toric lines. The quinary graph is the transform of the two vacuum balls by a matrix commuting with scalar rotation, and the other local factors are vacuum eigenvectors. The nonzero separate output projection just proved forces the simultaneous character to be trivial. It is trivial also on the native preimage since $B^t$ commutes with each simultaneous rotation.

## The nine dyadic cells and the three surviving phases

Native-to-output covariance on Weyl shifts is $(g,h)\mapsto B(g,h)/5$; in the other direction it is $B^t$. On the two vacuum factors the scalar change is the product $(a e_0+b e_1)\mapsto(a e_0-b e_1)$ in each coordinate. This was checked on the four integral/half-integral pairs in R1406 and works for any two vacuum inputs. Thus an output half displacement $(g/2,h/2)$ has native displacement $(g/2+h,h/2-g)$. The residues of the two half cells are unchanged. The extra integral operators on their vacuum spaces are $D_h,D_{-g}$, up to their scalar half-pairings. From the commutator, their actions on each of the two internal parity signs are multiplication by $(-1)^{[g,h]}$. The scalar half-pairings affect neither sign. This also follows by conjugating the integral operators $D'_g\otimes1$ and $1\otimes D'_h$: their changes in the other vacuum variable are multiples of $2$ along the same direction. In particular the original two even output lines transform to an even-even native cell for $g=h$ and to an odd-odd native cell for each of the six ordered $g\ne h$. For example, in the diagonal cell the displacement is $(3g/2,-g/2)$, the extra shifts are both along $g$ and act as $+1$. Every half-pairing in this diagonal computation is exactly one. The nonzero line there is the genuine $G_g\boxtimes G_g$. This accounts for the two-dimensional vacuum in each coordinate.

At three the inverse matrix on the physical marks is again $B^t$. The four contributions in $A_-\boxtimes A_-$ have marks $(s\delta,t\delta)$, $s,t\in\{1,-1\}$, and signs $st$. They go to $((s+2t)\delta,(-2s+t)\delta)$ modulo $3\mathcal O_K$. Lifts differing by $3\delta$ are strictly collinear with the center, with trivial even-degree period sign. For $s=t$ we obtain $(0,-s\delta)$ with coefficient $+1$. For $s=-t$ we obtain $(-s\delta,0)$ with coefficient $-1$. Thus the full native third-place tensor is
$$
      v_0\boxtimes v_\delta-v_\delta\boxtimes v_0,\qquad
      v_\delta=e_{\delta}+e_{-\delta},                                  \tag{2}
$$
where the $e$ on this side have degree 72. The vacuum label $v_0$ is the native unit vacuum; for a dyadic component $G_g(3z)$ the two other labels translate it by $\pm\delta\Omega/9$, or translate $G_g$ by $\pm\delta R$ before composing by $3$. At five the native inverse is just the two even vacuum balls. Hence the native angular average kills every one of the six off-diagonal dyadic cells: at three both factors in (2) are even, and the only odd factors in these cells are at two in each variable. They remain present in the raw $F$ until this projection. In particular there is no nonzero simultaneous solution obtained by simply declaring the inverse dyadic image to lie in a prescribed native first high-even line.

Write
$$
 V_g=\mathcal T^8_{\delta R}G_g+\mathcal T^8_{-\delta R}G_g,\qquad
 \mathscr R G_g(z)=G_g(\omega z)=G_{\omega g}(z).
$$
Before the cubic average the three surviving diagonal terms in physical variables are
$$
 \sum_{g\in\mu_3} k_g\big\{G_g(3z)V_g(3w)-V_g(3z)G_g(3w)\big\}.
                                                                         \tag{3}
$$
Each $k_g\ne0$ since both original output dyadic Fourier columns have no zero coefficient and the collinear inverse sends each high-even line isomorphically to the displayed native line. The three relative phases can be found without inferring the direction of a Weil matrix from its trace. For $T=\delta R$, $\bar\omega T=T-\omega\Omega$. The reduced-translation period factor in degree eight, with $\lambda=-\omega\Omega$, is
$$
 \exp\!\left(\frac{8(\bar\lambda T-\bar T\lambda)}{2A}\right)
  =\exp\!\left(\frac{8\delta|\Omega|^2}{6A}\right)=\omega .
$$
Negating both $T,\lambda$ gives the same factor. The semicharacter is trivial. Consequently $\mathscr R V_g=\omega V_{\omega g}$. The raw row has simultaneous character one, and the operation of keeping the diagonal dyadic cells commutes with this rotation. Tracking one ordered nonzero native dyadic cell therefore gives $k_{\omega g}=\omega k_g$. In the cyclic order $1,\omega,\omega^2$ the three coefficients are $k_1(1,\omega,\omega^2)$. On the other hand $\mathcal A_6G_g=G/3$, and $\mathcal A_6V_g=g^{-1}\mathcal A_6V_1$. Thus there is no cancellation among the three terms after taking $\Pi$.

Here $r=(\mathcal A_6V_1)(3\,\cdot)$. Its central mass is nonzero. Indeed $G$ has exactly the eight nonzero points of $E[3]$ as its zero divisor. For any nonzero half-period $T_2$ the reduced translate $\mathcal T^8_{T_2}G$ is nonzero at $\delta R$: $T_2+\delta R$ is not in $E[3]$. The Fourier decomposition of $G$ for $E[2]$ is the sum of its three nontrivial characters, precisely the three cells $G_g$ above. If all $G_g(\delta R)$ vanished, all four such translates of $G$ would vanish there. Rotation about zero and the same nonzero reduced period factor show that if one of these three values is nonzero, all three are. Each $G_g$ is even, so $V_g(0)=2\exp(-4|\delta R|^2/A)G_g(\delta R)\ne0$. Also $r$ and $s_0$ are linearly independent: their marked third-place supports lie in the disjoint orbits $\{\delta,-\delta\}$ and $\{0\}$ in the coordinate modulo $3\mathcal O_K$. Equivalently in the degree-72 space they belong to disjoint character sets of the abelian $E[3]$-translation group; these characters are distinguished by the nondegenerate $E[9]$ pairing. This proves the first equality of (1), including its nonzero scalar, directly from (3).

The name of the unary is also determined on the genuine finite vectors. At three $v_\delta$ is the symmetric low nonzero orbit used for $E_4$ in the [first-coordinate three-division selector](../notes/2026-12-09-the-first-coordinate-three-division-selector-and-its-two-complete-ordinary-tensor-rows.md); $v_0$ is the $E_1$ vacuum. At five both are vacuum. Relative to the $E_4$ construction, the dyadic wave includes the same ramified quadratic character as $G_{-8}$; this is the character of $\chi_{-2}$ after the norm descent. At three $-2$ is a square in $\mathbf Q_3^\times$, and at five the unramified quadratic is trivial on $\mathbf Q_5^\times$-norms from the unramified quadratic extension. Thus the full torus character there agrees with that for $E_4$. In the scalar-one splitting each of the three tame cubic characters at two occurs once in the high-even dyadic orbit. The principal $\omega$ selects exactly the twist of the $E_4$ line by that fixed ramified quadratic, giving $E_{-32}$ with coefficient $(-2)^3\cdot4$. In other words one first fixes the $-8$ dyadic sector, then uses the $E_4$ third-place line to select its actual dyadic cubic. The [fixed 54-curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md) gives $E_{-32}$, label $1728{\rm m}1$, rank zero with $1.363034090427<L(E_{-32},1)<1.363034090428$; $E_{-8}$ has label $576{\rm e}1$, rank zero. The remaining inverse-cubic member of this family is $E_{-2}$ of rank one. The direct value test above already used the complete actual section.

## The two one-variable outputs, an alternating raw choice and the inert prime five

For any simultaneously invariant raw section $H$, changing the complementary rotation by its inverse in a one-coordinate average proves $P_1H=P_2H=\Pi H$. It follows from (1) that on the ordinary split ray of R1456, with $L$ the unit logarithm and $e$ the full mass, both sides are known with respect to a free complementary variable. In particular if $E_{-200}$ is bad, $L(b)=e(b)=0$. Since $e(b_0)\ne0$, writing $m=L(b_0)/e(b_0)$ gives
$$
 ((L-me)\otimes\mathrm{Id}) B_*F
       =(\mathrm{Id}\otimes(L-me))B_*F=0.                              \tag{4}
$$
Here the invariant functional acts in only its own variable. On the native side the corresponding first contraction, with any scalar $t$, is
$$
 c_N\big\{[L(s_0)-t e(s_0)]r-[L(r)-t e(r)]s_0\big\}.
$$
For the usual projective logarithm $J$ with both unit masks, put $c=1-\bar\pi^{-1}$. We obtain
$$
 J(F)=2c_N c\, e(s_0)e(r)\big(m(s_0)-m(r)\big),\qquad
 J(B_*F)=-c_O c\, e(b_0)L(b).                                         \tag{5}
$$
In this formula $m(u)=L(u)/e(u)$ for each nonzero-mass unary. There is no replacement of the $B$-transported integrand by the native separate average.

A raw alternating choice is $F-j_*F$ with $j=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. Since $B$ commutes with $j$ and both projections of each row have even separate unaries, the first side of (1) doubles and the second becomes $c_O(b_0\boxtimes b-b\boxtimes b_0)$. This step leaves (4) valid. The original ordered tensor $B_*F$ in (1) and its unprojected quinary graph are preferable when distinguishing the two opposite cubic characters.

The quaternion algebra for the common positive norm $Nx+Ny$ is $K+Kj$, $j^2=-1$ and $jz=\bar z j$, ramified at three and infinity. The two ordered products of CM characters in (1) have the same square root $\phi_{-2}$ before unitarization. Relative to this fixed character, the native factors have cubic Kummer parameters $2,4$ and the output factors $100,10$: the four quotients of curve coefficients by $-2$ are $2^2,4^2,100^2,10^2$. In each pair the two parameters multiply to a rational cube. Thus these are the two toric pairs for a common dihedral representation with CM character $\phi_{-2}$, with the same twist convention in both slots. At five $E_{-2}$ has good supersingular reduction and $a_5=0$. The native character is unramified there; the output has the opposite nontrivial cubics on the torus of order six modulo the center and first congruence subgroup.

For example the local spherical vector $v$ of the unitarized representation at five, of norm one, gives six translates $v_t$ through the neighbors of the standard vertex. The unramified nonsplit torus acts simply transitively on these neighbors modulo its center and first principal units. Their sum is zero by $a_5=0$; their pairwise inner products are $1$ on the diagonal and $-1/5$ off the diagonal. Indeed the off-diagonal pairs have distance two in the tree and the spherical matrix coefficient depends only on that distance; summing the six entries in one row fixes this common value. Therefore for each nontrivial character $\xi$ of the six-element quotient,
$$
 \left\|\frac16\sum_t\overline{\xi(t)}v_t\right\|^2=\frac15.           \tag{6}
$$
In particular both requisite cubic components are actual nonzero local lines. The unweighted trace does not annihilate either one. If rational representatives replace these local neighbors in a global split-prime reading, the study-prime test and both unit masks are transported with each representative. A nonzero local norm in (6) gives no value for that global logarithm. Equations (1), (4) and (5) identify the single original output and both reference inputs while retaining this arithmetic requirement.


## 补证：同一立方三列中的完整空分裂树分量

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-three-cubic-characters-of-the-common-lift-and-the-empty-split-tree-component.md)。以下保留全部证明正文。

# The three cubic characters of the common lift and the empty split-tree component

Let $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$ and $E_d:y^2=x^3+d$. In the physical frames of [the alternating rank-zero tensor](../notes/2026-12-09-an-alternating-rank-zero-tensor-and-one-original-rank-two-output-on-the-same-binary-row.md) the degree-72 native pair consists of $s_0=G_{-8}(3\,\cdot)$ and $r$ of coefficient $-32$. The degree-360 output has the first-column sections $b_0=h_{-20000}(\delta\,\cdot)$, $b=h_{-200}(\delta\,\cdot)$. Its ordered tensor was $b_0\boxtimes b$. We use the reversed order $b\boxtimes b_0$ to compare its first character with that of $s_0\boxtimes r$. The projected tensor changes order, and the sign of the projective logarithm changes with it.

Write $\phi_d$ in the fixed CM type, and write $\eta_t$ for its relative cubic Kummer character when the coefficient is multiplied by $t^2$. Thus $\phi_{d t^2}=\phi_d\eta_t$ with the original common convention; the following local comparisons and the conclusion are also invariant under simultaneous inversion of all the $\eta$. Put $\pi=\operatorname{AI}_{K/\mathbf Q}\phi_{-2}$ in unitary normalization and use its weight-two definite transfer to $\mathcal B=(-3,-1)$, ramified at $3,\infty$. In this paragraph $\pi$ denotes the representation, and $\varpi$ below will denote a generator above the split study prime. For $j=0,1,2$ consider
$$
              \Omega_j=\eta_2\eta_5^j,\qquad
     (\phi_{-2}\Omega_j,\ \phi_{-2}\Omega_j^{-1}).                \tag{1}
$$
Removing sixth powers of rational scalars gives the following complete table for this cubic subgroup:
$$
\begin{array}{c|c|c|c|c}
j&\text{first cubic parameter}&\text{second cubic parameter}
 &\text{two elliptic coefficients}&\text{ranks}\\ \hline
0&2&4&-8,\ -32&0,\ 0\\
1&10&100&-200,\ -20000&2,\ 0\\
2&50&20&-5000,\ -800&1,\ 1 .
\end{array}                                                        \tag{2}
$$
Indeed the parameter products are $8,1000,1000$, respectively, and the elliptic coefficients are $-2t^2$ in every entry. Both members of the last pair have sign $-1$ and certified rank one: their labels are $43200{\rm ha}1$ and $14400{\rm df}1$ in the [fixed 54-curve computation](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). The middle and first pairs in (2) are the actual ordered products in the two separate projections of the cited alternating computation, not a new normalization based only on central values.

Fix a sufficiently large ordinary split study prime $p$ on the common ray $\varpi,\bar\varpi\equiv1\bmod720$. For each $j$ take the full finite toric test line for $\Omega_j$, spherical at every other good place, including $p$ before the ordinary boundary subtraction. Our assertion about the last row is pointwise. With the evaluations on that fixed split study tree, the entire vector of the last row has value zero at every vertex. Consequently its ordinary distribution vanishes at all primitive, imprimitive, tame and wild characters and against every transported test on this tree. Other old places are fixed throughout this assertion. We prove at the same time that all three marked lines actually exist.

## The positive genus of the native and the target lines

On the whole automorphic representation of $\mathcal B^\times$ define
$$
         (\mathscr S f)(g)=\epsilon_K(\operatorname{nrd}g)f(g),      \tag{3}
$$
where $\epsilon_K$ is the quadratic character attached to $K$. The dihedral lift $\pi$ is fixed by this self-twist, and multiplicity one preserves its definite realization. For a local or adelic right translate $R(h)$,
$$
                \mathscr S R(h)=
        \epsilon_K(\operatorname{nrd}h)\,R(h)\mathscr S.              \tag{4}
$$
Both $K_v^\times$ and the center have sign $+1$ under this norm character at every place. At unramified good places it is trivial on a spherical stabilizer, and at infinity the reduced norm is positive. Thus $\mathscr S$ preserves each full marked line with the prescribed spherical vectors. Local toric multiplicity one here is for the quotient of $K_v^\times$ by the center with the **full** character, including the value at a ramified uniformizer. It gives a unique line where a nonzero such vector exists. One does not get the same uniqueness merely by fixing a deep principal congruence subgroup.

For $j=0$ the positive norm comparison and the physical tensor give a nonzero transfer. The two unaries have nonzero central masses. With $e(s)$ the full mass and $c=1-\bar\varpi^{-1}$, the constant of the ordinary projective product is $c^2 e(s_0)e(r)\ne0$. Hence at least one of the finitely or countably many original $p$-tree observations is nonzero: ordinary stabilization and its compatible distribution are linear in those vertex values. Every queried adèle is the identity outside its original old marks and $p$, and the norm character is trivial on the entire $\mathcal B_p^\times$ because $p$ splits in $K$. In the test-vector convention the old marks are part of $f$ and one evaluates at $(1,\ldots,g_p,\ldots,1)$. Thus (3) has eigenvalue $+1$ on the native $\Omega_0$ line.

For $j=1$ the known degree-360 identity already identifies the vectors $b,b_0$ with nonzero scale. We also verify nonzero observation on the original split tree without assuming a nonzero derivative. For a physical unary $s$ put
$$
 U_s(n)=\int_{\mathbf Z_p^\times}\langle x\rangle^n\,d\mu_s(x),
 \qquad n\in\mathbf Z_p,\qquad \langle x\rangle=x/\omega_p(x).
$$
At $n_i=6(p-1)p^i>0$, $U_b(n_i)$ is the original positive Hermite coefficient multiplied by the common nonzero period power and by $1-\bar\varpi^{-1}(\varpi/\bar\varpi)^{n_i}$. The latter is nonzero at the selected place, where $\varpi$ is a nonunit. The positive coefficients of the original $-200$ row in all such weights are nonzero by [the fixed positive diagonals](../notes/2026-12-08-two-fixed-jet-determinants-of-the-cubic-packet-and-every-positive-even-diagonal.md) and the [ordinary Brandt comparison](../notes/2026-12-08-the-arithmetic-unitary-group-and-a-finite-ordinary-brandt-model-for-the-three-original-logarithmic-periods.md). At the same time $U_{b_0}(-n_i)\longrightarrow c e(b_0)\ne0$, by continuity of the bounded measure on units. The product $U_b(n_i)U_{b_0}(-n_i)$ is therefore nonzero for all sufficiently large $i$. This is a value of the original norm-matched, stabilized projective distribution. It forces a nonzero observation and thus forces genus $+1$ for $\Omega_1$ as well. The positive-weight Euler formula was used only at positive integral $n_i$. The central mass of this row itself is zero.

## The four marked factors comparing the first and third lines

At two, $5$ is a cube in $\mathbf Q_2^\times$ by Hensel lifting at the unit residue, since the cube map is an automorphism on the principal pro-two units. Therefore all the local characters $\Omega_{j,2}$, with their full toric lines in the same representation, agree. This uses the ordered $b\boxtimes b_0$ for $j=1$. One can also see the underlying projective type directly: $16(-2)^3=-128=2^6(-2)$, so $E_{-2}$ is the quadratic twist of the conductor-27 curve $E_{16}$ by $-2$. This observation does not replace the full cubic character at two by a spherical test.

At three, the rational unit $100=1+99$ is a cube in $\mathbf Q_3^\times$. The exponential and logarithm give $(1+3\mathbf Z_3)^3=1+9\mathbf Z_3$. Since $50\cdot2=100$, we have the exact equality $\Omega_{2,3}=\Omega_{0,3}^{-1}$ as characters of $K_3^\times$. A cubic character trivial on $\mathbf Q_3^\times$ has value one on $\delta$: the image of $\delta$ has order two modulo that center. Let $\mathbf j\in\mathcal B_3^\times$ with $\mathbf j^2=-1$, $\mathbf j z\mathbf j^{-1}=\bar z$. Its reduced norm is $1$. A right translate by $\mathbf j$ carries the full $\Omega_{0,3}$ line to the full inverse toric line, since $\bar z z$ is central. This carries the uniformizer as well as the units. It incurs sign $+1$ in (4). For comparison the actual middle character $\Omega_{1,3}=\eta_{10,3}$ is trivial because $10\in1+9\mathbf Z_3$. Its test is precisely the old first-column low line after changing the overall extension to $\phi_{-2}$; we did not move the last line to that middle one.

At five, $K_5/\mathbf Q_5$ is unramified quadratic and $\pi_5$ is unramified with $a_5=0$. The native $\Omega_{0,5}$ is trivial on the units, since the cubic extension defined by the unit $2$ is unramified or trivial at residual characteristic five. Its value on the central uniformizer $5$ is one, so this toric line contains the spherical vector $v$. The characters of $j=1,2$ are the two inverse nontrivial cubics of the order-six quotient of $K_5^\times$ by $\mathbf Q_5^\times$ and the first principal units. The Kummer parameter has valuations one and two at five, and its cubic ramification there is tame. Take the ordinary translates $v_t$ of $v$ through the six neighbors of its spherical vertex. For a unit normalization, $\sum_t v_t=0$ and $\langle v_t,v_{t'}\rangle=-1/5$ for different neighbors, by the spherical distance-two coefficient as in (6) of the alternating comparison. Each desired cubic projection has squared norm $1/5$. Thus it supplies a nonzero vector on its full toric line. All elements taking the spherical vertex to a neighbor have odd determinant valuation, and the local quadratic character of the unramified quadratic extension takes value $-1$ on their determinants. Projecting the translates by the compact torus preserves this one sign. In particular either of these local neighbor projections changes the sign in (4) compared to the spherical factor.

Away from $2,3,5,p$ all the characters in (1) are unramified. The distinguished test remains spherical there in a fixed realization. At a split prime the spherical vector need not be a torus eigenvector for every uniformizer; the unramified toric integration uses this same normalized spherical test. This distinction leaves (3) and (4) unchanged. At $p$ itself the input is the same spherical vector, and at infinity the type is the same. Combining the identical dyadic vector, the norm-one ternary normalizer and the quinary cubic projection constructs an actual nonzero pure tensor in the $\pi$ realization for the third row. Indeed the local operators act on independent tensor factors of the restricted product; both changed factors are nonzero. All translates in this construction have norm character $-1$ globally, since only five contributes a minus sign. By (4) its new genus is $-1$. The two inverse local characters at three were essential to this sign computation.

Every original $p$-tree adèle has sign $+1$ for split $p$. Evaluating (3) on the negative-genus vector proves that all of its values on this tree are zero. This includes old-marked terms of the entire ordinary parent subtraction, individual tangent directions and all depths. If a projective test on this tree is precomposed with a Möbius matrix at $p$ one still evaluates identically zero observations. A further change at an old or an inert auxiliary place can change the genus and must be checked separately.

Thus, among the three fixed cubic columns in (1), one positive-genus column supplies two genuine rank-zero inputs, another positive-genus column contains the original rank-two output, and the remaining column has been removed at the level of all split-tree observations. The local order-six orbit also has characters outside this cubic family. A full good-five formula has to retain their actual old compatibility and the transport at the study prime; neither (4) nor $a_5=0$ identifies the two surviving projective logarithms.
