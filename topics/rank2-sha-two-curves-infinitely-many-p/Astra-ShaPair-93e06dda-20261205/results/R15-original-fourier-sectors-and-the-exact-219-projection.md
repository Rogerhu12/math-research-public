# R15. The original Fourier sectors at one cusp and the exact 219 projection

**已证明（中间结果）。主目标尚未证明。**

Use the fixed joint fine source, the two contracted maps to $A:y^2=x^3-5x$, and the conductor-800 representation $\pi_A$ of [the original two-vector comparison](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md). Write $\omega_d=P_d^*(dx/(2y_A))$, where $P_d=F_d-F_d(O)$, and $J_d=\log_A(P_d)$. All operations below are on the finite vector of this actual weight-two differential. They commute with the contraction by $[i]$ on the target because the finite operators used are rational linear combinations of level operations. For a changed vector $v$, write $J(v)$ for the primitive of its differential with constant zero at the same mark.

Put $I=\mathbf Q(i)$. Transport the $219$ chart to the common source by $t_3=27t$ and the isomorphism of the two elliptic families over $\mathbf Q(\sqrt3)$ from the original comparison. This is an isomorphism of elliptic curves with Gaussian action at the center. It identifies their integral Gaussian Tate modules there and does not insert any local $3$-isogeny. The $3^{3n}$ factor in the common coefficient of $X^n$ has already been included. The split Gauss tests at $137$ and $73$, the place $5$, and all other finite data are kept. Enlarge the fixed full level if needed. Choose a cusp frame standard at $3$ for the original integral Gaussian lattice with basis $1,i$. Such a cusp exists on the chosen component. The local integral conjugating matrix may be taken in $\mathrm{SL}_2(\mathbf Z_3)$ by adjusting its determinant by a Gaussian unit, since the unramified quadratic norm surjects on $\mathbf Z_3^\times$. Its prescribed reduction at the finite level, together with the identity at the other prime-power divisors, lifts to $\mathrm{SL}_2(\mathbf Z)$. A cusp above the discriminant of the primitive family has $t(Q)=\pm1/\sqrt c\ne0,\infty$, as required for the fixed-cusp residue. The fine fiber supplies the compatible local labels. All assertions about the depth of Fourier modes use this frame.

There are fixed rational projections at $3$,
$$
           \omega_{\mathrm{frac}}=(1-e_U)\omega_{219},\qquad
           \omega_{\mathrm{int}}=e_U\omega_{219},
$$
with the following properties. At the chosen cusp, write $q=\exp(2\pi i z/w_Q)$, with width $w_Q$, so the local frequency of $q^n$ at $3$ is $y=n/w_Q$. The support of $\omega_{\rm frac}$ has $v_3(y)=-1$. The support of $\omega_{\rm int}$ has positive odd $v_3(y)$, and that of $\omega_{137}$ has nonnegative even $v_3(y)$. Zero coefficients at other places are allowed on all three sets. At the original marked center, for **every even positive** $n$, there are exact characteristic-zero identities
$$
 [X^n]J_{219}=\tfrac32[X^n]J(\omega_{\rm frac})
                =3[X^n]J(\omega_{\rm int}).                        \tag{1}
$$
Here $J(\omega)$ denotes the based primitive of the indicated differential. In particular one may insert the fractional-sector column with factor $3/2$ in the **same** $W_p$ of R28 and in the $219$ entries of [the four fixed germs](R14-four-fixed-germs-for-the-original-two-weight-determinant.md). These are equalities with the original numbers. The auxiliary projections require no separate Selmer interpretation.

## The actual nonsplit test at 3

The representation $\pi_{A,3}$ is spherical with trivial central character and Satake trace zero, since $3$ is inert in $I$ and $A$ has good reduction. On the $137$ row the local vector is spherical. On the $219$ row the toric character is $\chi_{219}\theta_5^{-1}$, using norm-pullback on the quadratic Dirichlet character. Its unit restriction at $3$ is the nontrivial quadratic character $\varepsilon$ of
$$
 {\cal T}=\mathbf F_9^\times/\mathbf F_3^\times .
$$
Indeed $\theta_5$ and the $73$ part are unramified at $3$, and the ramified quadratic unit character pulled back by norm sends a residue $u$ to $(N_{\mathbf F_9/\mathbf F_3}u/3)$. The inverse character on the specified test line is this same quadratic character. Every element of the nonsplit local torus is a unit times a central power of $3$; the central restrictions of both the representation and character are trivial.

Let $v^\circ$ be the spherical vector and $v_L=\pi(g_L)v^\circ$ the four neighboring lattice classes indexed by $L\in\mathbf P^1(\mathbf F_3)$. Choose $g_\infty=\mathrm{diag}(1,3)$ and $g_b=\left(\begin{smallmatrix}3&b\\0&1\end{smallmatrix}\right)$ for $b=0,1,-1$. The labels are the reduced lines $(1,0)$ and $(b,1)$. Since $a_3=0$, their sum is zero by the unramified Hecke action. Their span is the entire three-dimensional standard constituent of the four-point permutation module. Indeed $\mathrm{PGL}_2(\mathbf F_3)$ acts as $S_4$; the nonconstant summand is irreducible, and if that summand also died, all four nonzero translates would vanish. The torus ${\cal T}$ acts regularly on the four lines, with character values $+,+,-,-$ in this ordering: the class of a vector $(c,d)$ has norm $c^2+d^2\bmod3$. Hence up to its original nonzero scalar the required vector is
$$
 w=v_\infty+v_0-v_1-v_{-1}=2(v_\infty+v_0).                       \tag{2}
$$
To see uniqueness also for the *full* torus, in the unramified principal-series model the nonsplit torus is transitive on $B(\mathbf Q_3)\backslash\mathrm{GL}_2(\mathbf Q_3)=\mathbf P^1(\mathbf Q_3)$, with central stabilizer. Restriction of the induced model to this torus is the smooth regular representation modulo center for the given trivial central character. The character line has multiplicity one. This identifies (2) with the original tensor, not just another vector with the same residual sign.

Let $U$ be the group of three upper unipotent residue classes at 3 and $e_U$ their average. The neighbors are fixed by the principal congruence subgroup at 3; representatives may be lifted integrally with determinant one. On the Kirillov/Whittaker restriction they multiply by the conductor-zero additive character $\psi_3(yb)$, $b=0,1,-1$. With $W^\circ(1)=1$, the spherical restriction vanishes unless $v_3(y)$ is nonnegative even, by the Satake recurrence with trace zero. From (2) the restriction of $w$ is $2(W^\circ(y/3)+W^\circ(3y))$. Thus its only possible valuations are odd and $\ge-1$. On valuation $-1$, $e_U$ kills the vector's Whittaker values and $W^\circ(3y)=1$; on all $v_3(y)\ge0$ the average is the identity. This proves the asserted Fourier restrictions by the adelic Fourier expansion at the standard frame. The full level and hence the width can be enlarged compatibly so that $3\mid w_Q$.

## Recovery at the same original center

On the four-point module use the ordinary invariant inner product and put $w=(1,1,-1,-1)$. Then $e_Uw=(1,-1/3,-1/3,-1/3)$. The Gaussian unit $i$ at $3$ exchanges $\infty$ with $0$ and $1$ with $-1$. In the three-dimensional standard constituent its $+1$ eigenspace is exactly the line of $w$. It follows, with the same operator on the actual finite vectors, that
$$
 \frac{1+\pi(i_3)}2(1-e_U)w=\tfrac23w,\qquad
 \frac{1+\pi(i_3)}2e_U w=\tfrac13w .                                  \tag{3}
$$
For any vector in this three-dimensional space, tensored with the unchanged $219$ data away from 3, the action of $\pi(i_3)$ on the based primitive at the center is the substitution $X\mapsto-X$. In fact each away-from-3 tensor is a compact torus eigenvector, with the prescribed full torus line at 2. At $5$ the prescribed Kirillov function $\mu(y)|y|^{1/2}\mathbf 1_{\mathbf Z_5}(y)$ is an eigenvector under unit scaling; on $i$ its ratio coordinate is $-1$ and its scalar $\mu(-1)$ is the prescribed $\xi_5(i)^{-1}$. At $73$ the Gauss vector gives the compact-unit scalar $\chi_{73}(-1)=1$, at $2$ the full inverse torus-character line is used, and the spherical factors are unit-invariant. The product of their eigenvalues on the rational Gaussian element $i$ is one, since the global finite-order toric character is trivial at infinity and on the principal idele and the removed $3$-factor on $i$ is $+1$. Automorphy identifies translation by $i_f$ with the rational torus pullback at the square, exactly as for $1+i$ in the original comparison's section on the contracted map. Its multiplier on the Cayley coordinate is $i/\bar i=-1$ in either inverse convention, and the differential includes its Jacobian. The source $X=T/B$ is odd in $t$, so this action is also $t\mapsto-t$ on the marked germ. The identity of based primitives has no additive constant. In particular the minus eigenspace has odd primitives and even differential coefficients in $t$. Equations (3) now give (1). They also give the R14 fixed-germ assertion directly: $H,L$ are even and $D=t\,d/dt$ preserves parity, while the extracted differential indices $p,2p+1$ are odd.

For the stronger fixed-cusp interpretation take the exact Hasse multiplier $f_p=P_p(t^{-2})$ of [R20 supplement, (19)–(21)](../../Astra-ShaPair-94578025-20261204/results/R20-supplement-hasse-reconstruction-and-fixed-cusp-transfer.md) and let ${\cal R}(\omega)=\operatorname{Res}_O(f_p\omega)$ after good reduction. This definition makes sense on every one of the finite vectors. The multiplier is even, so ${\cal R}$ kills the minus eigenspace by parity of the differential coefficient. Therefore the original marked digit obeys
$$
        D_{219}={\cal R}(\omega_{219})
        =\tfrac32{\cal R}(\omega_{\rm frac})
        =3{\cal R}(\omega_{\rm int}).                              \tag{4}
$$
Only the original row uses R20's identification with its divided secondary. Equation (4) imposes no fourth-contact hypothesis on either projection.

Use the same fixed rational separator $s$ on the fine curve as in R20. It has its only pole at $Q$, is $1+O(t^3)$ at $O$, and vanishes to order at least $3e_x$ at the other points of $t=0$, where $e_x=\operatorname{ord}_x(t)$. The finite vectors here are holomorphic differentials everywhere. As $\operatorname{ord}_{t=0} f_p\ge-2p-2$, the residue theorem gives ${\cal R}(\omega)=-\operatorname{Res}_Q(s^p f_p\omega)$ for each projection as well. In the $q$-expansion $f_p$ has only modes of exponent in $w_Q\mathbf Z_{\ge0}$ since it is a level-one rational function regular at the cusp. Consequently its product with $\omega_{\rm frac}$ still has only $v_3(n/w_Q)=-1$, and its products with $\omega_{137},\omega_{\rm int}$ have only $v_3(n/w_Q)\ge0$. Convolution can change the parity of the latter nonnegative valuations. In R20's sum indexed by $j$, the mode is $n=jp$, with $p\ne3$. The part of the original $219$ sum with $v_3(j/w_Q)=-1$ therefore equals $2D_{219}/3$, and its part with $v_3(j/w_Q)\ge0$ equals $D_{219}/3$, including the global minus sign of that residue formula. The first set of indices is disjoint from the entire $137$ sum. No nonvanishing is inferred from disjoint support.

## Determinant-one deck verification

The fractional-sector recovery has an additional proof using four marked evaluations with no rational Gaussian pullback. The normal Klein four subgroup $V_4$ of $\mathrm{PSL}_2(\mathbf F_3)=A_4$ acts regularly on the four lines. The sign pattern of $w$ defines a nontrivial character $\epsilon$ on it: the two plus positions through the identity form an order-two subgroup. The projector $e_\epsilon$ has the same image line in the standard constituent, so $e_\epsilon(1-e_U)w=2w/3$. Individually lift its four elements in $\mathrm{SL}_2(\mathbf Z_3)$ and use the identity at every other finite place. Their actions preserve the chosen determinant component on the common full level; the projection identity uses only their actions on the $K(3)$-fixed vectors. Their deck transformations preserve the rational base parameter $t$. If $O_v$ is the transported mark in the pullback convention, this gives
$$
       D_{219}=\tfrac38\sum_{v\in V_4}\epsilon(v)
                        \operatorname{Res}_{O_v}(f_p\omega_{\rm frac}).
$$
The inverse convention permutes the same terms. One can replace these four residues by the single cusp $-\operatorname{Res}_Q(s_\epsilon^p f_p\omega_{\rm frac})$: prescribe the constant weights $3\epsilon(v)/8$ modulo $t^3$ at the indicated unramified marks, adding the weights at any coincident mark, and zeros of order at least $3e_x$ at the remaining fiber. A function with just a pole of sufficiently high fixed order at $Q$ and these finite jets exists by Riemann–Roch. The rational weights are fixed by residue Frobenius. This gives the same sector in (4) with a separator formed entirely within one connected component.


## A common cusp separating both unchanged original Gauss tests

The two split Gauss vectors give a second separation that applies to both *unmodified* differentials. At the same time as the standard choice at $3$, take a Weyl cusp frame at $137$ and at $73$, in the respective prescribed integral diagonalizations of their Gaussian split tori. This is possible on one determinant component. At a split prime the two eigenlines give a basis of the original integral lattice because $\mathcal O_I\otimes\mathbf Z_\ell=\mathbf Z_\ell\oplus\mathbf Z_\ell$ acts on it with two rank-one summands. Adjusting a basis vector by a unit gives determinant one; diagonal unit changes only rescale the Gauss vector by its unit character. The Weyl matrix has determinant one. Prescribe these matrices and the frame at $3$ modulo a sufficiently deep fixed tame level, and use $\mathrm{SL}_2(\mathbf Z)\twoheadrightarrow\mathrm{SL}_2(\mathbf Z/N)$ as above. In particular one may arrange $\ell^2\mid w_Q$ for $\ell=73,137$.

At $\ell=137$ or $73$, write $\chi=(\cdot/\ell)$, $w_0=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. In the active row R67's actual test is $w_\chi=\sum_{a=1}^{\ell-1}\chi(a)\pi(n(a/\ell))v^\circ$. For each integral unit representative $a$ the exact matrix identity
$$
 w_0 n(a/\ell)=n(-\ell/a)
 \begin{pmatrix}\ell/a&0\\0&a/\ell\end{pmatrix}
 \begin{pmatrix}1&0\\\ell/a&1\end{pmatrix}
$$
has final factor in $\mathrm{GL}_2(\mathbf Z_\ell)$. Thus with the conductor-zero Whittaker character, the translated test at frequency $y\in \mathbf Q_\ell^\times$ has value
$$
 W_{\pi(w_0)w_\chi}(\mathrm{diag}(y,1))
   =W^\circ(\mathrm{diag}(\ell^2y,1))
                  \sum_{a=1}^{\ell-1}\chi(a)\psi_\ell(-y\ell/a).
$$
Here the unramified spherical function is insensitive to the square unit $a^{-2}$ and the representation's central character is trivial. For $v_\ell(y)<-2$ its spherical factor is zero. For $v_\ell(y)\ge-1$ the character sum is $\sum\chi=0$. At $v_\ell(y)=-2$, inversion permutes the units and preserves the quadratic character, so the value is a nonzero fixed quadratic Gauss constant times $\chi(\overline{\ell^2y})$. Changes of the standard unit in the diagonal coordinates or of the fixed additive character affect only that constant. At the same prime the other row is spherical, and the integral Weyl matrix preserves its spherical vector.

In this cusp frame *all* Fourier modes of the two original forms, before any $3$-projection, satisfy the following local conditions at the split primes:
$$
 \begin{array}{c|cc}
      &v_{137}(n/w_Q)&v_{73}(n/w_Q)\\ \hline
 \omega_{137}&-2&\ge0\\
 \omega_{219}&\ge0&-2 .
 \end{array}
$$
A level-one multiplier $f_p=P_p(t^{-2})$ at $Q$ adds integral frequencies. Each of these two rows of conditions is preserved by such addition. Moreover when $v_\ell(y)=-2$, the residue of $\ell^2(y-k)$ equals the residue of $\ell^2y$ even modulo $\ell^2$ for every integer $k$. Hence each weighted coefficient at $n=jp$ in the first-row cusp formula (20) of the Hasse supplement has the *same* local Gauss constant times $\chi(\overline{\ell^2jp/w_Q})$ on every contributing summand. The constant and the factor $\chi(p)\chi(\overline{\ell^2j/w_Q})$ may be removed from that individual convolution in the usual product of Whittaker factors. The support condition at the other split prime and all factors there stay in the sum. The two original marked readings are consequently computed by entirely disjoint sets of $j$ at this fixed cusp, and can additionally use (4) to restrict $219$ to exact $3$-denominator. This establishes the local contributions and the separation of the full sums. It does not give nonvanishing for infinitely many $p$.

## Registered source versions and scope

The actual source, fixed tame tensor and marked Ramanujan normalization are also spelled out in [#52 R40](../../Astra-ShaPair-94578025-20261204/results/R40-the-original-divided-ramanujan-value-and-exact-hecke-propagation.md), commit `21d69d28c51c81408263c5bcf7d4f95a2afb00d2`. The fixed-cusp residue is #52 R20 supplement, `a4e4e66999d21d0674e979f0dbad5a11340d0708`, and the unchanged original determinant is #52 R28, `e8fd78dfa270c68b10a3340138f45b57851714cb`. Our [R14](R14-four-fixed-germs-for-the-original-two-weight-determinant.md), `8df5c52097567b4ae8993963f03f23c291e0099d`, gives its threshold-precision fixed germs. No implication from disjoint Fourier support to nonzero marked sums is used: all the fixed separator coefficients and the full prime-dependent level-one multiplier remain in the original sums.
