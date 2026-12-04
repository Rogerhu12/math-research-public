# R28 supplement — The antidiagonal trace to the full old level

**Status: proved, intermediate result.** This gives the complete trace of the two original tests on the antidiagonal and removes the moving-level projection from that comparison. It does not prove the required fourth coefficient nonzero.

Keep the two independent original R28 labels until restricting $\gamma_a=\gamma^{-1}$, $\gamma_b=\gamma$ on the cyclic $p$-primary ratio group at a strong $Q$. On this line $\nu=1$, $r=r_m$ has no horizontal character, and $s=s_0\gamma$. The determinant twists are trivial. At each original CM axis $J_a,J_b\bmod p$ start in degree at least two. Thus substituting $s_a=s_b^{-1}$ in $(J_a^\#)^*\boxtimes J_b^\#$ retains its mixed $(2,2)$ coefficient as the first possible univariate coefficient, of degree four. Each inversion acts on the degree-two term with sign $+1$. The R28 logarithmic reference factors remain when using raw full moments.

For this line choose the **unmodified spherical newform** of $r_m$ at $Q$, not one of its $Q$-old roots. In the reference Rankin functional only its normalized Whittaker value on $\mathrm{diag}(O^\times,1)$ is used. The value is still $1/[Q(Q+1)]$. The original local factor is $(H^{-2}-1)/(Q-1)^2$ for $\gamma\ne1$; both original characters are then nontrivial. Thus the same conversion from the two raw periods to the reference integral is $Q(Q+1)(H^{-2}-1)$, up to the identical outside and archimedean conversions already specified in R28. Here $H=\mu(Q)Q^{-1/2}$ for the chosen normalized inducing character of $\pi_{A,Q}$ and $H^2\equiv -1\bmod p$. Because the opposite lower binary lines have reciprocal characters at $Q$, the level-$Q^2$ product has trivial diamond. Its Petersson pairing with the dominant spherical form uses the **full** normalized trace from $K_0(Q^2)$ to $K=\mathrm{GL}_2(\mathbf Z_Q)$. Its index $Q(Q+1)$ is a $p$-unit. After this transfer the required projection is genuinely on the fixed old level. The third exceptional axis of the one-sided $U_Q$-old-root comparison has disappeared. The trivial character on the present one-variable line is still exceptional for the original signed annulus integral; for two independent integral comparisons a one-variable norm does not affect the fourth coefficient for $p\ge7$.

The target is the primitive fixed-level $r_m$, together with the finite old-vector coordinate maps inherited from the actual tests. After this full trace, the ordinary module is at a fixed tame level. The primitive $p$-regular weight-one point has étale weight map on the chosen inert-real-multiplication branch, and the fixed old-vector minors are the ones treated in the uniform-normalization supplement. Consequently their inverse losses near the center are bounded independently of $Q$. Other fixed-level packets can be separated with a fixed finite Hecke relation and its fixed denominator. No assertion about classicality of every generalized ordinary weight-one form is needed for this step. Replacing the common-$Q$ norm by the primitive norm only restores the explicit $Q$-Euler factors; they are units on the strong family: at either split prime over $Q$, the relevant $r_m^2$ value reduces to $-1$, and each restored norm Euler factor reduces to $2$. This is the same primitive normalization as in the absolute-norm supplement. Both logarithmic reference augmentations and any fixed study-prime losses remain in the original moment comparison.

## The trace kernel

Take two holomorphic Fourier slots with the same additive character $\psi_Q$, conductor $O=\mathbf Z_Q$, and write $e(u)=\psi_Q(u/Q)$. Put $a(y)=\mathrm{diag}(y,1)$. On the $A$-slot use the actual reference

$$
 g_i=a(Q^{-i}),\qquad v_i=H^i\pi(g_i)f^\circ,\qquad
 f^{\mathrm{ref}}=(v_2-H^2v_1)/(1-H^2).
$$

The right cosets $K/K_0(Q^2)$ correspond to their first projective columns modulo $Q^2$. They are the $Q$ narrow representatives $\alpha_t=\left(\begin{smallmatrix}1&0\\Qt&1\end{smallmatrix}\right)$, $t\bmod Q$, and the $Q^2$ wide representatives $k_z=n(z)w$, $z\bmod Q^2$, $w=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The lower form $s_0\gamma$ has two normalized split unit characters $(\epsilon,\epsilon^{-1})=(\gamma,\gamma^{-1})$ in this ordering. Its central character at the split place is 1.

For integer $A,B>0$, $Q\nmid AB$, the narrow computation gives $W_{f^{\rm ref}}(a(A)\alpha_0)=0$ and

$$
 W_{f^{\rm ref}}(a(A)\alpha_t)=\frac{H^2}{1-H^2}e(A/t) \quad(t\ne0).
$$

Indeed $g_1^{-1}\alpha_tg_1\in K$, and $Q\alpha_tg_2=n(1/(Qt))\left(\begin{smallmatrix}0&-1/t\\t&Q\end{smallmatrix}\right)$ for $t\ne0$, with the last matrix in $K$; the negative-valuation spherical Whittaker coefficients vanish.

Use the split-plane Schwartz test
$\Phi(u,v)={\bf1}_{O^\times}(u){\bf1}_{O^\times}(v)\epsilon^{-1}(u)\epsilon(v)$.
Its norm-one Whittaker function on $a(y)$ is ${\bf1}_{O^\times}(y)$, by integrating on $x_1x_2=y$ against the full inducing characters. This uniquely specifies the required fully $Q$-depleted Kirillov vector. In the split Weil representation for $q(u,v)=uv$, Fourier conjugation of $n(-c)$ gives

$$
 (\omega(\alpha_t)\Phi)(x,y)=|c|^{-1}\int_{F^2}
          \psi_Q((u-x)(v-y)/c)\,\Phi(u,v)\,du\,dv,\qquad c=Qt .
$$

Both additive unit balls have mass one. If $xy=B$ is a unit and $v_Q(x)<0$, then integration over each fixed residue class of the unit $v$ is zero because the additive conductor is at least two; if $v_Q(y)<0$ use the $u$ integral instead. Thus $x,y$ must both be units. Set $u=xU,\ v=yV$; the inducing characters on the torus cancel their factors in $\Phi$. Integration over $x\in O^\times$ contributes one. The remaining sum is

$$
 W_s(a(B)\alpha_t)=Q^{-1}\!\!\sum_{U,V\in\mathbf F_Q^\times}
       \epsilon^{-1}(U)\epsilon(V)e(B(U-1)(V-1)/t),\qquad t\ne0 .
$$

Sum the product of the two Whittakers over $t$. The additive sum over $t\ne0$ is $Q{\bf1}_{c'=0}-1$ with $c'=A+B(U-1)(V-1)$. The constant term drops since $\epsilon\ne1$. Dividing by the full index and multiplying by the raw conversion above gives the narrow kernel **with coefficient one**

$$
 {\cal H}_Q(-A/B;\epsilon)=
 \sum_{\substack{U,V\in\mathbf F_Q^\times\$U-1)(V-1)=-A/B}}
                  \epsilon^{-1}(U)\epsilon(V).                    \tag{1}
$$

For all $0<n<Q$, the narrow cusps contributing to index $n$ have integer Fourier exponents $A,B>0$, $A+B=n$. Indeed $\alpha_t n(x)\alpha_t^{-1}$ has lower-left entry $-Q^2t^2x$ for $x\in O$, with diagonal entries congruent to one modulo $Q$. Thus the width is one, including the primitive tame characters.

At the wide cusp the split Fourier transform is especially simple. For $\epsilon\ne1$ both one-variable transforms are supported in valuation $-1$; their finite Gauss sum product is $Q$, since the character has odd order and the two characters are reciprocal. In the polar coordinates of the transform one obtains

$$
 \widehat\Phi(x,y)=Q^{-1}\epsilon(Qy)\epsilon^{-1}(Qx)
                       {\bf1}_{v_Q(x)=v_Q(y)=-1}.
$$

The choice of both signs for the Fourier transform leaves this unchanged. The norm-one Whittaker factor $|B'/Q^2|_Q^{1/2}=Q$ for $Q\nmid B'$ cancels the $Q^{-1}$; the two full inducing characters at $Q^{-1}$ multiply to one. Hence

$$
 W_s(a(B'/Q^2)w)={\bf1}_{Q\nmid B'}
$$

for integers $B'>0$. On the $A$-slot $wg_i=Q^{-i}a(Q^i)w$. If $Q\nmid A'$, only $v_2$ can contribute at $a(A'/Q^2)w$, giving $H^2/(1-H^2)$. Thus the terms for total **integer** index $n$ are exactly $A'+B'=nQ^2,\ Q\nmid A'B'$. In the product the two phases from $n(z)$ multiply to $\psi_Q(nz)=1$, and all $Q^2$ wide cosets give the same number. The classical coefficient at rational exponent $A'/Q^2$, compared with that at $A'$, has the archimedean factor $Q^{-2}$ for the $A$-slot; the weight-one slot has $Q^{-1}$. This follows directly from the classical Whittaker $y^{k_i/2}e^{-2\pi y}$, with $y$ scaled by $Q^{-2}$. The homogeneous degree $j=m-1$ derivative polynomial contributes $Q^{-2j}$. Thus the combined archimedean scale is $Q^{-k}$, $k=2m+1$.

At the old finite places $Q^{-2}$ is a unit. Replacing indices $A'/Q^2,B'/Q^2$ by $A',B'$ replaces the respective outside vectors by their actual right translates by $a(Q^{-2})$ there. These translations are retained. On any given list of fixed smooth tests their dependence at the old places is through a fixed congruence class of $Q$; one may keep this congruence class throughout a subfamily. At every good spherical place other than $Q$ this additional matrix belongs to $K_\ell$. The horizontal Hecke-character values on Gaussian ideals at the outside places are still part of the coefficients of these translated theta forms.

Combining the full trace, the raw local conversion, and the $Q^2$ identical wide cosets gives the following exact coefficient for $n<Q$, in the chosen original orientations:

$$
 \sum_{A+B=n}{\cal H}_Q(-A/B;\epsilon)\,
       f_A[A]\,s_\gamma[B]\,{\cal B}_j(A,B)
 + Q^{\,2-k}
 \sum_{\substack{A'+B'=nQ^2\\Q\nmid A'B'}}
       f_A^{(Q)}[A']\,s_\gamma^{(Q)}[B']\,{\cal B}_j(A',B').      \tag{2}
$$

Here the square brackets are the coefficients of the specified outside tests with unit-index local Whittaker at $Q$; the superscript denotes precisely the old-place change above. For the classical holomorphic test ${\cal B}_j$ is the Rankin–Cohen polynomial divided by $\binom{2j+1}{j}$. For the equivalent ordinary product of the previous supplement it is $B^j$, with the corresponding application of the ordinary projector. At the central unit mass it becomes $B^{-1}$ on $p$-unit indices and zero otherwise. The limiting wide multiplier at fixed $p$ is $Q$ on the central weight disk. Equation (2) is linear in the authentic finite sum of old test tensors: use it for each summand before adding them, retaining both its coefficients and its old determinant classes.

## Fixed-index Frobenius and the varying definite norms

For $A+B=n<Q$ fixed before choosing $Q$, (1) is the two-character trace on the line with the four points $0,1,1+A/B,\infty$ removed. Its Kummer cover of exponent $p^M\mid Q-1$ is

$$
                 (X^{p^M}-1)(Y^{p^M}-1)=-A/B .
$$

For a fixed $p,M,A,B$, the counts on each pair of multiplicative cosets can be read by using deck-twisted Frobenius on the compactly supported cohomology of the four-point open cover over $\mathbf Q(\mu_{p^M})$. Restoring any removed boundary fibers must use their actual inertia, or one can use the open cohomology throughout. To divide the point counts by the degree $p^{2M}$, prescribe cohomological precision higher by $2M$. This reduces each *fixed* narrow index to finite Galois data together with the fixed original Gaussian ideal markers. It does not specify the actual joint monodromy or produce nonvanishing.

There is also an exact two-dimensional character description of the same narrow kernel. Write $z=-A/B$ and put $t=V/U$. For every $t\in\mathbf F_Q^\times$, the allowed $U$'s are the roots of

$$
 tU^2-(t+1)U+(1-z)=0.
$$

As $z\ne0,1$, no forbidden zero coordinate is a root. The weight is $\epsilon(t)$. If $\ell_Q$ is the quadratic residue character, the constant root count sums to zero for $\epsilon\ne1$, and hence

$$
 {\cal H}_Q(z;\epsilon)=
 \sum_{t\in\mathbf F_Q^\times}
   \epsilon(t)\ell_Q\!\left(t^2+(4z-2)t+1\right).                 \tag{3}
$$

The quadratic is reciprocal. Substitution $t\mapsto t^{-1}$ proves the exact symmetry
${\cal H}_Q(z;\epsilon)={\cal H}_Q(z;\epsilon^{-1})$.
Thus its odd jets in a logarithmic augmentation coordinate vanish whenever that coordinate is defined to the indicated truncated precision; this does not assert that every odd binomial coefficient vanishes. For a faithful order-$p$ character and $\varpi=\zeta_p-1$, reduction modulo $\varpi$ gives $-2$: the sum of a nonsingular monic quadratic residue symbol over the whole affine line is $-1$, and removing $t=0$ removes one more. To verify the former elementary identity, completing the square reduces it to $\sum_x\ell_Q(x^2-c)=-1$ for $c\ne0$; the equation $y^2=x^2-c$ has $Q-1$ solutions by $(x-y)(x+y)=c$.

For $n_0=p^M$, the alternative cover

$$
 Y^2=X^{2n_0}+(4z-2)X^{n_0}+1
$$

is smooth of genus $n_0-1$ at the primes under discussion. The nontrivial characters of $X\mapsto\zeta_{n_0}X$ each occur once on holomorphic differentials $X^j\,dX/Y$, $0\le j\le n_0-2$, and therefore have two-dimensional first cohomology. Characterwise point counting gives $-{\cal H}_Q$ as its Frobenius trace, with either inverse convention by the preceding symmetry. This describes a fixed-index source for the narrow term. It neither supplies a monodromy/nonvanishing theorem for its fourth jet nor controls the wide term or the prescribed old projection.

The norms in the wide sum require a further distinction. A finite translate of a binary CM theta need not have the unshifted positive Fourier support $N_I(\alpha)$. A determinant component can instead have support $c_iN_I(\alpha)$ for a fixed positive rational $c_i$. In the lattice theta realization $c_i$ is characterized modulo norms by the local determinant coset; decompose the old finite tests if necessary. One may obtain this directly by using the global binary Weil representation on its norm-similitude subgroup and inducing to $\mathrm{GL}_2$; the contributing determinant cosets give the fixed scaled binary quadratic spaces. Equivalently, the theta coefficients are sums over vectors of each of these spaces against fixed local Schwartz functions. Thus the pertinent positive form is $c_1N_I(\alpha)+c_2N_I(\beta)$; the original Hecke characters and finite Schwartz factors are kept on their own slots. The unrestricted integer norm identity with $c_1=c_2=1$ would only describe the Hamilton case.

On a fixed pair of norm classes the entire direct-product theta, including its Rankin–Cohen projection, is a theta on the positive quaternary space $c_1N\oplus c_2N$. Local translations, the two indicated traces, and the degree-$j$ raising operators act inside the Weil representation on this same space. Its norm quaternion is $B=(-1,-c_2/c_1)$, up to the harmless global similitude $c_1$. A cuspidal form having a nonzero Petersson pairing against such a theta must have nonzero theta lift to $\mathrm{GSO}(B)$. Indeed this pairing against a fixed point of the orthogonal group equals evaluation there of the theta lift in the opposite direction; one may average over the two initial CM idele class tori and apply this statement to each tensor. The Shimizu/Jacquet–Langlands theorem gives the necessary discrete-series condition at every finite ramified place of $B$.

For the present positive-weight $r_m$, the dyadic induction is principal series: $r_m^2=\rho^{-4m}\eta'$ is trivial on all $I_2^\times$. Its finite unit part is trivial for $4\mid m$, and its value on $1+i$ is 1 as in the absolute-norm supplement. Since $r_m^c=r_m^{-1}$, the local character is conjugation-invariant. At $5,73,137,p,Q$ the extension $I/\mathbf Q$ splits, and elsewhere away from $2,3$ the local representation is principal series or spherical. At $3$, $I/\mathbf Q$ is inert and $r_m^2=\rho^{-4m}\eta'$ is ramified; consequently $r_m\ne r_m^c$ and its induction at $3$ is supercuspidal. The chosen unramified horizontal character occurs only at split places and cannot change these ramification statements. The discrete archimedean component is present for every $m>0$ considered here. This is a positive-weight Jacquet–Langlands test. The central weight-one ordinary expression is its coefficientwise Hecke limit as in the uniform supplement; no classical transfer of the weight-one limit of discrete series to a definite real quaternion group is assumed. The only **positive definite** norm quaternion whose contributions survive the $r_m$-projection is therefore the quaternion algebra of discriminant $3$, ramified at $3,\infty$. In particular the ordinary Hamilton discriminant-$2$ part cannot supply a nonzero marked coefficient. A presentation of the surviving algebra is $(-1,-3)$. Any use of $N\alpha+3N\beta$ after a fixed change of coordinates must carry the two original local Schwartz tests and the two scalar factors along with that change. This screening applies to each complete automorphic theta contribution, not to an isolated unprojected numeric summand of (2).

At the new split prime the quaternion matrices of norm $nQ^2$ with both required binary norm components units reduce to nonzero rank-one matrices. In Gaussian coordinates their off-diagonal entries are fixed unit multiples of $\beta,\bar\beta$ on the two split axes at $Q$. Along the antidiagonal the remaining horizontal weight is a character of their ratio, up to the retained fixed marks. For a rank-one matrix $c x y^t$ with these two entries nonzero, this ratio is, up to the displayed fixed units, $(x_1/x_2)/(y_1/y_2)$. The factor $c$ cancels. In a nonbacktracking product corresponding to a primitive norm-$Q^2$ path, its image is the first image line and its row line the last row line. This keeps both external projective flags. Their two characters do not in general cancel. The specified fixed-level Petersson functional, after the retained old-vector coordinate maps, is a matrix coefficient with prescribed initial and final vectors. It is not the operator trace of a conjugated path operator.

Even at $Q$, simultaneous conjugation by $d=\mathrm{diag}(u,v)$, $u,v\in O_Q^\times$, changes $X_{12}/X_{21}$ by $(u/v)^2$. The marked antidiagonal weight on this open orbit thus changes by $\gamma(u/v)^2$ or its inverse, depending on the global orientation. For nontrivial odd-order $\gamma$ this is a nontrivial character. Averaging the marked kernel under this diagonal subgroup with the endpoints otherwise fixed annihilates it. In a global formula an additional contragredient marking would have to be exhibited explicitly to compensate for that action. The previously performed Weil trace acts on the two modular-form inputs and does not supply such a conjugation invariance.

In particular (2) has removed the unrestricted $Q$-new Hecke projector entirely on this antidiagonal. Its wide term still depends on $Q$-varying definite representations and their true endpoint flags. The fixed-index argument for the narrow term alone does not control the complete fourth coefficient or either usual Tate–Shafarevich group.

Primary references: [BDP, §4.4–4.5, Shimizu and binary Whittaker formulas](https://www.math.mcgill.ca/darmon/pub/Articles/Research/51.BDP1/paper.pdf); [Cai–Fan–Jiang, §§2–3](https://arxiv.org/pdf/2310.02801). For the vanishing of a quaternionic theta lift in the absence of a Jacquet–Langlands transfer, see [Prasanna, *Periods and special values of L-functions* (AWS 2011), §5, Theorem 5.1](https://swc-math.github.io/aws/2011/2011PrasannaNotesProject.pdf). The fixed old forms, $p$-moment normalization and their fixed ordinary projector are as in R28 and its uniform supplement.


Related exact inputs: [R28 original marked pullback](R28-the-two-original-marked-periods-in-one-shimizu-pullback.md), [split local comparison](R28-supplement-the-exact-split-raw-and-reference-period.md), [primitive norm](R28-supplement-the-dominant-petersson-norm-on-the-full-finite-ray.md), and [uniform ordinary normalization](R28-supplement-uniform-ordinary-normalization-near-the-central-weight.md).
