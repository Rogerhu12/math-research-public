# The required signed bending integral of each complete stadium cap

Use the original $d=.04$ [periodic negative-curvature belt](R940-a-complete-periodic-belt-of-constant-negative-curvature-carries-a-large-marked-and-unmarked-motion-between-two-opposed-stadium-axes.md). The result concerns any smooth or $C^2$ common-metric closure of the **entire** prescribed upper half-collar $0\le v\le.30$. The remaining part can have arbitrary material coordinates and can depart from the previously drawn high roof. For every $\tau\in[.90,.95]$ it must supply
$$
 \int_{\rm cap}(h_0+h_\tau)\det(S_0-S_\tau)\,dA < -.10689855 .
$$
For $\tau\in[.94,.95]$ the right side improves to $-.11557815$. Here $S_i$ are the shape operators in the common material metric using matching outward normals, and $h_i=X_i\cdot N_i$ relative to the same centered waist origins in the two configurations. No positivity of the unknown cap's support functions is assumed.

## Closed compatibility and the boundary read

Use the shape convention $D_w N=-dX(Sw)$. The ordinary Herglotz identity follows from divergence of the cofactor of a Codazzi tensor. In this convention $\nabla_w X^\top=w+h S w$. Both shapes have equal determinant $K$; thus $[\operatorname{cof}S_0-\operatorname{cof}S_\tau]:S_0=\det(S_0-S_\tau)$ and contraction with $S_\tau$ gives its negative. Traces of the common identity operator cancel on subtraction. On any common material domain $U$ this gives
$$
\int_U(h_0+h_\tau)\det(S_0-S_\tau)dA
=\int_{\partial U}
 \left\langle (\operatorname{cof}S_0-\operatorname{cof}S_\tau)
 (X_0^\top-X_\tau^\top),\eta\right\rangle dl .
$$
Tangential projections are pulled back by their own tangent isometries before subtraction. The formula at $C^2$ regularity follows from weak Codazzi and the divergence theorem for the resulting continuous field with continuous divergence, e.g. by local regularization. The closed identity is classical. For one reference on the formula see [Sabitov, isometric surfaces and Bonnet pairs](https://www.mathnet.ru/links/9ed9f5f56ba626d8016c8a306fc65ab8/sm7706_eng.pdf).

Apply the formula to the whole half-surface bounded just by the waist. There $X_i^\top$ has zero component along the inward material meridian $e_y$ and both shape operators are diagonal. The boundary flux vanishes. Therefore the cap must cancel the complete $0\le v\le.30$ collar integral, independently of the unknown far geometry. At the positive-$v$ cut its collar flux is the integral of
$$
 (k_0-k_\tau)[X_0\cdot V_0-X_\tau\cdot V_\tau]
 -(m_0-m_\tau)[X_0\cdot E_0-X_\tau\cdot E_\tau]
$$
against the true arclength $P(v)ds$, with $k,m$ evaluated with the outward normals. The five actual stored boundary reads at $\tau=0,.25,.50,.75,.95$ give respectively $0,.0940454054,.2744413167,.4114627634,.4895815433$. These are finite evaluations. The continuous lower bounds use the independent interval calculation below.

## Directed lower bound throughout the collar

Write $(p_i,q_i)=(\tan A_i,\tan B_i)$ in the original Cauchy frame. Direct substitution of $k=2d/(p+q),\ m=d(p-q)/(p+q),\ n=-2dpq/(p+q)$ gives
$$
 \det(S_0-S_\tau)
 = \frac{4d^2(p_0-p_\tau)(q_0-q_\tau)}
       {(p_0+q_0)(p_\tau+q_\tau)} .
$$
Reversing both normals leaves the determinant unchanged. At the waist it is $d^2(\kappa_0-\kappa_\tau)^2/(\kappa_0\kappa_\tau)$. Inside the collar the two characteristic feet differ. The interval computation permits either sign for their product.

The original uniform estimates give $.04\le p,q\le.93$, maximum characteristic displacement $.93(.30)=.279$ in $s$, and an increase in each tangent variable from its own initial foot of at most $.00026$. Indeed the increase in its angle is at most $.30(.00048)(.93)$ and $1+\tan^2 A<1.865$. The symmetric convex waist contains the unit disk because its radius of curvature is at least one. Since $|N_v|\le\sqrt{.04^2+(.04\cdot .93)^2}$ and $|X-\Gamma-ve_y|<.001675$, its true outward supports satisfy $.9<h_i<5$. Here $|\Gamma+ve_y|<4.64$ by the initial two coordinate bounds. Also $1\le P<1.001$.

In each material quadrant, split both phase and angular domains. The bounds on $p,q$ at a material station $s$ come from the entire possible interval of initial foot stations, with reflection at a quadrant edge. Use the exact arc coordinate
$$
 s_\tau(\theta)=\theta+22\left[(1-\tau)\int_0^\theta \cos^{64}w\,dw+
 \tau\int_0^\theta \sin^{64}w\,dw\right].
$$
It increases strictly in $\theta$ and is affine in $\tau$. The standard even-power integral recurrence gives directed endpoint values on 4096 angular cells. Monotonicity of the separate sine and cosine powers and the two phase endpoints bound the initial radius over each angular cell. Integer-outward brackets invert the station intervals. For each of 1024 material cells per quadrant let the resulting bounds after the characteristic growth be $[l_0,u_0]$ and $[l_t,u_t]$. Both differences in the numerator above lie in $[l_0-u_t,u_0-l_t]$. Lower-bound their product by the smallest of the three endpoint products. For a nonnegative lower product use denominator upper bound $4u_0u_t$, weight $1.8$. For a negative product use denominator lower bound $4l_0l_t$, weight $10(1.001)$. These weights already include $P$. The reflected negative-$s$ and opposite quadrants need no extra symmetry of the two transported feet: each was independently allowed the full two-sided displacement window.

The [directed calculation](../scripts/r940_certify_the_required_nonzero_cap_bending_integral_from_the_complete_negative_stadium_collar.py) in [run 47688358420, job 146204962195](https://github.com/Rogerhu12/math-research-public/actions/runs/47688358420/job/146204962195) used only the previous characteristic inequalities and the archived five fields. No Cauchy evolution or cap fitting was repeated.

| Phase interval | Lower bound on the whole upper collar integral |
| --- | ---: |
| .90–.91 | .10689855956 |
| .91–.92 | .10894407755 |
| .92–.93 | .11105146140 |
| .93–.94 | .11325533792 |
| .94–.95 | .11557815276 |

A shared material asymptotic direction on a developable pair gives zero contribution when both shape operators have that direction in their kernels. For two rank-one operators with principal curvatures $k_0,k_t$ and material directions meeting at angle $\theta$, the unweighted determinant is $-k_0 k_t\sin^2\theta$. This makes the required negative integral directly testable on a changing ruled receiver. The paper proves a necessary integral on the entire remaining cap. It does not supply its metric or its embedding.
