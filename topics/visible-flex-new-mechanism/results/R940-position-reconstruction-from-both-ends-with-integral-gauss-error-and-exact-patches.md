# A closed position with exact moving patches and integral error bounds

**Proved.** For the [two-ended Codazzi construction](./R940-two-moments-join-the-exact-moving-belt-to-moving-positive-pole-disks-with-codazzi-exact-everywhere.md) there is a direct map to actual $C^2$ positions of the entire material sphere. It keeps the two exact pole caps and the exact belt including its spatial placement, and has all three mirrors. The estimate below uses radial integrals, including versions that retain cancellation in the Gauss residual. There is no smallness hypothesis to define the map. A bound below 1 for the relative Gram error guarantees immersion. Reach and injectivity need separate checks on the actual positions.

## Transport from both ends

Write $U=(T,Q,n)\in SO(3)$ and use the frame matrices $A,B$ from the [radial system](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md) with $b=1$. Explicitly
$$
 A=\begin{pmatrix}0&0&h\\0&0&l\\-h&-l&0\end{pmatrix},
 \qquad B=\begin{pmatrix}0&p&ak\\-p&0&ah\\-ak&-ah&0\end{pmatrix}.
$$
On $r_0\le r\le r_1$ independently solve $U_r=UA,\ Z_r=Q$ at each $s$, starting with the true belt frame and position at $r_0$ (superscript $-$) or the true cap at $r_1$ (superscript $+$). Allow one constant vertical translation of the latter at each time. In either solution, put
$$
 [w]_\times=(U_s-UB)U^t,\qquad v=Z_s-aT ,
$$
where $[w]_\times z=w\times z$. Skew symmetry is automatic. Differentiation gives
$$
 ([w]_\times)_r=U(A_s-B_r+BA-AB)U^t,\qquad
         w_r=aE n,\qquad v_r=w\times Q .                 \tag{1}
$$
Indeed the entries 13 and 23 in parentheses vanish by the two Codazzi equations and entry 12 is $-p_r-a(kl-h^2)=-aE$. Also $Q_s=pT-ahn+w\times Q$. The initial $w,v$ are zero in each case. Thus $w^\pm,v^\pm$ are given by two successive signed integrals in $r$, starting from the corresponding end and using that end's own transported frame.

Write $I_\pm(r),J_\pm(r)$ for bounds uniform in $s$ for $|w^\pm|,|v^\pm|$. For example take the integral of $\sup_s a|E|$ over the interval between $r$ and the respective starting circle for $I_\pm$, followed by integration of $I_\pm$ over that interval for $J_\pm$. One may instead bound the vector integrals (1) directly.

## Fixing the placement without a loss near either pole

Both transports are equivariant under horizontal coordinate sign changes. This follows by uniqueness with $h$ odd under each reflected longitude and $k,l$ even. In particular on $s=0$ both $T$'s equal $e_2$, since each is a continuous unit vector normal to the mirror there, with that sign at its starting end. At $s=L=\pi C/2$ both are $-e_1$ by the same argument. To see the starting signs on the cap directly, use $Z'(x)>0$ and the positive factor multiplying the $y$ derivative at $y=0$ in its parametrization.

At any fixed $r$, $R=U^-(U^+)^t$ satisfies
$$
 R_s=[w^-]_\times R-R[w^+]_\times,\qquad
       \|R_s\|\le I_-+I_+ .
$$
Use operator norms throughout. On the quarter $[0,L]$ the displacement of $e_2$ under $R$ is at most $s(I_-+I_+)$, that of $e_1$ at most $(L-s)(I_-+I_+)$. Their squared displacements sum to at least $\|R-1\|^2$ since the two nonzero singular values of a rotation minus identity coincide whenever the rotation is nontrivial. Consequently on the full circle
$$
 \|U^--U^+\|\le B_0(r)=L(I_-+I_+).
$$
Let $D=Z^--Z^+$ and put $P=J_-+J_++a_* B_0$ with $a_*=\max_s a$. Then $|D_s|\le P$ and $|D_r|\le B_0$. The first horizontal component vanishes at $L$ and the second at zero, giving $|D_{\rm hor}|\le LP$ by the same quarter-interval bound. Fix an interior $r_c$ and translate the cap vertically so $D_3(r_c,0)=0$. We get
$$
         |D(r,s)|\le N(r)=
 \sqrt{(LP)^2+\left(LP+\left|\int_{r_c}^r B_0(u)du\right|\right)^2}.
$$

## The relative metric on the whole sphere

For any smooth $0\le\lambda(r)\le1$ equal to zero near $r_0$ and one near $r_1$, use $F=(1-\lambda)Z^-+\lambda Z^+$. Continue by the actual patches outside the transition and reflect in the waist plane. The transports reproduce the exact maps on open collars of the respective ends. Thus the map is regular in Cartesian coordinates at the poles and remains spatially $C^2$, continuously in time. This uses smooth transition data, with any earlier piecewise smooth joins entirely inside the given exact belt.

For $a^*=\min_s a>0$ on the transition put
$$
 d(r)=\sqrt{\left(\frac{(1-\lambda)J_-+\lambda J_+}{a^*}\right)^2
                        +(\lambda' N)^2}.
$$
In the unit material directions $(a^{-1}\partial_s,\partial_r)$ the differential is the weighted mean of the two transported pairs of columns, plus the two columns
$$
 \left(\frac{(1-\lambda)v^-+\lambda v^+}{a},-\lambda'D\right).
$$
The latter matrix has norm at most $d$ by its Frobenius norm. The mean $V$ has norm at most one, and $1-V^t V$ equals $\lambda(1-\lambda)$ times the Gram matrix of the difference of the two pairs of columns. It follows at every radius that
$$
 \big\|g^{-1/2}(F^*g_{\rm Eucl}-g)g^{-1/2}\big\|
           \le 2d+d^2+\lambda(1-\lambda)B_0^2.        \tag{2}
$$
Outside the transition the error is zero. In particular turning errors between the two frames themselves enter quadratically in the last term. For the cutoff contribution one may always use the actual position difference in place of $N$, and likewise the actual signed integrals for the two angular errors. At $E=0$ all the bounds vanish and the reconstructed position is exactly isometric.

The bound works without elliptic inversion and without altering the physical waist or either cap. For a fixed metric it also suffices that $I_\pm$ tend to zero uniformly along a refinement, even if the supremum of $|E|$ does not. This is only a sufficient metric test. In applying the [cylinder and focal tests](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md) to this output one must use its own normal and actual second derivatives. In general $k,h,l$ are not those of $F$.
