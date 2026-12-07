# R529. Two physical annuli fix the exact rotation and prescribe the signed subprincipal mean

Use the locked physical field $v_*=v_b+c_*$ and metric $g_*$ of R516/R517, with their genuine cap data. Write $\rho_*=\alpha=(-1114+3\sqrt3)/1693$ for the rotation in turns, and $b_*$ for the complete R515 material finite part divided by $3\pi$. For every fixed real $b_{\rm tar}$ and all sufficiently small $\delta>0$ there is a smooth rotational perturbation of the metric supported on two disjoint annuli on the negative side of the true northern turn such that, at this **unchanged scalar field**,
\[
                          \rho=\alpha,\qquad b=b_{\rm tar}.
\]
The two turning circles, their metric germs and the two entire positive regions stay fixed. The logarithmic radius perturbations tend to zero in the material $C^4$ norm. The full Gauss residual of the fixed trial changes by $O(\delta^{5/2})$ in the uniform norm. In particular one can prescribe $b_{\rm tar}=7/10$ and retain the R524 same-direction three-mode comparisons, with full single-leg and return errors respectively less than $.105$ and $.060$ after updating the mean. These are existence estimates for sufficiently small $\delta$; a uniform high-frequency cutoff or the numerical width of a particular annulus is not asserted.

## The two metric controls

Let $R=\tau_N$, $t=R-\tau$, $q=-k$ and $\kappa=k_\tau(R)>0$. At the original northern zero $q=\kappa t+O(t^2)$ and $q_t=\kappa+O(t)$. Take one real, nonnegative and nonzero $\psi\in C_c^\infty((1,2))$. For $\ell>0$ put $d_\ell=\ell^2\psi(t/\ell)$. For $z=(z_1,z_2)$ in an arbitrary fixed bounded disk set
\[
    \gamma_{\delta,z}=\delta^{5/2}(z_1d_\delta+z_2d_{3\delta}),\qquad
    w_{\delta,z}=w_* e^{\gamma_{\delta,z}} .
\]
These supports are disjoint and lie in $0<t<6\delta$. At each fixed $\delta$ the perturbed geometry agrees exactly with the original on open neighborhoods of both turns. The true variable is $q_{\delta,z}=q+\partial_t^2\gamma_{\delta,z}$, with $\partial_t^2d_\ell=\psi''(t/\ell)$. On the two supports $q\ge c\delta$ and the change in $q$ is $O(\delta^{5/2})$, so the sign pattern is unchanged. For $0\le r\le4$ one has $\|\partial_\tau^r\gamma_{\delta,z}\|_\infty=O(\delta^{9/2-r})$, uniformly on the chosen $z$-disk. Since $F$ involves only $w,u,k$ and the fixed scalar two-jet, this gives the asserted residual estimate. Outside the two supports even the residual is identical. The perturbation is in the radial metric, rather than in an artificial optical phase parameter.

## The coefficient measured in material time

Use the actual density in [R515](R515-the-signed-first-phase-on-the-locked-threefold-physical-return.md):
\[
 d=\frac{Q(L+g)^2}{8\sqrt q}-\frac{w^3WV}{2\sqrt q}
           -\frac{\sqrt q}{8Q}(\partial_\theta\log W)^2,\qquad
 L=-\frac{q_t}{2q}.
\]
Here $g=-u+2v_\tau\det B/(WB_{\theta\theta})$, $V=2K/W^{3/2}+3F/W^{5/2}$ and $Q=-wB_{\theta\theta}/\sqrt W$. Define $b$ as $(3\pi)^{-1}\operatorname{FP}_t\int\langle d\rangle_\theta\,d\tau$ throughout the two-parameter family, including at parameters whose return is not conjugate to the target. At a lock the directional identity of R515/R518 identifies this number with the signed coefficient of the reflected physical model. Both endpoints and all material finite-part subtraction coefficients are exactly equal before and after perturbation. Thus the difference of these means is the *ordinary* integral of the density difference on the two shells. Neither a moving-root term nor a differentiation of a divergent separately truncated integral enters this computation.

For one shell write its coefficient as $\sigma$ and its width parameter as $\ell$. The dominant density is $Qq_t^2/(32q^{5/2})$. Its first integral variation at zero is
\[
 \frac{Q_e(\theta)}{32\kappa^{3/2}}
 \int\!\left(2t^{-5/2}\partial_t[\psi''(t/\ell)]
                -\tfrac52t^{-7/2}\psi''(t/\ell)\right)dt
                    +O(\ell^{-3/2}).
\]
The error is uniform in the physical angle. For example, on $\ell<t<2\ell$ the errors from $Q-Q_e$, $q/(\kappa t)-1$ and $q_t/\kappa-1$ are $O(\ell)$. The variation of $Q$, and of $g$, is $O(\ell)$, since they depend only on $w,u$ and fixed jets of $v$. The variation of $V$ is $O(1)$, including its $F$ term. The term linear in $L$ and the other displayed density terms consequently contribute at most $O(\ell^{-3/2})$ after time integration. Integrating the first term by parts gives a factor $5-5/2=5/2$. Two more integrations by parts give
\[
 \int t^{-7/2}\psi''(t/\ell)\,dt
 =\frac{63}{4}\ell^{-5/2}\int_1^2 y^{-11/2}\psi(y)\,dy.
\]
In particular, for the actual angular mean,
\[
 Db[d_\ell]=B_0\ell^{-5/2}+O(\ell^{-3/2}),\qquad
 B_0=\frac{105\langle Q_N\rangle}{256\pi\kappa^{3/2}}
                \int_1^2 y^{-11/2}\psi(y)\,dy>0.
\]
The northern data include $\langle Q_N\rangle>0$ (its unshifted mean is $>.91952$), and $\kappa>2.2735$.

These first derivatives suffice for the finite family because its nonlinear error is uniform. On $|\sigma|\le M\ell^{5/2}$, $q_\sigma\asymp\ell$, $|(q_\sigma)_t|=O(1)$, $|\partial_\sigma q_\sigma|=O(1)$ and $|\partial_\sigma(q_\sigma)_t|=O(\ell^{-1})$. Two derivatives of the leading density with respect to $\sigma$ cost at most $C_M\ell^{-9/2}$ pointwise. The bounded physical denominators $W,-B_{\theta\theta},w$ stay away from zero and all the remaining terms satisfy the same bound. After integration the quadratic Taylor remainder is $O_M(\sigma^2\ell^{-7/2})$. The estimates also hold with any fixed number of physical angular derivatives, with constants depending on that order. Hence uniformly for bounded $z$,
\[
     b_{\delta,z}-b_*=B_0(z_1+3^{-5/2}z_2)+O_M(\delta).
\]
In particular the material density differences have uniformly bounded $L^1_tC^0_\theta$ norms. The same expansion before angular averaging gives a measure concentrated at the northern turn, with density proportional to $Q_N(\theta)$.

## Uniform change of the genuine return, including its rotation number

In the increasing forward convention of [R507](R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md), the positive foot has speed $c=(-P+\sqrt q)/Q$. In a shell the unperturbed trajectory and its angular derivatives approach their terminal values at rate $O(\ell)$, by the smooth angular ODE and the bounded speed. Fix an initial angle $x$ and call its unperturbed terminal material angle $f_*(x)$. The speed variation from $\sqrt q$ dominates the changes of $P,Q$ due to $u,w$. Taylor's formula on $q_\sigma\ge c\ell$ yields the terminal displacement
\[
 f_{\delta,z}(x)-f_*(x)
 =\delta^3 L(x)(z_1+\sqrt3\,z_2)+o_M(\delta^3),\qquad
 L(x)=\frac{3}{8Q_N(f_*(x))\sqrt\kappa}
               \int_1^2\psi(y)y^{-5/2}\,dy>0 .
\]
Indeed on an $\ell$ shell the speed increment has leading term $\sigma\psi''(t/\ell)/(2Q_N(f_*(x))\sqrt{\kappa t})$. Replacing terminal quantities by the actual unperturbed quantities costs $O_M(|\sigma|\ell^{3/2})$ after integration; the square-root Taylor remainder costs $O_M(\sigma^2\ell^{-1/2})$. The ordinary trajectory changes by $O_M(\delta^3)$ by Grönwall and sees at most $6\delta$ of further propagation. Differentiating the same integral ODE in $x$ proves the expansion, or at least convergence with the same leading term, at every fixed angular order. These statements are uniform for the two-shell finite family. The factor $3/8$ comes from twice transferring the derivatives in $\int\psi''(y)y^{-1/2}\,dy$. In particular the sign holds on the whole material circle.

Reflection gives the other foot $f_-(x)=-f_+(-x)$ up to the fixed material shifts; the actual return on the starting circle is $f_-^{-1}f_+$. Composition and inversion of the two increasing lifts add the leading positive variations, as in [R527](R527-radial-controls-separate-the-physical-phase-and-the-last-regular-axial-obstruction.md). Conjugating by the *fixed* R516 reference clock gives
\[
 H_*P_{\delta,z}H_*^{-1}(x)
 =x+\omega+\delta^3 L_R(x)(z_1+\sqrt3\,z_2)+o_M(\delta^3),
\]
where $\omega$ represents $\alpha$ in these angular units and $L_R$ is continuous and strictly positive. To take the rotation number, integrate the displacement against an invariant probability of this perturbed map. For any sequence $\delta_i\downarrow0$ and bounded $z_i$, every subsequential weak limit of these probabilities is the unique invariant probability of the limiting irrational rigid rotation. It is normalized Lebesgue measure. Compactness of the parameter disk and uniformity of the displacement expansion show
\[
       \delta^{-3}(\rho_{\delta,z}-\alpha)
           =C_0(z_1+\sqrt3\,z_2)+o_M(1),\qquad C_0>0 .
\]
Here $C_0$ is the normalized integral of $L_R$ divided by the angular period. This argument applies across any rational plateaus among the test parameters. No open-set differentiability of ordinary rotation number is used.

The two real continuous outputs converge uniformly on bounded parameter sets to an affine map with linear part
\[
 \begin{pmatrix}C_0&C_0\sqrt3\\ B_0&B_0\,3^{-5/2}\end{pmatrix}.
\]
Its determinant is nonzero. Choose any fixed disk enclosing the linear preimage of $(0,b_{\rm tar}-b_*)$ in its interior. For every sufficiently small $\delta$ the homotopy on the boundary to the linear map avoids that target. Brouwer degree gives at least one interior preimage, with the **actual** requested rotation and the **actual** material mean simultaneously. This remains true with $b_{\rm tar}$ any fixed finite real number. The weighted or higher differentiated norms of the perturbed optical potential have not been assumed uniformly small.

## The whole-angular change of the first Born coefficient at these locks

Consider any sequence of bounded parameter choices produced this way. On the locked subsequence the conjugating clocks, normalized by one material phase as in R516, converge to the original clocks in every fixed angular $C^j$ norm. Indeed the full return converges in the smooth angular topology by the preceding ODE estimates. In the fixed reference coordinates its local translated-rotation parametrization is smooth at the Diophantine rotation; uniqueness for the specified irrational rotation sets the translating parameter to zero. Recover the other face clock by composition with the one-foot map and the fixed half-travel shift. [Translated-rotation parametrization at this lock](../notes/2026-12-07-e68bc6c3-R527-physical-phase-graph-and-halfweighted-column.md)

Use the [full material directional formula](../notes/2026-12-07-e68bc6c3-R515-directional-optical-phase-primitive.md). For either ray its body coefficient is the material finite part of $\int d(\tau,\theta(\tau;\xi))\,\partial_\xi\theta\,d\tau$. First parameterize the ray by its **northern material endpoint**, with endpoint Jacobian one. For $0<t<\delta$ the old and new ray and the full density are identical in this parameter. On the shells the actual $\theta$ is within $O(\delta)$ of that endpoint and its material Jacobian is $1+O(\delta)$. The new-minus-old density has uniformly bounded integrated angular $C^1$ norm there, so it can be evaluated at that endpoint and multiplied by one with an $o(1)$ error. The accumulated changes of ray angle and its endpoint derivative are $O_M(\delta^3)$ throughout the rest of a fixed northern collar. Applying these changes to the baseline density costs only $O_M(\delta^3)\int_\delta^{t_0}t^{-5/2}dt=O_M(\delta^{3/2})$. On the fixed compact middle region there is ordinary uniform convergence. On the unmodified southern collar its complete regularized integral is a smooth function of the southern material endpoint and is multiplied by the corresponding transported angular Jacobian. Both approach their original values. This treats both subtractions and the optical-to-material time change in the directional finite part; they cannot be discarded separately at a moved label.

Now convert the northern endpoint to its true optical label. Its angle Jacobian tends to $1/H_N'$. The true finite face terms $C_S,C_N$ in the directional formula converge by the smooth angular convergence of the clocks and the unchanged physical root data. Let $h_N=H_N\circ\Phi_N^{-1}$ in the consistently normalized angles, where $\Phi_N'=Q_N/\langle Q_N\rangle$. The limiting concentration in one body primitive is therefore
\[
 3\pi(b_{\rm tar}-b_*)\,L_N(y),\qquad
 L_N(y)=\frac{Q_N(\theta)}{\langle Q_N\rangle H_N'(\theta)}
       =\frac1{h_N'(\Phi_N(\theta))},\qquad \theta=H_N^{-1}(y).
\]
This convergence is uniform in the true angular label. The complete roundtrip uses $U_-(x)+U_+(x-2S)$ with the normalization $a=-[U_-(x)+U_+(x-2S)]/6$. The two northern endpoints are the same, at $y=x-S$, in physical optical radians. Thus the roundtrip change converges to $2\pi(b_{\rm tar}-b_*)L_N(x-S)$. In normalized $2\pi$ coordinates the shift is multiplied by three. Integration gives the required mean because $\langle L_N\rangle=1$.

For the choice $b_{\rm tar}=.7$, R515 gives $|b_{\rm tar}-b_*|<.001128$. [R516](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md) bounds $.88092939<h_N'<1.10505216$, hence $\|L_N-1\|_\infty<.13517$. Update the R524 three-mode references by the mean changes $3\pi(b_{\rm tar}-b_*)$ and $2\pi(b_{\rm tar}-b_*)$ in the single and double rows respectively, keeping all their nonconstant coefficients. Along these parameter choices,
\[
 \begin{split}
 \limsup\|q_{\rm leg}-q_3^{\rm new}\|_\infty
      &\le .102482393314+3\pi(.001128)(.13517)<.103920,\\
 \limsup\|a-a_3^{\rm new}\|_\infty
      &\le .058404984225+2\pi(.001128)(.13517)<.059364 .
 \end{split}
\]
This proves the asserted strict $.105/.060$ budgets. The genuine same-direction model therefore retains its strong nonconstant gate while its mean is known exactly. [Exact arithmetic](../notes/2026-12-07-e68bc6c3-R529-locked-shell-limits.py) · [R524 whole-band error](R524-the-same-direction-first-born-coefficient-on-the-complete-locked-negative-band.md)

## Scope for the full boundary problem

At a fixed reference, the two annular control differentials span both the material mean and the true rotation outputs. A multiplier of an added $b$ row in the regular adjoint argument of R527 must vanish first, by testing $d_\delta$ and dividing by $\delta^{-5/2}$: the Gauss pairing is $o(\sqrt\delta)$ and the phase term is $O(\sqrt\delta)$. The phase multiplier is then eliminated by the original shell limit. For this linear conclusion the field realization must define the additional mean row on its domain.

An arbitrarily small material $C^4$ perturbation of $\log w$ can thus change $b$ by a fixed amount even with the centered scalar trial, both root germs and the rotation fixed. The original complete angular estimates for the counterpropagating wave, repeated scattering, intermediate modes or an inverse norm do not transfer merely by this $C^4$ closeness. The exact Gauss equation and its nonlinear correction on a geometry-admissible ball remain separate.

Fixed-width controls also allow temporal smoothing on the original exact rotation and signed-mean level. In each of the two R528 finite-angular systems an additional concentrating control preserves the effective phase pivot on the differential level set of the signed mean, including the induced field response. [Smoothing at the original two invariants](../notes/2026-12-07-e68bc6c3-R529-smoothing-on-the-exact-phase-leaf.md) · [Both finite radial borders](../notes/2026-12-07-e68bc6c3-R529-second-control-after-the-two-finite-radial-borders.md)
