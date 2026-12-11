# A common nonrotational metric for all curvatures of the quarter-turn sphere

**Status: the smooth parametrization, symmetry reduction and two-sided differential identities are proved.** The four joint physical computations are numerical and leave the full Gauss and matching equations open.

## Which metric is being optimized

Let $g_0$ be the nonrotational initial metric of the actual R1600 pair $X\pm .332Y_2$. Its three marked reflections are those in the two original material meridians and the equator, and $\rho(x,q)=(x,q+\pi/2)$ is an additional intrinsic isometry. Consider one common smooth sphere metric with these same material symmetries. Up to a **single** equivariant material diffeomorphism it is $e^{2u}g_0$ for an invariant scalar $u$.

To see the last assertion, uniformize this metric and $g_0$ separately. For each finite conformal symmetry group choose a fixed hyperbolic-ball point by minimizing squared distance to a finite orbit. After conformal conjugation both groups act orthogonally on the round sphere. The three marked commuting reflections with distinct circle fixed sets correspond to mutually orthogonal plane reflections. The marked order-four map fixes the two poles and is rotation by $\pi/2$ or $-\pi/2$ about their axis. By aligning the three planes and choosing their signs, an orthogonal map identifies the two actions generator by generator, preserving the north pole and the chosen waist-meridian intersection. The two uniformizations so aligned give the desired equivariant diffeomorphism and conformal factor. In particular the four marked axis intersections can be retained. The change is common to every time; intrinsically different metrics can occur among the resulting conformal factors.

Use the unique trace-free tensor inverse $P_0$ of divergence on the invariant one-forms of $g_0$ described in [R1724](R1724-one-mean-curvature-and-a-directed-focal-exclusion.md). Write $A_h=e^{2u}H_h$ and set
$$
T_h=P_0(dA_h-2A_h\,du),\qquad B_h=A_hg_0+T_h .
$$
This is the complete Codazzi tensor for $g=e^{2u}g_0$ with that trace. The only intrinsic equation remaining at each time is
$$
\det_{g_0}B_h=e^{2u}(K_{g_0}-\Delta_{g_0}u). \tag{1}
$$
All times use the same unknown $u$ and the same fixed elliptic inverse. For a finite basis of $A$ and $u$, the tensor correction is bilinear and is computed exactly at the level of the operator by precomputing $P_0(dA_i)$ and $P_0(A_i\,du_j)$. It includes the coupling to the known initial and opposite-endpoint traces. The determinant in (1) is evaluated on the physical tensor after all these contributions are combined.

In local coordinates $x,q$, put $e,f,g$ for the entries of $g_0$ divided by the original radius squared. In the two normalized first-order Codazzi equations using the **original** connection, the additional sources on their right sides for the meridian-mixed and angular rows respectively are
$$
2A(fu_x-eu_q),\qquad 2A(gu_x-fu_q).
$$
Indeed contracting $\nabla_i^0B_{jk}-\nabla_j^0B_{ik}$ gives $\operatorname{div}_0 B-d\operatorname{tr}_0 B=-2A\,du$. Solving the resulting two algebraic components gives the displayed sources. The connection for subsequent spatial development is the actual conformally changed connection,
$$
\Gamma_{ij}^k(g)=\Gamma_{ij}^k(g_0)+\delta_i^k u_j+\delta_j^k u_i-(g_0)_{ij}(g_0)^{k\ell}u_\ell .
$$
The local curvature gate for any accepted realization with principal curvature norm at most $C$ is equivalent to $2C|A|\le C^2 e^{2u}+K_{g_0}-\Delta_0u$ when $|K_g|\le C^2$. It can therefore be evaluated before spatial development.

## The odd branch and the physical endpoint marks

On tensors invariant under the half-turn one has $(\rho^*)^2=I$. For a virtual Codazzi tensor $B^v$ set $B_e=(B^v+\rho^*B^v)/2$, $B_o=(B^v-\rho^*B^v)/2$. They are both Codazzi for the same $g$. For a nonzero real $s$ the candidate $B_h=B_e+sB_o$ solves (1) if and only if
$$
\det_{g_0} B_e+s^2\det_{g_0}B_o=e^{2u}(K_0-\Delta_0u),
\qquad \operatorname{cof}_{g_0}B_e:B_o=0. \tag{2}
$$
These are respectively its even and odd components. The latent even and odd fields may vary with $s^2$. At $s=0$ only the first equation is required for the single symmetric realization. For a smooth branch with a prescribed nonzero normalized odd velocity the second equation also holds in the limit. It is not a necessary assertion of nonzero derivative for an arbitrary continuous parametrization. The numerical words below test both choices.

If the two endpoint tensors at $s=\pm1$ are related by $\rho^*$, integration of the global Gauss--Weingarten equations, when solved, gives endpoint realizations related by this material quarter-turn and an ambient Euclidean motion. Write $d_x,d_y$ for the two actual diametrically opposite waist-mark distances of the initial realization. Under the specified label correspondence every full Euclidean registration of the opposite endpoint has maximum material displacement at least $|d_x-d_y|/2$ by the two-triangle inequality. The initial shape can be constrained on the waist or audited directly for these two physical distances. Their comparison with the actual *closed initial* diameter still matters.

## One shared metric in the four original numerical words

Native run 48696757581 used trigger `cb22d88127d296cd1d75c4d340e68872d6cda359` and workflow `c465ffe2f045bd35ee35cbebd7a48f2916ce4245`. The archived producer reuses the pinned R1720 and R1724 code and the R1680 original rotational routines. The metric factor is an actual smooth function made of four compact meridian profiles with angular orders $0,4,8$, with order 12 added in the two finer words. One vector of these coefficients is optimized simultaneously with independent mean-curvature coefficients at the four times $0,.10,.27,.50$; the other half is related by the material quarter-turn only for a successfully matched solution. The branch coordinate is $s=1-2h$. The Schur solve eliminates each frame's trace step before updating the single physical metric. The even-numbered words release the odd equation at half time. The odd-numbered words retain the normalized nonzero odd perturbation with its waist observation there. Spatial development uses the full changed Christoffel symbols from both the waist and the regular polar end; they are compared at $x=1.6$.

The independent nonconstant-metric control is ambient inversion of the actual physical initial endpoint. For $p=F\cdot n$ and $\sigma=1/|F|^2$, the new first form is $\sigma^2g_0$. Choosing the transported normal of the reflecting orthogonal factor, its second form is $\sigma(B_0+2\sigma p g_0)$, by differentiating ambient inversion. The experiment feeds the actual conformal trace and full $-2Adu$ source back into the fixed elliptic solver. The conformal length scale ranges from approximately $.385$ to $2.240$. The finer words recover this separate physical second form to $1.06\,10^{-7}$ in the stated meridian normalization.

| Word | Native job | Artifact and original ZIP SHA256 | Maximum shared $|u|$ | Initial waist chord lower bound | Half-time physical waist/pole maximum Gram |
|---|---:|---|---:|---:|---|
| 0 | 149685807227 | 16478563066, `937669c5f7e4b4415215c1f9073758782c6df881d50d2ea616171706eb6af854` | 0.000292346 | 0.6633094 | 0.0476361 / 0.182959 |
| 1 | 149685807261 | 16480071891, `8f8a9526a953843dec43a227044c1d8c9bef3365292376de5d6293c53cf42b80` | 0.000734914 | 0.6631115 | 0.0245895 / 0.103397 |
| 2 | 149685806862 | 16478752054, `b371f829fbb17e56b738c7a28177a620dda5f0a3ede19b2d756556c6fde55f2c` | 0.000146381 | 0.6638530 | 0.00818033 / 0.0254142 |
| 3 | 149685807255 | 16479531240, `45bdbe57424c87fdc4e5a1cb10fea64a489a78263cce356407e6238d636a3cda` | 0.000517677 | 0.6636816 | 0.0124248 / 0.0540932 |

All four original words completed. At half time the finer free and normalized-odd words respectively gave even Gauss peaks $.16748$ and $.30295$. The corresponding normalized odd residuals were $2.10156$ and $.14275$; the free word did not impose that half-time condition. Their actual waist/pole interface position gaps were $.00735$ and $.01429$. Even at the initial fitted frame the direct Gram residuals and interface gaps were nonzero. These are fitted two-sided pieces and their observed marked lengths; the calculation has not produced a common-metric closed initial surface or full movie. The small optimized $u$ values are specific to the chosen coupled budgets.
