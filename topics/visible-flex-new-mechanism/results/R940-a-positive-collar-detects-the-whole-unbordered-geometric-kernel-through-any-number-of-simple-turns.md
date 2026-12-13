# A positive collar detects the whole unbordered geometric kernel through any number of simple turns

**Proved.** In the smooth geometric setups of the [large planar sphere](./R940-a-four-row-kernel-test-for-a-large-closed-background.md), [interchanging waist](./R940-an-exact-closed-sphere-reduction-with-no-planar-waist.md) or [separated chain](./R940-any-finite-number-of-separated-saddle-annuli-on-one-hemisphere.md), keep the hypotheses for the *unbordered* order-zero Fredholm result. Use an ordinary smooth positive pole. Do not append the metric controls, optical means, pole conditions or gauge. We work on the full signed half-turn space with the designated exchange of hemispheres.

1. The unforced geometric kernel $U$ is finite dimensional and smooth. A homogeneous element is determined by the restriction of its physical second form variation to **any open band** in the terminal positive part. The band can be arbitrarily small.
2. Write $k=\dim U$. There exist $k$ smooth metric inputs compactly supported in any such fixed open band before the terminal disk, with reflected copies, whose classes form a basis of the cokernel. Here and below the band is in the fixed sector of the assignment. For a mirror background use a mirror-invariant band, and the inputs may have definite mirror parities.
3. Consequently the unbordered geometric problem can always be made invertible by $k$ such inputs and $k$ scalar observations of the physical second form on another disjoint open band of the same positive end. This last assertion precedes the extra conditions needed for the material assignment and for fixing the pole.

The turn argument below includes continuation **into** an elliptic part from zero hyperbolic data. It does not assume analytic extension of the embedding.

## Regularity without an invertible starting system

The space $U$ is finite dimensional by the cited index-zero results. We first check smoothness even if no physical controls are yet known. Let $\mathcal A$ denote the order-zero integral operator, $T_v$ angular translation on its unknowns and outputs. As in the conjugated inverse argument of the large planar sphere, $\mathcal A(v)=T_v\mathcal A T_{-v}$ is smooth in operator norm. Only the operator is needed at this point. The Airy multipliers commute with translations, coefficient products become translated products, and the algebraic inversion and terminal map have the norm differentiability proved there. Cut reflections in the separated chain pair identical angles, and the quarter translation parity at the interchanging seam commutes with $T_v$.

Choose $k$ bounded scalar coordinates $C$ on the unknowns separating $U$, using finitely many angular modes. This is possible since such coordinates separate the points of the space and $U$ is finite dimensional. Choose any bounded projection $\Pi$ onto the closed range of $\mathcal A$. The map
$$
                    x\longmapsto (\Pi\mathcal A(v)x,Cx)
$$
to that range times $\mathbb R^k$ is invertible at zero and hence smoothly invertible for small $v$. For $u\in U$ the right side corresponding to $T_v u$ is $(0,CT_vu)$, smooth because only finitely many angular modes enter it. Thus $T_vu$ is smooth in order zero. This gives all angular orders by the absolute Fourier norms, first on finite truncations. The same proof gives regularity for a solution with smooth right side, by using $\Pi T_v$ on that right side in the first component. In particular fixed smooth geometric inputs have this property by the forcing estimates. The first-order equations give the remaining transverse regularity by differentiation, with the prescribed trace matching. The ordinary disk return supplies the physical regular fields inside. An element with zero strip and disk fields is zero by the integral equivalence, which also reconstructs all auxiliary traces.

At the terminal curve the one projected mismatch is actually zero. The linearized period argument of the large sphere applies with the pole free and without the optical and gauge rows. Indeed the planar symmetry or the interchanging symmetry bounds the first translation period by the first rotation period, whereas a mixed discrepancy proportional to the area density has zero first rotation period and a nonzero multiple of the area vector as first translation period. The disk is regular. The same holds for a solution with direct metric inputs in the stated band. Hence the variations integrate to genuine infinitesimal displacements on the sphere, by differentiating the frame and position equations on simply connected patches and using the full matching. This uses the geometric differential in physical coordinates. The computational assignment used to obtain the nonlinear estimates is not needed to develop linearized fundamental forms.

## Crossing a simple turn

On an open positive part, a homogeneous variation of the second form satisfies the elliptic Codazzi system with constant-metric linearized Gauss equation. The complex scalar argument of the [finite-order polar result](./R940-every-vanishing-order-of-a-regular-polar-stress-has-an-explicit-high-frequency-column.md) gives continuation from any open subset there. In a turn chart the homogeneous system in the [signed variables](./R940-the-large-coefficient-Airy-system-has-only-a-finite-obstruction-off-one-shifted-arithmetic-set.md) takes the form
$$
       p_t=q_z+O(p,q),\qquad
       q_t=(E-t)p_z+I q_z+O(p,q).                                      \tag{1}
$$
The lower terms here are bounded smooth linear combinations. The coefficients $E,I$ vanish to the left and are smooth with at least cubic vanishing on the right, as in the [positive strip proof](./R940-the-positive-strip-can-have-arbitrary-elliptic-coefficients.md). If the field vanishes on one whole side, it is flat at the turn by smoothness. We prove uniqueness on the opposite side.

For $t<0$ use $s=-t$ and energy
$$
                   \mathcal E(s)=\int(s p^2+q^2)\,dz.
$$
The principal terms cancel by periodic integration. The derivative of the weight and the lower terms give $|\mathcal E'|\le C\mathcal E/s$ near zero. Integrating from $s_0$ to $s>s_0$ costs at most $(s/s_0)^C$ and flatness sends the bound to zero as $s_0\downarrow0$. Ordinary energy uniqueness continues through any closed strictly negative substrip.

For $t>0$ put
$$
 \lambda=I/2+i\sqrt{t-E-I^2/4},\qquad
 w=(\lambda-I)p+q,\qquad y=2t^{3/2}/3 .
$$
The row $(\lambda-I,1)$ is a left eigenvector of the principal matrix in (1). For real fields $|p|\le C|w|/\sqrt t$ and $|q|\le C|w|$. Differentiating this row costs at most $C/\sqrt t$ in $t$ and a bounded amount in $z$. Thus
$$
       |D w|\le C|w|/y,\qquad
       D=\partial_y-(a+i b)\partial_z,\qquad
       a+i b=\lambda/\sqrt t .                                         \tag{2}
$$
On a sufficiently small positive cylinder $a,b$ and their first derivatives are bounded, $b$ bounded away from zero, and their mixed $y,z$ and second $z$ derivatives are bounded. Indeed $I/\sqrt t=O(t^{5/2})$, and the expression under the normalized square root is $1+O(t^2)$ with differentiated estimates. The complex combination is flat at $y=0$.

Here is a weighted estimate that only uses the displayed coefficient bounds. On compactly supported smooth functions in $0<y<r$, periodic in $z$, set
$$
 A=\partial_y-a\partial_z-a_z/2,\qquad B=-i(b\partial_z+b_z/2).
$$
Then $A$ is skew-adjoint and $B$ self-adjoint for integration by parts, and $D=A+B+O(1)$. For $M\ge1$ put $H=B+M/y$. Squaring gives
$$
 \|(A+H)u\|_2^2=
 \|Au\|_2^2+\|Hu\|_2^2+M\|u/y\|_2^2+
                           \langle [B,A]u,u\rangle .
$$
The commutator contains at most one $z$ derivative and no $y$ derivative on the input. Its quadratic form is bounded in absolute value by $C\|u\|_2(\|u_z\|_2+\|u\|_2)$. Since $b$ is bounded away from zero,
$$
       \|u_z\|_2\le C(\|Hu\|_2+M\|u/y\|_2+\|u\|_2).
$$
Absorb half of $\|Hu\|_2^2$ and use $\|u\|_2\le r\|u/y\|_2$. The remaining cost is at most $C(r^2+rM)\|u/y\|_2^2$. For fixed sufficiently small $r$ this and the bounded zeroth-order difference in $D$ give
$$
               \sqrt M \|u/y\|_2\le C\|y^{-M}D(y^M u)\|_2 .           \tag{3}
$$
Apply to $u=y^{-M}\chi w$ with $\chi=1$ up to $r/2$ and zero near $r$. A lower cutoff can first be included and then removed by flatness for each fixed $M$. Absorb (2) by taking $M$ large. We obtain a bound for $\|y^{-M-1}w\|_{y<r/2}$ by a fixed constant times $(r/2)^{-M}$ from the upper cutoff. Restricting to $y<r/4$ and sending $M$ to infinity proves vanishing there. Real and imaginary parts of any complex solution of the real system may be treated separately. This completes continuation through the turn in both directions.

Consequently a field zero on the indicated open band vanishes throughout that positive part and through all preceding strips to the waist. At the regular artificial cuts this uses only the prescribed change of chart and full matching. Hence restriction on $U$ is injective.

## Constructing the control and observation spaces

For a real basis $L_1,\ldots,L_k$ of physical homogeneous variations use the contravariant stresses
$$
                       S_j=\operatorname{cof}_g L_j .
$$
Codazzi gives zero divergence and linearized Gauss gives $S_j:B_{\rm phys}=0$, where $B_{\rm phys}$ is the background second form. Therefore every actual infinitesimal displacement with full metric strain $h$ gives
$$
                           \int_M S_j:h\,dA_g=0                         \tag{4}
$$
by integration by parts on the closed sphere. By the restriction result the $S_j$ are linearly independent on the selected open band, in the sense that no constant combination vanishes as a section there. Thus smooth compactly supported tensors $J_i$ can be chosen with invertible pairing matrix in (4). For example use the lowered tensors times a bump positive on an open subband, averaging over the required symmetries with reflected copies. The fields have the corresponding symmetries already. One can choose bases by parity and use an invariant bump, or approximate by smooth tensors of the required parity on the same band. The stress pairing uses the chosen exchange and half turn only, allowing both signs under the meridian mirror.

If the geometric forcing of a combination of these $J_i$ were in the range of the unbordered operator, its solution would be regular by the first step and would give the infinitesimal displacement used in (4). The invertible matrix forces all coefficients to vanish. Thus the $k$ classes in the order-zero cokernel are independent and they span by index zero. Similarly choose $k$ smooth linear integral observations on a second open band with invertible restriction to $U$. The same Gram construction works on the second forms themselves. In the homogeneous bordered problem (4) first forces all control coefficients to zero and the observations then force the remaining element of $U$ to vanish. The square border has index zero and hence a bounded inverse. These observations can be placed on the waist side of all the controls, which will allow the exterior observation argument on the pole side.
