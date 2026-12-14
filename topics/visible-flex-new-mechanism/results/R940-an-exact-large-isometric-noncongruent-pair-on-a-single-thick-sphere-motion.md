# An exact large isometric noncongruent pair on a single thick sphere motion

**Proved.** A smooth path of smooth closed embedded spheres has all the following properties at once:
$$
 \begin{gathered}
    D_0<2.124,\qquad {\rm reach}>.21245>.1 D_0
                               \quad\text{throughout the path},\\
    g_{\rm last}=g_{\rm first}\quad\text{exactly as material tensors},\\
    \delta_{\rm mat}>.6383>.3005 D_0,\qquad \delta_{\rm E}>0
                                      \quad\text{at the last time}.
 \end{gathered}                                                            \tag{1}
$$
This improves the [eleventh sphere](R940-exact-opposite-metrics-with-a-true-full-tube-and-a-simultaneous-macroscopic-displacement-on-the-eleventh-sphere.md) by making its exact opposite poses geometrically distinct, including under orientation reversal. In fact every pair of distinct opposite times is isometric with different images up to rigid motions. The path still has a varying metric in between. A realization of one fixed metric at **all** times is missing.

## Common perturbation of the opposite poses

Use the proved $X,V$ of the eleventh sphere. For constant $b=(b_1,b_2,b_3)$ write $[b]_\times v=b\times v$, and put
$$
                F_{q,b}=X+[b]_\times V+qV,\qquad -.369\le q\le .369 .
$$
Start at $q=e=.369$ and end at $q=-e$. For $b=\eta(1,2,3)$ with all sufficiently small nonzero real $\eta$, this gives (1). Indeed $V$ is infinitesimally isometric at $X$, and the mixed metric term between $[b]_\times V$ and $V$ vanishes by skew symmetry. Thus
$$
                 g_{q,b}=g_{0,b}+q^2\langle dV,dV\rangle .                  \tag{2}
$$
The eight marks at $t=.942$ and its reflection in the preceding proof give an unperturbed endpoint lower bound $2(.369)\sqrt{.7527453^2+.4260045^2}>.63831$.
Changes in registered distances are bounded by the sum of the two sup changes in positions. The family is perturbed arbitrarily little uniformly in $C^2$, preserving the diameter and marked inequalities and the slightly reduced tube in (1). More explicitly the absolute principal rates remain strictly below $1/.21245$ by the strict $4.7$ bound. In uniform small-slope tangent graphs the Hessian norm stays below $1/.21245$ since it costs at most the curvature bound times $(1+{\rm slope}^2)^{3/2}$. Taylor's formula gives the two-sided rolling inequalities for close feet. For separated feet the previous $.2125$ rolling inequalities have strict slack at $.21245$, uniform by compactness. The local graphs and separation also preserve embedding. The same two end intervals $|q|\ge e-10^{-7}$ still meet one ppm relative to $g_{e,b}$ by (2) and $\|dV\|\le3.55$ in reference units, taking $3.55|b|<.01$.

It remains to prove noncongruence. The following moment identity uses just two scalar integrals of the regular mode.

## A polynomial invariant

For the bounded interior let
$$
 M_0=\int 1\,dy,\qquad M_1=\int y\,dy,\qquad M_2=\int |y|^2\,dy,\qquad
                        I=M_0M_2-|M_1|^2 .
$$
This is half the integral of $|y-y'|^2$ over pairs of interior points, invariant under all rigid motions. Write $T=qI_3+[b]_\times$ and $W=TV$. Each $M_j$ is a polynomial of total degree at most $j+3$ in $q,b$. Indeed for any homogeneous polynomial $P$ of degree $j$ its integral equals
$$
             \frac{1}{j+3}\int P(F)\det(F,F_t,F_\theta)\,dt\,d\theta
$$
by divergence, with orientation continued from $X$. The polynomial identities below follow on an open set near $q=b=0$ and then hold throughout the stated family.

Antipodal relabeling negates $X$ and fixes $V$. Thus $F_{-q,-b}$ is centrally reflected from $F_{q,b}$ after relabeling. Consequently $M_0,M_2$ are even in the combined parameter, with degrees at most two and four, and $M_1$ has only homogeneous terms of degrees one and three.

The orthogonal maps
$$
           (x,y,z)\longmapsto(\pm x,\pm y,z),
                 \qquad (x,y,z)\longmapsto(y,x,-z)
$$
act simultaneously on $X,V$ by material symmetries. This follows from
$$
         V=(u\cos^3\theta,-u\sin^3\theta,w\cos2\theta)
$$
in fixed Cartesian coordinates, with $u$ odd and $w$ even through the equator. For such a map $Q$, the vector $b$ transforms as $(\det Q)Qb$ while $q$ is fixed. Every polynomial scalar invariant of these actions has zero odd-in-$b$ part below degree five in $b$. Indeed the independent sign changes force any odd monomial to contain all three variables to odd powers. The only possibility in degree three, $b_1b_2b_3$, changes sign under $(b_1,b_2,b_3)\mapsto(b_2,b_1,-b_3)$.

Therefore $M_0$ and $M_2$ are individually even in $b$. In $|M_1|^2$ only the squared norm of the cubic part can contribute to the odd-in-$b$ difference. All lower homogeneous terms are scalar invariants of degree at most four. Write the cubic part of $M_1$ as $C(T)$.

## The cubic first moment

For a constant matrix $B$ define
$$
 \mathcal L(B)=\tfrac13\int V\big[
       X_t\cdot B(V_\theta\times V)+
       X_\theta\cdot B(V\times V_t)\big]\,dt\,d\theta .
$$
Then
$$
                   C(T)=T\mathcal L(\operatorname{cof} T),\qquad
        \operatorname{cof} T=q^2 I_3+q[b]_\times+bb^\top .                   \tag{3}
$$
For the first formula differentiate the first moment along $X+\tau W$. Its derivative is the integral of
$(X+\tau W)\det(W,X_t+\tau W_t,X_\theta+\tau W_\theta)$
by moving the boundary, or by differentiating the divergence expression and integrating by parts. Its quadratic coefficient is $3C(T)$. The term $X\det(W,W_t,W_\theta)$ integrates to zero, since after factoring out $\det T$ the vector integral is fixed by all the displayed symmetries and hence vanishes. In the other two terms use $(Tu)\times(Tv)=(\operatorname{cof}T)(u\times v)$ to get (3).

The same symmetries imply $\mathcal L(QBQ^\top)=Q\mathcal L(B)$. The sign change in the cross product for a reflection is canceled by the change of material orientation. Independent sign changes and the exchange therefore give
$$
     \mathcal L(B)=
         (\alpha B_{13}+\beta B_{31},\
          -\alpha B_{23}-\beta B_{32},\
          \gamma(B_{11}-B_{22})) .
$$
Write $\lambda=\alpha+\beta$, $\mu=\alpha-\beta$. Substitution gives
$$
 \begin{aligned}
 Z=\mathcal L(\operatorname{cof}T)
   &=(\lambda b_1b_3+\mu q b_2,\ -\lambda b_2b_3+\mu q b_1,\
                                         \gamma(b_1^2-b_2^2)),\\
 b\cdot Z&=(\lambda+\gamma)b_3(b_1^2-b_2^2)+2\mu q b_1b_2,\\
 |C(T)|^2&=(q^2+|b|^2)|Z|^2-(b\cdot Z)^2 .
 \end{aligned}
$$
The cross terms in $|Z|^2$ cancel. Using the antipodal relation $I(-q,b)=I(q,-b)$ and the minus sign of $|M_1|^2$ in $I$, one obtains
$$
       I(q,b)-I(-q,b)
          =8q\,\mu(\lambda+\gamma)b_1b_2b_3(b_1^2-b_2^2).                   \tag{4}
$$

## Two scalar integrals

Keep $s,c,r,u,w,f$ from the eleventh reference. Put $U=\cos\theta$, $J=\sin\theta$, $D=U^2-J^2$. Direct differentiation gives
$$
 \begin{aligned}
 (V_\theta\times V)_1&=-uw\,UJ^2(3U^2+J^2),&
 (V_\theta\times V)_3&=3u^2U^2J^2,\\
 (V\times V_t)_1&=f(sw-uc)J^3D,&
 (V\times V_t)_3&=0 .
 \end{aligned}
$$
Inserting these in the definitions of $\alpha,\beta,\gamma$ uses the angle averages of $U^6J^2,U^4J^4,D^2U^2J^2,D^2J^4$, respectively $5/128,3/128,4/128,28/128$. All three integrands after angular averaging are even through the equator. Hence
$$
 \begin{aligned}
 \mu&=\frac{\pi}{32}\int_0^{\pi/2}(5cu^3-6su^2w)\,dt ,\\
 \lambda+\gamma&=\frac{\pi}{32}\int_0^{\pi/2}
    \left(5cu^3+6su^2w-
         \frac{4cuw^2+28rw f(sw-uc)}3\right)\,dt .
 \end{aligned}                                                            \tag{5}
$$
Both signs are strict. The [augmented integer script](https://github.com/Rogerhu12/math-research-public/blob/7db27dce9e016dfbd31ada8e7ad0cf1e4decfc04/topics/visible-flex-new-mechanism/scripts/r940_the_eleventh_affine_sphere_full_tube_marks_and_exact_opposite_forms.js) encloses both integrands on each true Taylor step of the full parameter interval by direct interval substitution into (5), multiplying by its length before summing. The inputs to this extra calculation are the enclosures already used for the remainder on the entire step. The lower bounds checked before the $\pi/32$ factor are $.05$ and $.5$ respectively from $10^{-11}$ to the equator. The omitted initial contributions have absolute value less than $10^{-10}$ by the polar bounds $|u|\le2t^3, |w|\le2t^2, |f|\le3t, r\le t$. The [native run 49225724470](https://github.com/Rogerhu12/math-research-public/actions/runs/49225724470), job 151437543594, gave enclosing intervals within $[.07396,.15224]$ and $[1.0051,1.3390]$ for the two sums while repeating all previous checks. The source SHA-256 was 6633634385e5f07b8e08e33dae5afff2b1b62a66b228ff5b379ffc47d3c20648.

Equation (4) is now nonzero for $q\ne0$ and $b=\eta(1,2,3)$, $\eta\ne0$. The embedded opposite images cannot be rigidly congruent because congruence would carry their bounded interiors onto each other. Compactness of the orthogonal group and boundedness of translations at bounded Hausdorff distance give strictly positive rigid Hausdorff distance. This completes (1).
