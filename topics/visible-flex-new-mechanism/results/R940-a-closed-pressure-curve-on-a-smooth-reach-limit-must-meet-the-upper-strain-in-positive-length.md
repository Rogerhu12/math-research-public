# Upper strain on a limiting curve of reach pressure

**Proved, with the smooth-curve conclusion conditional on regularity and the contact type.** Use [the linear price for reach](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md) on one fixed rational initial metric. If the approximation alternative there fails, choose the limiting pose and the pressure measures more specifically as below. Denote the selected poses by $F_j$, their smooth images by $S_j$, the full motion errors by $E_j$, the limiting $C^{1,1}$ image by $S$, its unit outward normal by $n$, and the limiting radius by $R$.

Let $\mathcal A$ consist of the limits on this sequence, allowing subsequences, of
$$
 \left(F_j(p),\frac{dF_j(p)u}{|dF_j(p)u|}\right),\qquad
 |u|_g=1,\qquad |dF_j(p)u|^2-(1+E_j)\longrightarrow 0.
$$
Let $\mathcal B$ be the corresponding limits of positions with material area Jacobian tending to one. Write $A$ for the projection of $\mathcal A$ onto positions. These are closed sets. The demands on strain and Jacobian here concern the actual approximants, without requiring their derivatives to converge in material coordinates.

The following conclusions hold if the limiting surface has no nontrivial arcs on empty tangent balls of radius $R$.

* The full first variation of the limiting reach pressure defines a **normal vector measure** $P=n\pi$. On every area-null Borel set away from the protected marks and $A$ it has zero variation. On sets of zero length away from the protected marks it has zero variation even at $A$.
* Suppose the diagonal pressure is nonzero and $S$ is $C^5$ near its spatial support. Let $\gamma$ be any of its [closed component curves](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#smooth-mixed-pressure-forces-closed-curves-crossing-both-support-levels). If the distinct-pair force gives zero mass to $\gamma$, then
$$
                        \mathcal H^1(A\cap\gamma)>0.                    \tag{1}
$$
  With $C^6$ regularity there is an entire open subarc in $A$. On some open subarc either the upper direction is tangent everywhere, or the area floor is approached everywhere as well. The two limiting tests at a position can use different subsequences.
* In the case of only distinct-pair pressure, if its spatial support is area-null, $A$ meets that support in positive length.

Thus under these hypotheses a single limiting pose carries a joint restriction over more than one point. The assertions do not impose smoothness on arbitrary limits, eliminate the exceptional cases, or assert that the upper directions are limits of maximizing directions on a fixed material circle.

## Selecting only the active strain and area conditions

Retain the exact scalar optimization $P(X)-cR$ in [the earlier proof](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#a-linear-price-for-reach), including its initial sphere, protected flag and terminal penalty. The notation $P$ without a movie argument below denotes the vector measure. In the finite-field selection argument there, use the same near-active normal chords and marked-point tests. Replace the absolute derivative test by two one-sided tests
$$
 w\cdot DW(x)w<\varepsilon,\qquad
             -P_T(x):DW(x)<\varepsilon,                               \tag{2}
$$
where $P_T=I-n\otimes n$. Impose the first test only on material directions with squared speed at least $1+E_j-1/m$, using their normalized images $w$. Impose the second only when $J\le1+1/m$. Use the same $\varepsilon$ for the sum of norms on the protected points.

For precision, if every pose of all sufficiently late movies has one of a fixed finite list of successful fields for some fixed $m$, shrink all three active windows by half, relax the right sides of (2) to $2\varepsilon$ and the test on the normal quotient from $-50$ to $-40$. Compactness and the closed protected flag allow a continuous convex combination in time. The initial pose has a uniform gap in the reach and upper tests, so we can choose the zero field on a neighborhood of time zero. Use the same cutoff $\beta$ as before, one whenever the combined field is nonzero, and apply the ambient perturbation of size $s$ followed by scaling by $1+8\varepsilon s\beta$.

Indeed, on the first window the factor on squared speed before scaling is at most $1+4\varepsilon s+O(s^2)$. On the second window the area factor is at least $1-2\varepsilon s-O(s^2)$. The scaling gives $E_{\rm new}\le E_j+30\varepsilon s$ and $J_{\rm new}\ge1$ for small $s$. Where the field is zero, the scaling alone preserves the latter inequality. Outside a window the fixed gap pays for the bounded changes, since $s$ can be chosen after the list and $m$. The reach calculation, protected terminal estimate, polynomial approximation and strict decrease of the priced objective are unchanged. This contradiction allows the same extraction of one sequence of poses, with the modified tests.

Passing to limits of the near-active data as $m\to\infty$ gives subsets of the sets $\mathcal A,\mathcal B$ defined above. As in the earlier argument, no smooth field can obey the resulting strict tests simultaneously. Separation with the one-sided inequalities yields
$$
 \int\mathcal L_W\,d\Lambda
       =\int_S DW:d\Sigma+\sum_{z\in M} b_z\cdot W(z),\qquad
          \Sigma=P_T\rho-U,\qquad
          U=\int w\otimes w\,\delta_x\,d\alpha(x,w).                    \tag{3}
$$
Here $\Lambda$ is again a probability on the limiting normal data, $\rho\ge0$ is a measure on $\mathcal B$, $\alpha\ge0$ is a measure on $\mathcal A$, and $M$ is the set of protected marks or the empty set. Indeed each unbounded negative direction of (2) forces the corresponding separating coefficient to be nonnegative. The reach coefficient cannot be zero as all remaining test coordinates range over a neighborhood of zero. Averaging over the half-turns again allows arbitrary ambient fields. Even if a near-active test set is empty it can be dropped, with zero measure in (3).

## The normal measure at low regularity

For the diagonal part of $\Lambda$ let $\Lambda_\sigma,\mu_\sigma,\nu$ have the meaning in [the scalar formulation and translated signed-distance estimates](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md). All those estimates apply to (3) since both indices of $\Sigma$ are tangential. The full left side of (3) is
$$
             \int_S W\cdot n\,d\pi,\qquad
    \pi=\nu+R^{-2}(\mu_+-\mu_-)+\pi_{\rm diam},                         \tag{4}
$$
where $n\pi_{\rm diam}$ is the distinct-pair force of formula (6) in [the original variation](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#shrinking-chords). These contacts must be diameters by the no-arc assumption and therefore contribute only normal values.

For a direct verification, in the cited scalar formula apply $\sigma H_\sigma$ to $n_\tau\cdot W$ with $n_\tau=\nabla d_\tau$ the unnormalized mollified signed distance gradient. The two limits in (6) of the translated estimates give, in $L^1(\Lambda_0)$,
$$
 \sigma H_\sigma(n_\tau\cdot W)\longrightarrow
    \sigma n\cdot D^2 W[v,v]+
 \frac{n\cdot DW n-2v\cdot DW v}{R}-\frac{\sigma}{R^2} n\cdot W .
$$
This is the desired diagonal integrand less its last normal term. Uniform convergence on the right side of the scalar formula proves (4).

By (3) and (4) the divergence of every row of $\Sigma$ is a measure. Hence $|\Sigma|$ vanishes on $\mathcal H^1$-null sets by the [projection argument](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#a-measure-identity-and-its-projections). Moreover, away from $M$,
$$
                              |\pi|\le C|\Sigma| .                      \tag{5}
$$
For this test (3) with $W=f n_\tau$, supported off $M$. The term differentiating $f$ tends to zero by tangentiality, and the other term is bounded by $C\int |f|\,d|\Sigma|$.

On an open patch off $A$ the measure $\Sigma$ is $P_T\rho$. Here $\rho$ is absolutely continuous with respect to area. In fact pass to a local graph and project the measure onto its horizontal coordinates $y$. Write $D(y)$ for the horizontal two by two submatrix of $P_T$, Lipschitz and uniformly positive definite on a smaller chart. Testing with horizontal vectors depending only on $y$, and cutting off normally, shows that the distributional divergences of the rows of $D\rho$ are measures in these coordinates. Approximate each column of $D^{-1}$ locally uniformly by smooth columns with uniformly bounded first derivatives. Use each such column times a smooth scalar test in the divergence equations, and pass to the limit in the term differentiating the scalar test. This bounds the action of each partial derivative of $\rho$ by the supremum norm of that test on compact subcharts. Hence each partial derivative is a measure. Equivalently the mollified, locally cut off measures have uniform $L^1$ bounds on both values and first derivatives. They are precompact in $L^1$ by the translation estimate, proving the assertion. Together with (5) this proves both null-set conclusions.

## Restricting to one closed component

On a $C^5$ component use the notation $s,t,w,\kappa,F,G,m,b,c$ of [the curve calculation](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#the-transverse-and-tangential-equations). In particular $w$ here is transverse to the curve within the tangent plane. On this component the diagonal scalar force in (4) equals
$$
             (F'-2\kappa G)'+R^{-2}F .                                \tag{6}
$$
Both $F,G$ have $C^1$ densities by formula (11) there, since the carrier arc is $C^2$ and $bc$ stays away from zero. The first term in (6) is the derivative of a continuous function, so it has no atoms as a measure. This also covers the marked points, without needing to identify their force coefficients.

The diagonal force on **each** component is nonzero. Use a smooth cutoff supported away from all other components and equal to one near the chosen component. For the diagonal part alone test with this cutoff times $W(x)=x$. Formula (3) of the original variation is $-1/R$ at every such diagonal datum. Thus
$$
 \int_\gamma (x\cdot n)\,d(\pi-\pi_{\rm diam})
                    =-\frac{\mu_+(\gamma)+\mu_-(\gamma)}{R}<0.
$$
If the distinct-pair force has zero mass there, (5) and the area-null assertion prove (1).

With $C^6$ smoothness the implicit carrier arc is $C^3$. Formula (11) gives $C^2$ densities for $F,G$, so (6) has a continuous density and is nonzero on an open subarc. Shrink it off the finite marked set. The area-null assertion and closedness of $A$ put the entire subarc in $A$.

To refine the direction statement, $\Sigma$ restricted to any such curve has both indices tangent to the curve. Indeed take a local $C^1$ defining function $r$ with surface gradient nonzero and orthogonal to the curve. For smooth $V$ test the measure divergence equation with $\delta h(r/\delta)V$, where $h$ is smooth compactly supported with $h'(0)=1$, and let $\delta\downarrow0$. A cutoff restricts to the defining patch. The value tends uniformly to zero. The derivative term tends by dominated convergence to the contraction of $\Sigma$ on the curve with the transverse gradient and $V$. This gives zero transverse row, and symmetry gives zero transverse column. $C^1$ tests suffice by smooth approximation. If the subarc lies in $\mathcal B$ we have the second stated possibility. Otherwise shrink to an open subarc missing $\mathcal B$. Here $\Sigma=-U$. Positivity and the zero transverse row force the upper directional measure on the curve to be carried by its tangent line. Every relatively open interval there has nonzero $|\Sigma|$ by (5) and the nonvanishing density. The tangent line therefore occurs among the directions of $\mathcal A$ at every point by compactness. One may include both orientations since material tests include $u$ and $-u$.

Finally in the case of only distinct pairs we have $\pi=\pi_{\rm diam}$, nonzero by testing with $W(x)=x$ on the whole sphere. The protected points cannot occur at these contacts by the axial separation in [the earlier proof](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#antipodal-contacts-on-empty-balls). If the support is area-null, both null-set properties above force its intersection with $A$ to have positive length.

## A directional support inequality and the exposed inner centers

Here are additional conclusions under an explicit condition on the *limit*. As before assume there is no nontrivial arc on a tangent empty ball. For a symmetric positive definite matrix $L$ and a constant vector $b$ suppose
$$
           n(x)\cdot(L(x-Rn(x))+b)\ge0\qquad (x\in S).                  \tag{7}
$$
We will use the strict version when excluding diameters. This condition is relevant to the [actual 75.4 ppm movie](./R940-the-three-measurement-regions-at-75-4-ppm-are-separated-from-all-sharp-reach-events.md), where $L=\operatorname{diag}(1,1,.0491648)$ and $b=0$ give the strict version even at radius $.30$ and hence at its sharp whole-motion radius. We have not shown that a sequence minimizing the priced objective retains this condition.

First, (7) precludes the closed curves in the smooth case directly. Write $B=x-Rn(x)$ and $C=x+Rn(x)$. In the [curve formulas](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#geometry-along-each-component), $B$ is regular with unit tangent $e_1$ and curvature vector $n/(2R)$. Integrate the derivative of $(LB+b)\cdot e_1$ in its own arclength $s_B$:
$$
       \int\left(e_1\cdot Le_1+\frac{n\cdot(LB+b)}{2R}\right)ds_B=0.
$$
Thus each such component would require
$$
               \min_\gamma n\cdot(LB+b)\le -2R\,\lambda_{\min}(L).      \tag{8}
$$
The other center curve similarly has $\max_\gamma n\cdot(LC+b)\ge2R\,\lambda_{\min}(L)$. These weighted statements use the curvature vector, so self-intersections of one center curve cause no problem.

Now suppose (7) is strict. This excludes all diameter contacts. Indeed both $n\cdot(LB+b)$ and $n\cdot(LC+b)$ are then positive, whereas the two normals of a diameter contact are opposite and its center is common to them. A shorter distinct pair is already excluded by the no-arc hypothesis. In particular $B$ is injective on $S$. All pressure must be on shrinking chords. Write $K=\operatorname{supp}(\mu_++\mu_-)$ as in the closed curve result, with **no additional smoothness** assumed.

One minor refinement in (3) will be used. In the selection and separation argument replace the absolute marked-value test by the two signed upper tests
$$
                       \frac{z}{|z|}\cdot W(z)<\varepsilon,\quad z\in M .
$$
Indeed the first derivative of the marked half-chord is the average of these two outward components. Only an upper bound is needed to preserve the terminal penalty estimate. The finite-field remainder in this expansion is uniform since protected pairs have positive separation. The same averaging, shrinking of test windows and separation therefore work with $b_z=-c_z n(z)$, $c_z\ge0$. Here $n(z)=z/|z|$ at a protected axial foot. Its normal is axial by the fixing half-turn, and the axis has exactly its two opposite intersections with the sphere, so the outward side points away from the origin. The preceding conclusions still hold for these choices.

For any vector $q$ set $f(y)=y^T L y/2+q\cdot y$. Assume
$$
        v\cdot Lv+\frac{n(x)\cdot(LB(x)+q)}{2R}>0
                \quad(x\in K,\ v\in T_x S,\ |v|=1).                  \tag{9}
$$
In particular (9) holds for all $q$ sufficiently close to $b$. If $f(B(x))$ has a unique maximizer $x_*$ on $K$, then **every neighborhood of $x_*$ has positive mass for the positive part of $\pi$**. Consequently if $K$ has zero area, each such neighborhood meets $A\cap K$ in positive length. In particular $x_*\in A$. If there are several maximizers, at least one satisfies these conclusions. This last assertion for nonunique maximizers concerns one point of the maximizing set.

To prove this, write the [two-center identity](./R940-the-two-signs-of-limiting-curvature-pressure-have-the-same-support-unless-there-is-a-circular-arc.md#separate-tests-at-the-two-centers) using (4). For a function of $C,B$ it gives
$$
 \begin{split}
  \int (4R^2 L_B\Psi+\Psi)\,d\Lambda_+
       +\int(-4R^2 L_C\Psi-\Psi)\,d\Lambda_-
       &=R^2\int\Psi\,d\pi,\\
     L_B\Psi&=\Psi_{BB}[v,v]+n\cdot\Psi_B/(2R),\\
     L_C\Psi&=\Psi_{CC}[v,v]-n\cdot\Psi_C/(2R).
 \end{split}                                                          \tag{10}
$$
The measure $\pi$ is supported on $K$, by (4) and the absence of distinct contacts. In an arbitrary open neighborhood of $x_*$ take a smaller neighborhood $V$ where $|C-C_*|<R/4$, $C_*=C(x_*)$. Use a smooth cutoff $0\le\chi\le1$ of the second argument $B$, identically one near $B(x_*)$, such that $B^{-1}(\operatorname{supp}\chi)\cap K\subset V$. This is possible by compactness and injectivity. Put
$$
        \psi(C)=1-|C-C_*|^2/R^2,\qquad
        \Psi(C,B)=\psi(C)\chi(B)\exp(t f(B)).
$$
On $V$ we have $\psi>0$ and
$$
             -4R^2 L_C\psi-\psi
                 =8-4\,n\cdot(C-C_*)/R-\psi>0.
$$
Thus the second integrand in (10) is nonnegative on the support. Where $\chi$ is identically one the first integrand is at least $\psi\exp(t f(B))$ by (9) and the nonnegative square in the exponential second derivative. On the rest of the support it is bounded below by $-D(1+t^2)\exp(t(a-\delta))$ for some $\delta>0$, $a=f(B(x_*))$, because the maximum is unique and the cutoff equals one on a neighborhood of it. On a smaller neighborhood with $f(B)>a-\delta/2$ we have positive $\mu_+$-mass by equality of the two supports. Hence the left side of (10) is positive for large $t$. The test on the right is nonnegative on $K$ and vanishes on $K\setminus V$. This proves the positive-mass assertion.

For the remaining claim, the signed marked multipliers and the same normal test as in (5) give
$$
                  \left|\pi+\sum_{z\in M} c_z\delta_z\right|
                               \le D'|\Sigma|.
$$
In particular $\pi^+$ cannot charge the marks or any length-null set. The area-null assertion off $A$ now proves the conclusion in every neighborhood. Finally the function $q\mapsto\max_{x\in K}(B(x)^TLB(x)/2+q\cdot B(x))$ is convex and Lipschitz. At every differentiability point all maximizing $B$ values agree, so the maximizer is unique by injectivity. Approach a given $q$ satisfying (9) by such points, use the uniform strictness of (9), and pass to a converging subsequence of maximizers. The property of belonging to the closed support of $\pi^+$ passes to its limit. This proves the assertion for arbitrary maximizing sets.

## At any differentiability point charged by the diagonal force, a genuine principal curvature must saturate

There is a distinction between the limit of nearly critical small chords of the approximating surfaces, the limit of nearly critical small chords of $S$, and the shape operator of $S$ at the point itself. Here is a statement about the last quantity. Retain the no-arc hypothesis of (4) and write
$$
          \pi_0=\pi-\pi_{\rm diam},\qquad \mu=\mu_++\mu_- .
$$
For $|\pi_0|$-almost every $x$ where the normal is differentiable in graph coordinates, the shape operator at $x$ has norm exactly $1/R$. This includes possibly singular parts of the measure, without assuming absolute continuity.

Indeed let $x$ be such a differentiability point with shape norm strictly less than $1/R$. Center graph coordinates at $x$ with $z$ axis along $n(x)$. Write
$$
  z=u(y)=\tfrac12 y^T T y+o(|y|^2),\qquad
             Du(y)=Ty+o(|y|),\qquad \|T\|<1/R.
$$
The tangent normal derivative gives this expansion, and the curvature bound follows from the two-sided normal chord estimate. For $f(y,z)=z-\tfrac12 y^T T y$ one has throughout $S\cap B_r(x)$
$$
          |f|=o(r^2),\qquad |D_v f|=o(r),\qquad
                 \sigma H_\sigma f\ge c>0
$$
uniformly for unit tangents and both signs. The last inequality follows from $n\cdot Df\to1$ and the strict gap for $T$.

Use the scalar identity
$$
            \int h\,d\pi_0=
      \sum_\sigma \int \sigma(H_\sigma h+h/R^2)\,d\Lambda_\sigma          \tag{11}
$$
with $h=f\chi_r$, where $0\le\chi_r\le1$ equals one on $B_{r/2}(x)$, is supported in $B_r(x)$, and has ambient derivatives bounded by $C/r,C/r^2$ respectively. The two cutoff terms in $H_\sigma h$ cost $o(1)$ by the estimates just made. Hence with $\epsilon(r)\to0$,
$$
 \mu(B_{r/2})\le\epsilon(r)\left(\mu(B_r)+r^2|\pi_0|(B_r)\right).        \tag{12}
$$

For clarity this estimate can be used at measure points without assuming a bound on the area density of $|\pi_0|$. Almost everywhere for $\lambda=|\pi_0|$ there are arbitrarily small dyadic radii $r$ with
$$
        \lambda(B_{2^j r})\le 2^{3j}\lambda(B_r)
                 \quad(0\le j,\ 2^jr\le r_0),                         \tag{13}
$$
and $\lambda(B_r)/r^3\to\infty$ along those radii. In fact the dyadic ratios are unbounded almost everywhere. The subset with a uniform upper bound at all small dyadic radii can be covered by $O(r^{-2})$ balls centered there of radius $r$ in finitely many Lipschitz graphs, so is null. Use successive record values of the ratios from coarse to fine. We may also assume by differentiation of signed measures that the minority sign in $B_{2r}(x)$ has mass $o(\lambda(B_{2r}))$.

Fix any $0<\eta<2^{-6}$ and choose a dyadic $r_0$ with $\epsilon(s)\le\eta$ for $s\le r_0$. Apply (12) on successive radii from $2r$ out to $r_0=2^m r$, for $r$ as in (13). This gives
$$
 \frac{\mu(B_{2r})}{r^2\lambda(B_r)}
 \le \frac{\eta^{m-1}\mu(B_{r_0})}{r^2\lambda(B_r)}
                +\sum_{j=2}^m\eta^{j-1}2^{5j}.
$$
The first term tends to zero for fixed $\eta,r_0$. The sum tends uniformly to zero as $\eta$ tends to zero. Thus the ratio tends to zero along the record radii. On the other hand testing (11) with $\chi_{2r}$ yields
$$
   (1-o(1))\lambda(B_r)\le
     \left|\int\chi_{2r}\,d\pi_0\right|\le C r^{-2}\mu(B_{2r}),
$$
where the lower bound uses (13) and the sign differentiation property. This contradiction proves the asserted concentration. Equivalently the diagonal force charges no set of normal differentiability points having strictly subcritical curvature.

### Consequence off the upper strain set

On an open patch missing $A$ and the protected marks, assume there is no distinct-pair force there. In local connected charts the measure $\rho$ has the form $a\,dA_S$ with a nonnegative **constant** $a$. To verify this, the earlier area argument first gives a locally integrable density. Test (3) with tangent fields in the chart. This is legitimate for a Lipschitz graph frame times smooth compactly supported scalar coefficients. Extend in the vertical variable with a cutoff and smooth in horizontal variables, using bounded first derivatives, almost everywhere convergence of those derivatives in chart coordinates, and the already proved absolute continuity. The left side is zero by normality. In chart coordinates the tangential divergence is $J_S^{-1}\partial_i(J_S W^i)$ with $J_S$ the positive graph area factor. Take $W^i$ to be the chosen scalar test divided by $J_S$ in one coordinate and set the other component to zero. This gives zero distributional derivatives of the density.

Testing normally now gives
$$
                    d\pi_0=-a(k_1+k_2)\,dA_S
$$
on this patch, with shape operator $-Dn$. If $a>0$, the result above forces at area almost every point
$$
          k_1+k_2=0\qquad\text{or}\qquad
                   \max(|k_1|,|k_2|)=1/R .                             \tag{14}
$$
In particular if some open region of this patch carries positive diagonal force, a positive-area subset there has all of $k_1+k_2<0$, $\min(k_1,k_2)=-1/R$ and $\max(k_1,k_2)<1/R$. The last conclusion uses the signed force, not its total variation. The opposite signs apply to negative force. These claims make no openness assertion for either phase of (14).
## Testing each sign alone

Let $Y_\sigma(x)=x-\sigma Rn(x)$, so $Y_+=B$ and $Y_-=C$. For each smooth ambient vector field $W$ the following independent identities hold under the hypotheses of (10):
$$
 \int n(x)\cdot W(Y_\sigma(x))\,d\pi(x)
 =
 \int\left(4\sigma n\cdot D^2 W[v,v]
      +\frac{2}{R} n\cdot DW n-\frac{4}{R}v\cdot DWv\right)d\Lambda_\sigma .
                                                                            \tag{15}
$$
The ambient derivatives on the right are evaluated at $Y_\sigma(x)$. Indeed take
$\Psi(C,B)=(C-B)\cdot W(Y_\sigma)/(2R)$
in (10). For the other sign the dependence on the moving variable is affine. Its drift term cancels the zeroth-order term exactly. Differentiating in the first sign's moving variable gives (15). The identity uses the same $\pi$ for each sign, even when their projected measures are singular relative to one another. It could also be obtained without (7) by using $\pi_0$ instead of $\pi$.

### What a one-sided gap implies locally

Suppose as before that there are no arcs and (7) is strict, so both center maps are injective. Fix $x\in K$. Suppose the normal is differentiable there and
$$
                          \max_i \sigma k_i(x)<1/R .                    \tag{16}
$$
Then every neighborhood of $x$ has positive $(\sigma\pi)^+$-mass. This assertion allows the opposite curvature to saturate. We give a quantitative local estimate.

Work in graph coordinates at $x$. By (16) choose a small $\delta>0$ so the sphere of radius $R+\delta$ centered at $p=x+\sigma(R+\delta)n(x)$ lies locally strictly on the indicated side of the surface, except for contact at $x$. This follows by the second-order expansion at $x$. For $y$ near $x$ the open ball centered at $Y_\sigma(y)$ of radius $R$ lies on the other side. Thus
$$
          h(z)=\tfrac12(|z-p|^2-(2R+\delta)^2)
$$
is nonnegative at $z=Y_\sigma(y)$, with equality only for $y=x$ locally. To justify the local use of the first sphere, the two closed balls for $y=x$ intersect only at $x$. For $y$ close any possible intersection must therefore be in the graph neighborhood, where their interiors are on opposite sides. A common boundary point would have to belong to the surface, hence equal $x$ by strictness, and then the common normal and side yield $Y_\sigma(y)=Y_\sigma(x)$. Injectivity gives $y=x$.

Let $m=n(x)$ and abbreviate $z=Y_\sigma(y)$, $n=n(y)$. At $y=x$ we have
$$
        D^2 h[v,v]+\frac{\sigma}{2R}n\cdot Dh= -\frac{\delta}{2R}.
$$
Use $W(z)=\sigma m\,\chi(z)e^{-t h(z)}$ in (15), cutting off to the given neighborhood by a smooth function $0\le\chi\le1$ of the moving center, equal to one near $Y_\sigma(x)$. In the region where the cutoff is identically one the integrand on the right, divided by $e^{-th}$, is
$$
  4(n\cdot m)\left(t^2(D_v h)^2
          -t\left[D^2h[v,v]+\frac{\sigma}{2R}n\cdot Dh\right]\right)
                   +4\sigma t(v\cdot m)D_v h/R .
$$
It is bounded below by $ct$ uniformly for $t\ge1$ after shrinking the neighborhood. In fact $n\cdot m\to1$ and $v\cdot m\to0$ uniformly over unit tangents. Where the cutoff varies, use compactness and strictness to bound the negative contributions by $C(1+t^2)e^{-\eta t}$ for some $\eta>0$. Thus on a sufficiently small neighborhood $V$ of $x$ on which $\chi(Y_\sigma)=1$,
$$
 ct\int_V e^{-t h(Y_\sigma)}\,d\mu_\sigma
 \le\int \chi(Y_\sigma)e^{-t h(Y_\sigma)}\,d(\sigma\pi)^+
                       +C(1+t^2)e^{-\eta t}.                            \tag{17}
$$
Here the cutoff was chosen with $n\cdot m>0$ on its preimage. Since $\mu_\sigma$ charges the neighborhood where $h<\eta/2$, the exponentially small term cannot suffice for large $t$. This proves the local assertion.

In particular, at any point satisfying (16) off the upper strain set and the protected marks, the opposite principal curvature must truly saturate on a positive-area subset of every small neighborhood. On this subset $\sigma(k_1+k_2)<0$. This follows from (17), (14) and the formula for the signed force.

There is also a useful relaxation of the area-null hypothesis in the assertion after (9). At the maximizing point selected there, suppose a neighborhood is $C^2$. Throughout its part of $K$, both principal curvatures attain their opposite bounds, by the two-sign result, so the trace vanishes there. Hence away from $A$ and the protected marks the pressure on this part of $K$ is zero by the local density calculation. The positive part does not charge marks. Every smaller neighborhood of that maximizing point must therefore meet $A\cap K$ in positive length. This only assumes local $C^2$ near the selected maximum.

The weight estimate (17) uses distance in the moving center variable. At a point satisfying (16) with opposite saturation, $DY_\sigma=I+\sigma R(-Dn)$ kills the opposite principal line. Thus (17) alone does not supply estimates at isotropically shrinking material balls strong enough to rule out that phase of (14).

## Both pressure measures avoid every strict one-sided supporting ball improvement

Keep the no-arc hypothesis and injectivity of the two center maps, for instance under strict (7). There is a stronger restriction on $\mu=\mu_++\mu_-$ itself. Suppose the surface near $x$ admits on **either** side a tangent empty open ball of radius strictly larger than $R$, with emptiness only required near $x$. The set of all such points has zero $\mu$-measure. In particular, at $\mu$-almost every point of normal differentiability **both**
$$
                          k_1=1/R,\qquad k_2=-1/R                     \tag{18}
$$
hold. No continuity of the shape operator is needed here. Recall that the force $\pi$ in (15) involves second derivatives of pressure in distributions. Statement (18) for $\mu$ does not automatically apply to $\pi$.

We prove the assertion for improvements on the positive side. For negative-side improvements reverse $n$, interchange $C,B$ and the two measures, and replace $\pi$ by $-\pi$ in (10). A slightly smaller radius still larger than $R$ can always be used to make any local ball condition strict away from its point of contact.

Fix $\delta>0$ and a compact set $E$ of points admitting such local balls of radius $R+\delta$ on the positive side. Use only sets with a common positive locality radius and strictness away from the contact, obtained by starting with balls of radius $R+2\delta$. Define
$$
 p_x=x+(R+\delta)n(x),\quad
            h_x(z)=(|z-p_x|^2-(2R+\delta)^2)/2,\qquad x\in E.
$$
For all $y$ close enough to $x$, uniformly in this set, $h_x(B(y))\ge0$ with equality only for $y=x$, by the two-ball argument preceding (17). The same uniformity follows by contradiction and compactness since the intersection of the two limiting closed balls is just their point of tangency. Also, after shrinking the uniform neighborhood,
$$
       L_B h_x(B(y))=1+n(y)\cdot(B(y)-p_x)/(2R)
                                      \le-\delta/(4R).                 \tag{19}
$$

Fix an arbitrary large $M\ge1/R^2$. First work on any nonempty compact subset $E'$ of $E$ with sufficiently small diameter, depending on $M$. Choose $x_0\in E'$ and set
$$
                     \psi(C)=1-M|C-C(x_0)|^2.
$$
On a neighborhood $V$ of $E'$ one has
$$
  \tfrac12\le\psi\le1,\qquad
                  -4R^2L_C\psi-\psi\ge 4MR^2.                         \tag{20}
$$
For example require $|C-C(x_0)|<\min(R/4,1/\sqrt{2M})$. Take $V$ small enough that (19) and the nonnegativity and equality conditions on $h_x$ hold for all $x\in E', y\in V$. Use a smooth cutoff $0\le\chi\le1$ in the $B$ variable with preimage of its support in $V$, identically one near $B(E')$. This uses the continuous inverse on the compact image of the injective map $B$.

For each $t\ge1$ take the smooth maximum
$$
      g_t(z)=\eta_t\log\!\left(\sum_{x\in E_t}e^{-h_x(z)/\eta_t}\right)
$$
over a finite nonempty net $E_t\subset E'$ such that
$$
      \left|g_t(z)-\max_{x\in E'}(-h_x(z))\right|\le 2/t^2
                          \qquad (z\in B(S)).
$$
This is possible by uniform continuity, choosing the net first to error $1/t^2$ and then $\eta_t\log |E_t|\le1/t^2$. In $V$, $L_Bg_t\ge\delta/(4R)$ by (19) and the nonnegative variance term from differentiating the logarithm. The gradients are uniformly bounded by the bounds for the individual branches.

Now use
$$
                \Psi(C,B)=\psi(C)\chi(B)e^{t g_t(B)}
$$
in (10). On $S$ this test is uniformly bounded and tends to $\psi(C)\mathbf 1_{E'}$. The negative-sign integrand in (10) is bounded below by $4MR^2\chi(B)e^{t g_t(B)}$ by (20). The positive-sign integrand is bounded below by $c t\chi(B)e^{t g_t(B)}-o(1)$, uniformly on the support. Indeed the only possible adverse terms come from differentiating the cutoff. By compactness $\max_{x\in E'}(-h_x)$ there is strictly negative where these derivatives are supported, and their contribution costs at most a fixed constant times $(1+t)e^{-ct}$ after decreasing $c>0$. No upper bound on the Hessian of the smooth maximum is needed.

The bounded right side of (10) first gives $\mu_+(E')=0$. Taking the limit after dropping the nonnegative part of the positive-sign estimate gives
$$
                        4M\,\mu_-(E')\le\pi^+(E').                     \tag{21}
$$
The constant $4M$ does not depend on the small diameter chosen for each piece. The inequalities extend by inner regularity to Borel subsets of $E$ of this diameter. Partition $E$ into finitely many disjoint such pieces and add, obtaining $4M\mu_-(E)\le\pi^+(E)$ and $\mu_+(E)=0$. Let $M\to\infty$. Finally use a countable union over rational $\delta$ and locality radii. For instance the local closed-exterior condition for the larger ball of radius $R+2\delta$, imposed for points at distance strictly less than a fixed radius from $x$, defines a closed subset of $S$ by continuity. Such sets suffice and are compact. This proves the pressure assertion, and (18) follows from the one-sided Taylor test (16).

Consequently any positive upper-strain-free area phase obtained from (17) with $\sigma(k_1+k_2)<0$ is carried, up to area-null subsets, by points at which the **pressure** $\mu$ has zero mass. That statement means the set of differentiability points of this phase is $\mu$-null. It leaves open a nonzero density for the **force** $\pi$ there.
