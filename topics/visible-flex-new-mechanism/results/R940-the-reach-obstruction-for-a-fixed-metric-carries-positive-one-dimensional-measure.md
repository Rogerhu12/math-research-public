# A reach obstruction carrying positive one-dimensional measure

**Proved.** Use the single rational initial sphere $H$, initial diameter $D$, metric $g$, two marked labels and the three half-turns from [the fixed-initial construction](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md). In particular the initial shape has reach greater than $.29874$. Write
$$
 R_- = .298647,\quad R_+ = .29873,\qquad
 d(X)=\frac{L(H)-L(X_1)}D,\qquad
 L(F)=\frac{|F(p)-F(-p)|}{2}.
$$
Consider all polynomial movies of equivariant embeddings with
$$
     X_0=H,\qquad J\ge1,\qquad E=\max_{t,x}(\lambda_t(x)^2-1)\le.00032,
             \qquad\min_t\operatorname{reach}(X_t)\ge R.
$$
Here $R$ is in $[R_-,R_+]$. As before $E$ is exactly the full spectral error. Introduce the penalty and its optimal value
$$
        P(X)=E+100(.3001-d(X))_+,\qquad
        A(R)=\inf_X P(X).
$$
The following is an alternative.

1. There are such movies with $R=R_-$, $d(X)\ge.30009$ and $E$ arbitrarily small.
2. For some $c>0$ there are radii $R_j\to R\in[R_-,R_+]$ and movies $X^j$ such that
$$
 P(X^j)-cR_j\longrightarrow
       \inf_{s\in[R_-,R_+]}\{A(s)-cs\},
 \qquad d(X^j)>.30009,\qquad \liminf E(X^j)>0 .
$$
There are single poses $F_j$ in these movies with a limiting surface $S$ of reach $R$ having the following property. Let
$$
 Q_S(x,y)=2\frac{|n(x)\cdot(y-x)|}{|y-x|^2},\qquad x\ne y\ \text{on }S .
$$
The set of points $x$ for which there exist $x_i\to x$ and partners $y_i\ne x_i$ on $S$ with $Q_S(x_i,y_i)\to1/R$ has positive $\mathcal H^1$ measure. The partners can approach the same point. All these limiting events can also be approached by chords of $F_j$ by a diagonal subsequence.

In the second alternative a more specific conclusion holds. Either the limiting sheet contains a circular arc of radius $R$ on an empty tangent ball, or an active measure from the proof below carries nonzero second-order moments at shrinking chords, or it carries a nonzero normal force from pairs at distance $2R$. In the last two cases the indicated nonzero measure or moment has a nonzero absolutely continuous scalar projection after smooth localization.

This goes beyond a single approaching extremal chord. The minimizing problem has been modified by a terminal penalty and a linear price for reach. The conclusion here does not assert that the entire active set also carries upper strain. See [the spatial coincidence result](./R940-highest-stretch-and-an-almost-active-normal-chord-must-meet-on-a-large-displacement-sphere.md) for a different minimizing sequence. Nor does the argument exclude the reach obstruction or establish $C^2$ convergence of a movie. In alternative 1 the uniform image-distance conclusion holds by the same compactness argument for $H$, and $R_->.1D$.

## A linear price for reach

The fixed-initial polynomial seed gives $A(R)<.00031$ on the full interval. We may and do choose the small perturbations in that construction with
$$
                  L(H)>.896483+.29874 .
$$
Indeed before approximation the final opposite half-chord is at least the reach $.298749$. At either axial foot the tangent is perpendicular to the axis by the fixing half-turn. The normal chord inequality applied to the opposite axial foot therefore gives the stated comparison. The verified half-chord difference gives strict room for this choice.

Suppose alternative 1 fails. Every sufficiently good competitor for $A(R)$ satisfies $d(X)>.30009$, and $E$ is bounded away from zero on these competitors by the failure of alternative 1. We claim $A$ is strictly increasing. If $R_1<R_2$ and their values agree, take movies approaching the infimum at $R_2$ and apply the [equivariant descent proof](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md#proof-of-the-reach-alternative) at $R_1$. Concretely, pass to a subsequence with $E_j\to\bar e>0$. Choose $h_j\downarrow0$ so that both $|E_j-\bar e|$ and $P(X^j)-A(R_2)$ are $o(h_j^2)$. In the proof use $u^2=1+\bar e$ and the uniform allowance $R_2-R_1$. The tests and planar-limit argument require only this speed convergence. The resulting changes reduce $E$ by a fixed positive multiple of $h_j^2$ and decrease the terminal half-chord. The last polynomial approximation can cost $o(h_j^2)$ in $P$ by continuity. This contradicts the value at $R_1$.

Choose two interior radii $r_1<r_2$ and $c>0$ so small that $A(r_2)-cR_+>A(r_1)-cr_1$. Take an approximating sequence for the infimum of $A(s)-cs$, with corresponding movies also approaching that infimum. We may take $R_j<r_2$. Pass to a converging subsequence of radii. No continuity of $A$ is used. This gives the numerical assertions in alternative 2. The proof below shows that some limiting pose must have many active points.

## A single limiting pose and the first variation of the normal chord

For any pose write $S_j$ for its image, with unit normal $n$. Use ordered pairs $x,y$ on it with $x\ne y$, and write $v=(y-x)/|y-x|$, $\sigma=\operatorname{sgn}(n(x)\cdot(y-x))$. Only nearly active quotients will be used for $\sigma$. For a smooth ambient vector field $W$, vary by $x\mapsto x+sW(x)$. The derivative of $Q$ is
$$
 \mathcal L_W=
 \frac{2\sigma\, n(x)\cdot[W(y)-W(x)-DW(x)(y-x)]}{|y-x|^2}
 +Q\{n(x)\cdot DW(x)n(x)-2v\cdot DW(x)v\}.                            \tag{3}
$$
Indeed the changed normal is the normalized inverse transpose of $I+sDW(x)$ applied to $n(x)$. At a shrinking chord the first term extends to $\sigma n(x)\cdot D^2W(x)[v,v]$. Use triples augmented by $v,\sigma,Q$ and take closures. Formula (3) is continuous on these augmented data for fields in $C^2$. The expansion has uniform remainder $O(s^2)$ for any family of fields with bounded spatial $C^2$ norms on the fixed ambient ball and $Q$ bounded below away from zero. To see this before division, write the new normal numerator as the old one plus $s$ times the inverse-transposed normal applied to the second-order Taylor remainder of $W$, and divide by the length of the inverse-transposed normal. The remainder is bounded by $C|y-x|^2$. Away from the nearly active window the corresponding absolute-value quotient changes by at most $C|s|$.

All images lie in a fixed ball by equivariance and the speed bound. On any sequence of individual poses a subsequence converges uniformly as maps and in Hausdorff distance as images. The maps are uniformly Lipschitz and the chord projection estimate from the [initial isometry argument](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md#a-fixed-initial-metric-with-no-hidden-symmetries) gives uniform local inverse Lipschitz bounds. For clarity the limiting image is an embedded $C^{1,1}$ surface. On balls of a uniform radius the signed distance functions have Hessian norm bounded by $2/R_-$ close to the sheet, by the tube formula. Thus local tangent graphs on a uniform smaller ball have uniform $C^{1,1}$ bounds and converge after subsequences in $C^1$. There is one sheet in each such graph box by strict monotonicity of signed distance in the local normal direction. These graphs cover the limit. Normals converge locally uniformly after orientation choice. The chord inequalities pass to the limit, giving reach at least $R$ by the nearest point criterion. The half-turns remain symmetries, and a spatial axis meets the limit exactly in the two images of its two fixed labels, by equivariance and the inverse bounds.

Temporarily restrict fields to be equivariant. Let
$$
 b_S(W)=\sup_{x\in S,\ w\in T_xS,\ |w|=1}|w\cdot DW(x)w|.
$$
Set $L_*=.29880$. If the marked half-chord on a pose is at least $L_*$, call its two axial images protected. Otherwise protect no point. For a converging sequence of poses also pass to a constant choice of this flag, and use the corresponding set $M$ of limit marks. A protected limiting pair is always separated by more than $2R$. An unprotected terminal pose has its penalty zero with uniform slack, since
$$
 L(H)-L_* > .3001D .
$$

There are single poses from a subsequence, and a nonempty compact set $\mathcal C$ of limiting active data on their limit $S$, with the following property. No smooth equivariant $W$ satisfies simultaneously
$$
 b_S(W)+\sum_{z\in M}|W(z)|<\varepsilon,\qquad
 \max_{\mathcal C}\mathcal L_W<-50,                                    \tag{4}
$$
where $\varepsilon>0$ is a sufficiently small fixed constant. In $\mathcal C$ the data come from quotients on the approaching sheets, $Q\to1/R$. The limiting pairs may be distinct or coincident.

Here is the selection argument. Take a countable $C^2$-dense family of smooth equivariant fields on a slightly larger ball, for example restrictions of polynomials averaged over the group. If there are arbitrarily large indices with a pose admitting none of the first $m$ fields with the two strict tests for that pose, the second imposed on all pairs with $Q\ge1/R_j-1/m$, take one such index for each increasing $m$. The closed sets of augmented data have a Hausdorff convergent subsequence by compactness. They are nonempty for large $m$ since we include the zero field. Passage to the limit and density give (4). All these data are group invariant.

Otherwise for some fixed large $m$ each pose for all sufficiently large $j$ has such a field in the finite list. The same conclusion for a larger $m$ follows by retaining that field. Choose the fields continuously in time by taking a partition on neighborhoods where the tests persist with $2\varepsilon,-40$ and $1/(2m)$ in place of the three tolerances. Indeed the augmented near-active sets including limits at the diagonal are upper semicontinuous for an individual smooth movie. For diagonal tests use the second fundamental form in the limiting direction. The protected flag is closed, so the marked-point requirements persist as well after this relaxation. The field tests are convex. We can choose the zero field for a time interval near zero and have no near-active tests there by the fixed initial strict reach. Take also a continuous scalar cutoff $\beta(t)$ equal to one on the support in time of all nonzero fields and zero near time zero.

Apply the fields with a small fixed $s>0$ and then multiply by $1+8\varepsilon s\beta(t)$. The smallness threshold on $s$ is uniform because the list is finite and no time derivatives are used. The ambient maps preserve embeddings. Every original nearly active quotient decreases by at least $30s$ before expansion, by (3), and the others have the fixed gap $1/(2m)$. Since $R_-^{-2}<12$, all quotients are at most $1/(R_j+s)$ for sufficiently small $s$. Expansion does not decrease reach. All surface squared speeds have relative changes before expansion bounded by $4\varepsilon s+O(s^2)$. Hence $J\ge1$ is preserved and $E$ increases by at most $30\varepsilon s$. On a protected terminal pair the half-chord increases by at most $(2+8L_{\max})\varepsilon s+O(s^2)$ for a fixed upper bound $L_{\max}$ on $L$ (take it greater than one). For unprotected terminal pairs the penalty stays zero by the fixed gap. Thus $P$ increases by at most $C\varepsilon s$ for a constant fixed by $H$ and the thresholds, taking $s$ small after fixing the list. Choose $\varepsilon$ first so $C\varepsilon<c/4$. The upper cap $.00032$ is strict by the initial estimate on $P$. We choose $s$ also to keep $R_j+s<R_+$. Apply the [polynomial approximation with initial map fixed](./R940-one-fixed-initial-sphere-and-a-reach-only-alternative-for-whole-motion-approximation.md#the-initial-sphere) at radius $R_j+s$, with cost in $P$ below $cs/4$. Only continuity of the penalty is needed for this approximation. This lowers $P-cR_j$ with the radius correspondingly replaced by $R_j+s$, by at least $cs/2$ uniformly, contrary to the chosen sequence. This proves (4).

## A measure identity and its projections

We can drop the restriction to equivariant fields in (4), since averaging any field satisfying the inequalities would give an equivariant one. Here the half-turns preserve the outward normals and the contact data, and the protected set is invariant. Separate the image of the linear map
$$
 W\longmapsto
 \left(\mathcal L_W|_{\mathcal C},\
 (w\cdot DW(x)w)_{x\in S,\ w\in T_xS,\ |w|=1},\
 (W(z))_{z\in M}\right)
$$
from the open convex set in (4) in the product of the two continuous-function spaces and the finite-dimensional evaluation space. The separating functional vanishes on the linear image. Orient it so it is nonpositive on the open set. Its first component is nonnegative since the first argument on that set can decrease arbitrarily. It is nonzero since the remaining coordinates range over a neighborhood of zero. By the representation of functionals on continuous functions, normalize the first component to a probability measure $\Lambda$ on $\mathcal C$. The second component gives a finite signed tangential symmetric matrix measure $\Sigma$ on $S$ by integrating $w\otimes w$. Thus with suitable signs
$$
      \int_{\mathcal C}\mathcal L_W\,d\Lambda
         =\int_S DW:d\Sigma +\sum_{z\in M} b_z\cdot W(z).              \tag{5}
$$
Both matrix indices of $\Sigma$ are tangential.

We use the following projection fact for finite measures of compact support in $\mathbb R^3$. If a matrix measure $T_{jk}=T_{kj}$ has double divergence equal to a measure plus a first divergence of measures, then $|T|$ charges no set of zero $\mathcal H^1$. More precisely for any unit $a$ and smooth multiplier $\psi$, the projection onto $a\cdot x$ of $\psi\sum a_ja_k T_{jk}$ has an absolutely continuous density in the sense that the projected measure is absolutely continuous with respect to Lebesgue measure. To see it test the distributional identity with $\psi(x)f(a\cdot x)$. The second derivative of that projected measure is a first derivative of a finite measure plus a finite measure. Integrate once in distributions, using the cumulative mass as a locally bounded primitive of a measure. The first derivative of the projection is now a locally finite measure. One more integration gives the claimed density. A compact set of zero $\mathcal H^1$ has null projection, so the restriction of the contracted measure to the entire preimage of the projected compact set integrates to zero against every $\psi$. It vanishes there. Polarization and regularity of measures prove the claim. Likewise if a vector measure has divergence a finite measure, the projection of its component in the projection direction is absolutely continuous after any smooth localization. This follows by the same argument with one derivative. A nonzero measure in either assertion has some nonzero such localized projection by testing components and smooth multipliers.

## The non-diametric contact

Define $K$ to be the set of $x\in S$ admitting the first limiting test in the statement, using actual quotients of $S$. It is closed. At a distinct active pair $x,y$ put $r=|x-y|$. Then $r\le2R$. Both points belong to a sphere of radius $R$ centered at $x+\sigma R n(x)$ whose open ball misses $S$. The sphere is tangent to $S$ also at $y$, so both points belong to $K$.

If $r<2R$, let $m$ be the chord midpoint, $z$ its nearest point on $S$, and $l=|z-m|\le r/2$. Averaging the two normal chord inequalities at $z$ toward $x,y$ gives
$$
        2Rl\le l^2+r^2/4,\qquad
        l\le R-\sqrt{R^2-r^2/4}.
$$
The reverse inequality follows since $S$ lies outside the open ball and the distance of $m$ from the center is $\sqrt{R^2-r^2/4}$. Thus $z$ is exactly the midpoint of the shorter circular arc on the sphere. Iteration and closedness put the whole arc in $S$, hence in $K$, proving the conclusion in this case.

## Shrinking chords

It remains to treat (5) when every distinct pair in $\mathcal C$ has distance $2R$. Such pairs are normal at both ends. Formula (3) there becomes
$$
                 -\frac{1}{2R^2}\, v\cdot(W(y)-W(x)).                \tag{6}
$$
On diagonal data $v$ is a tangent unit vector by the chord bound. Let $\Lambda_0$ denote the diagonal part of $\Lambda$ and use the vector-valued symmetric matrix measure
$$
                 T=\int \sigma n(x)\otimes v\otimes v\
                               \delta_x\,d\Lambda_0 .
$$
If $\Lambda_0$ is nonzero we show that it projects in the $x$ variable onto $K$ and that $T\ne0$. By (3), (5), (6), the double divergence of each matrix component of $T$ is the sum of a measure and a first divergence of measures. The projection fact then proves $\mathcal H^1(K)>0$.

Here we must distinguish the curvature seen in the approximants from curvature genuinely retained on $S$. In a tube around $S$ write $d$ for signed distance with gradient $n$ on the surface. It is $C^{1,1}$ on each smaller tube. Indeed normal coordinates $x+s n(x)$ there have Lipschitz inverse by the chord inequality, which gives the projection bound $(1-|s|/R)^{-1}$ on bands with maximal absolute height $|s|$, and the normals of the graphs are Lipschitz. Differentiating squared distance off the sheet gives $\nabla d=n\circ\pi_S$, also valid by continuity and differentiability on the sheet. At almost every graph point the normal derivative $B$ on the tangent plane is symmetric and has norm at most $1/R$. This follows by second-order Taylor expansion at differentiability points of the graph gradient in the chord inequalities. The same reasoning gives norm at most $1/R-\delta$ locally on any compact part away from $K$ for some $\delta>0$. At almost every tube point the tangential Hessian of $d$ is $B(I+sB)^{-1}$ in the parallel plane and its normal row is zero, by differentiating normal coordinates. The exceptional sets have measure zero by the Lipschitz charts and the product with the height interval.

Convolve $d$ on the interior tube against a smooth radial mollifier at scale $\tau$, writing $d_\tau$ for the result. Take $W_\tau=-d_\tau\nabla d_\tau$ times a smooth cutoff equal to one near $S$. On $S$,
$$
 W_\tau=O(\tau^2),\qquad DW_\tau=-n\otimes n+O(\tau),\qquad
 n\cdot D^2 W_\tau[v,v]=-D^2 d_\tau[v,v]+O(\tau)
$$
uniformly on tangent unit vectors. In the last equality use $D_v d_\tau=O(\tau)$, the bounded Hessian and $\|D^3d_\tau\|=O(1/\tau)$. The Hessian of $d_\tau$ on $S$ has norm at most $1/R+O(\tau)$ by the almost everywhere formula. It is strictly below $1/R$ by a fixed gap on compact subsets of $S\setminus K$ for small $\tau$.

Use $W_\tau$ in (5). The right side and the distinct-pair contribution tend to zero. On diagonal data the first-derivative term in (3) tends uniformly to $-1/R$. Hence
$$
 \int D^2W_\tau:dT
          \longrightarrow \Lambda_0(\mathcal C)/R .
$$
The upper estimates on the Hessian term force zero mass of $\Lambda_0$ over $S\setminus K$, by exhaustion by compact subsets. They also prove $T\ne0$ when diagonal mass is positive. This establishes the assertion even for cancellations of signs among the shrinking chords.

## Antipodal contacts on empty balls

Finally let $\Lambda_0=0$. Formula (6) integrated against the probability gives a vector measure $P$ supported on $K$, parallel to the normal. It is nonzero since testing $W(z)=z$ gives $-1/R$. No such contact can have a protected endpoint. If one endpoint is axial, normality forces its opposite ball endpoint onto the same axis, hence it must be the other axial label. Their distance would be $2R$, impossible by the protected lower bound.

Equation (5) gives a measure as the first divergence of each row of $\Sigma$. Thus $|\Sigma|$ charges no $\mathcal H^1$-null set. Also $|P|$ is dominated by $C|\Sigma|$ off the protected points. Indeed test (5) with $W=f\nabla d_\tau$ for smooth $f$ supported off those points and near $S$. In $DW:d\Sigma$ the term differentiating $f$ tends to zero by tangentiality, and the remaining term is bounded in absolute integral by $C\int |f|\,d|\Sigma|$. The left side tends to $\int f n\cdot dP$. Since $P$ is normal this proves the domination. Hence $K$ has positive $\mathcal H^1$ measure in this case too. For almost every unit $a$ the contraction $\Sigma a$ has variation equivalent to $|\Sigma|$, since the kernel of each nonzero matrix at $|\Sigma|$-almost every point has zero spherical measure. Apply Fubini to the density matrix. For each such $a$, the first-order projection argument for all smooth multipliers shows that $|\Sigma a|$ gives zero mass to the preimage of every Lebesgue null set on that axis. Thus $|P|$ also projects absolutely continuously on that axis. Localizing some nonzero component of $P$ by a smooth test of nonzero integral against that component gives a nonzero projection.

In all cases the presence of the indicated points of $K$ gives reach exactly $R$ by the normal chord criterion. Every distinct pair used in defining $K$ can be approximated along the converging graphs with its normals, so a diagonal choice yields the corresponding almost active pairs of the original sequence.