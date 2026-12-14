# The two signs of limiting curvature pressure have the same support unless there is a circular arc

**Proved.** Retain the limiting sphere $S$, radius $R$, unit outward normal $n$ and first variation identity (5) of [the positive length alternative](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md). In the alternative with a positive error floor, suppose that $S$ has no nontrivial circular arc on a tangent empty open ball of radius $R$. The regularity used below is $C^{1,1}$.

Let $\Lambda_\sigma$ denote the part of the diagonal measure $\Lambda_0$ with sign $\sigma=\pm1$ and write $\mu_\sigma$ for its image under $(x,v)\mapsto x$. The direction $v$ is a unit tangent at $x$. Then

$$
               \operatorname{supp}\mu_+=\operatorname{supp}\mu_- .       \tag{1}
$$

In particular a nonzero force from shrinking chords requires **both** signs, with their full spatial supports equal. Moreover the images of positive and negative mass under $x\mapsto x-Rn(x)$ and $x\mapsto x+Rn(x)$ respectively charge no $\mathcal H^1$-null sets. The argument yields a signed identity with separate testing on the two loci of centers.

This does not claim that the measures are equal or mutually absolutely continuous. It leaves open the case of both signs supported on the same set and the separate possibility of forces from chords of length $2R$.

## Scalar tests without any loss of derivatives

Put
$$
        H_\sigma f=D^2 f(x)[v,v]+\sigma R^{-1} n(x)\cdot Df(x).
$$
For a finite signed measure $\nu$ on $S$ and all smooth ambient functions $f$,
$$
             \sum_\sigma\int \sigma H_\sigma f\,d\Lambda_\sigma
                         =\int_S f\,d\nu .                              \tag{2}
$$

To see this, let $d$ be signed distance with gradient $n$ on $S$ and convolve at scale $\tau$ with a smooth radial unit-mass nonnegative kernel supported in the unit ball. In a smaller tube write $n_\tau=\nabla d_\tau$, $N_\tau=n_\tau/|n_\tau|$. On $S$,
$$
  N_\tau=n+O(\tau),\qquad DN_\tau=O(1),\qquad
       D^2N_\tau=O(1/\tau),\qquad n\cdot D^2N_\tau=O(1).
$$
The last bound follows from the unit length identity with $N_\tau$ in place of $n$ and the first three bounds.

Use $W=fN_\tau$ in the cited (5), cutting off outside the tube. On diagonal data the tested derivative is
$$
 \sigma n\cdot D^2 W[v,v]+R^{-1}
       (n\cdot DW n-2v\cdot DW v).
$$
The coefficient of $D^2 f$ tends to $\sigma$ in direction $v$, the terms differentiating both $f$ and $N_\tau$ tend to zero by $N_\tau\cdot DN_\tau=0$, and the other terms differentiating $f$ tend to $n\cdot Df/R$. The undifferentiated terms are bounded by $C|f|$. On the other side of (5) both indices of $\Sigma$ are tangential, so its derivative term in $f$ tends to zero as well. The marked-point forces cost at most $C\sup_S|f|$. Any distinct contacts have length $2R$ by the hypothesis and the [shorter arc argument](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#the-non-diametric-contact), hence give only evaluation terms by (6) there. Sending $\tau$ to zero for each fixed smooth $f$ bounds the left side of (2) by $C\sup_S|f|$. Smooth restrictions are dense in $C(S)$, giving (2).

## A local test when one sign is missing

Suppose a relatively open set of positive $\mu_\sigma$-mass misses $\operatorname{supp}\mu_{-\sigma}$. Take a compact patch $K$ in this set with diameter less than $R/10$ and a smooth ambient cutoff $\chi$ meeting $S$ only within the relative interior of $K$, with $\int\chi^2\,d\mu_\sigma>0$. We take $K$ small enough for all its points to lie in the interior of one larger graph chart and for $|n(x)-n(y)|<1/10$ there.

For $y\in K$ put $c_y=y+\sigma Rn(y)$ and $\phi_y(z)=(|z-c_y|^2-R^2)/2$. On $S$ this is nonnegative and on $K$ its sole zero is $y$, again by the shorter arc argument. Uniformly for $x,y\in K$,
$$
                  |H_\sigma\phi_y(x)|\le C\phi_y(x).                     \tag{3}
$$
Indeed the restrictions to the larger chart have uniformly bounded $C^{1,1}$ norms. For a nonnegative function of this class, squared gradient is bounded by a constant times the function on a smaller compact chart. This follows by moving a small fixed multiple of the gradient in the negative gradient direction and using the quadratic Taylor bound. In surface coordinates it gives $|\nabla_S\phi_y(x)|^2\le C\phi_y(x)$. Now $\sigma n(x)\cdot(x-c_y)<-R/2$, and
$$
 H_\sigma\phi_y(x)=1+\sigma n(x)\cdot(x-c_y)/R,\qquad
 [n(x)\cdot(x-c_y)]^2=R^2+2\phi_y(x)-|\nabla_S\phi_y(x)|^2 .
$$
These identities give (3), with no curvature derivative.

Fix a small $\ell>0$ and consider the smooth functions
$$
             b_y(z)=|z-y|^2/\ell^2-M\phi_y(z).
$$
By compactness choose $M$ so large that $b_y(x)<-1$ if $x,y\in K$ and $|x-y|\ge\ell$. Thus on $K$, $b_y(x)\le1$, and $b_y(x)\ge-1$ implies $M\phi_y(x)\le2$. At such a point
$$
                     H_\sigma b_y\ge\ell^{-2}-2C,                     \tag{4}
$$
since $H_\sigma|z-y|^2\ge1$ on $K$. As $b_x(x)=0$, a finite list of $y$ gives maximum at least $-1/4$ throughout $K$. With just this list set $f=\eta\log\sum_y e^{b_y/\eta}$. For small $\eta>0$,
$$
                  -1\le f\le2,\qquad H_\sigma f\ge\ell^{-2}-2C-1
                         \quad\text{on }K .
$$
In fact $H_\sigma f$ is the weighted mean of $H_\sigma b_y$ plus the nonnegative variance of $\partial_v b_y$ divided by $\eta$. The branches below $-1$ have exponentially small weight and their derivatives are bounded for this fixed list and $M,\ell$. Choose $\eta$ last.

Finally test (2) with $\chi^2 e^f$. The square $\chi^2|\partial_v f|^2$ generated by the exponential absorbs the cross term $4\chi(\partial_v\chi)(\partial_v f)$ at a cost at most $4|\partial_v\chi|^2$. Consequently on the support of the test within $S$,
$$
         H_\sigma(\chi^2 e^f)\ge e^{-1}\chi^2/\ell^2-C_\chi .
$$
The other sign has zero measure there. The left side of (2), multiplied by $\sigma$, tends to positive infinity as $\ell\downarrow0$, while the right side remains bounded. This proves (1).

## Translating signed distance

For almost every small ambient translation $h$, identity (2) applies with $f(z)=d(z+h)$. Indeed the Hessian of signed distance is defined and recovered by mollification at Lebesgue almost every point in the tube, with uniform bounds on smaller tubes. For almost every $h$ these properties hold for $\mu_++\mu_-$-almost every $x$ at $x+h$, by Fubini. Apply (2) first to the mollifications, then use bounded convergence.

Write $s=d(x+h)=n(x)\cdot h+O(|h|^2)$. The bounds on the almost everywhere Hessian of signed distance from [the tube calculation](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#shrinking-chords) are
$$
             -\frac{I}{R-s}\ \preceq D^2d(x+h)\preceq\frac{I}{R+s}.
$$
Also $n(x)\cdot\nabla d(x+h)=1+O(|h|^2)$ since both vectors are unit and their difference is $O(|h|)$. It follows for either sign that
$$
  B_h(x,v,\sigma)=\sigma H_\sigma[d(\cdot+h)]
                 +\sigma R^{-2}n(x)\cdot h\ \ge -C|h|^2.
$$
The integral of $B_h+B_{-h}$ over the diagonal measure is $O(|h|^2)$ by (2) since $\sup_S|d(x+h)+d(x-h)|=O(|h|^2)$. Using both lower bounds gives the stronger estimate
$$
                       \int |B_h|\,d\Lambda_0\le C'|h|^2.                \tag{5}
$$

For the unnormalized $n_\tau=\nabla d_\tau$ it follows that
$$
 \begin{split}
     D_v n_\tau+\sigma v/R&\longrightarrow0\quad\text{in }L^2(\Lambda_0),\\
     H_\sigma n_\tau+n/R^2&\longrightarrow0\quad\text{in }L^1(\Lambda_0).
 \end{split}                                                          \tag{6}
$$
For the first claim average (5) against the mollifier. This gives $\int(\sigma v\cdot D_v n_\tau+1/R)\,d\Lambda_0=O(\tau^2)$. Since $\|Dn_\tau\|\le1/R+O(\tau)$, expansion of the squared norm suffices. For the second claim average $B_h$ against the negative derivative of the mollifier in each ambient coordinate. The linear correction yields $\sigma n/R^2$ and the other term gives $\sigma H_\sigma n_\tau$, by distributional convolution with the coefficients at $(x,v,\sigma)$ held fixed. The error in $L^1(\Lambda_0)$ is at most $C\int |h|^2|\nabla\rho_\tau(h)|\,dh=O(\tau)$ for the mollifying kernel $\rho_\tau$. In particular (6) supplies the needed second directional derivatives even though $n$ itself need not be differentiable on the supports.

## Separate tests at the two centers

Write $A=x+Rn(x)$, $B=x-Rn(x)$. For all smooth functions $\Psi$ of two ambient points we obtain
$$
 \begin{split}
 4\int\left(\Psi_{BB}[v,v]+\frac{n\cdot\Psi_B}{2R}\right)d\Lambda_+
 &-4\int\left(\Psi_{AA}[v,v]-\frac{n\cdot\Psi_A}{2R}\right)d\Lambda_-\\
 &=\int_S\Psi(A,B)\,d\nu .
 \end{split}                                                          \tag{7}
$$
Use $\Psi(x+Rn_\tau,x-Rn_\tau)$ in (2). By (6) the first derivatives of its two arguments in direction $v$ tend to $(1-\sigma)v,(1+\sigma)v$, with uniform bounds. Their $H_\sigma$ images tend in $L^1$ to $(\sigma-1)n/R,(\sigma+1)n/R$. The mixed Hessian term therefore vanishes in the limit, proving (7).

Taking $\Psi$ to depend only on $B$, the positive semidefinite matrix measure
$$
                        \int v\otimes v\,\delta_B\,d\Lambda_+
$$
has double divergence equal to a finite measure plus the divergence of a finite vector measure. Its trace is $B_*\mu_+$. By the [one-dimensional projection argument](./R940-the-reach-obstruction-for-a-fixed-metric-carries-positive-one-dimensional-measure.md#a-measure-identity-and-its-projections) this trace charges no $\mathcal H^1$-null sets. The same argument using only $A$ works for $A_*\mu_-$. In particular either nonzero sign has moving centers with a nonzero absolutely continuous scalar projection after smooth localization.

A further local consequence of the first line of (6) is that on any open $C^2$ patch meeting the common support, both extremal curvatures $1/R,-1/R$ occur at **every** point of that support in the patch. Indeed signed distance is $C^2$ near compact subpatches, so $Dn_\tau$ converges locally uniformly to the true Hessian there. The corresponding eigenvalue for each sign holds almost everywhere for its projected measure, then everywhere on its support by continuity. No conclusion of this kind at a prescribed nonsmooth point follows just by continuity.

## Smooth mixed pressure forces closed curves crossing both support levels

There is a stronger conclusion if $S$ is $C^5$ near the common support $K$ in (1), still excluding nontrivial arcs on the empty balls. Suppose $\Lambda_0\ne0$. Then $K$ is a nonempty finite union of simple closed $C^2$ curves. Along each curve $\gamma$, for every fixed $p\in\mathbb R^3$,
$$
 \min_\gamma (x-p)\cdot n(x)<-R,\qquad
 \max_\gamma (x-p)\cdot n(x)> R .                                      \tag{8}
$$
The two center curves $A,B$ over $\gamma$ are regular of constant curvature $1/(2R)$ and have everywhere nonzero torsions of the same sign, after fixing ambient orientation. They need not have the same speed.

Consequently on such a smooth patch a uniform support inequality $(x-p)\cdot n(x)\ge-R$ eliminates this type of limiting pressure, provided the inequality holds throughout the common support. No uniform support hypothesis on the limiting sequence is part of the original alternative. These conclusions do not remove the separate diameter contacts or establish this regularity of the limit.

### Why the common support is locally carried by a curve

Use shape operator $-Dn$, with distinct eigenvalues $k_1>k_2$ in a neighborhood of each point of $K$. The conclusion after (7) gives $k_1=1/R$, $k_2=-1/R$ on $K$. Their differentials vanish there by the two global curvature bounds. In a local orthonormal eigenframe $(e_1,e_2)$ write $\omega(X)=\langle\nabla_X e_1,e_2\rangle$. Codazzi gives
$$
 \omega(e_1)=\frac{e_2 k_1}{k_1-k_2},\qquad
 \omega(e_2)=\frac{e_1 k_2}{k_1-k_2}.
$$
Thus $\omega=0$ on $K$. Using $d\omega(e_1,e_2)=-k_1 k_2$ there shows
$$
   (\nabla^2 k_2)_{11}-(\nabla^2 k_1)_{22}=\frac{2}{R^3}.               \tag{9}
$$
At least one of the two functions $e_1 k_2,e_2 k_1$ has nonzero differential at this point. Both vanish on $K$, so the implicit function theorem locally puts $K$ on a regular $C^2$ arc.

### The transverse and tangential equations

Use arclength $s$ on the carrier arc and write
$$
      t=c e_1+b e_2,\qquad w=-b e_1+c e_2,\qquad
      c=\cos\theta,\quad b=\sin\theta,\quad
      \kappa=\langle\nabla_t t,w\rangle .
$$
Here $\theta$ is locally $C^1$ and $\kappa=\theta'$ on $K$. Formula (6) identifies $v$ with the first principal line almost everywhere for $\Lambda_+$ and the second for $\Lambda_-$. Thus the scalar identity (2) tests the **surface** Hessian against
$$
       T=e_1\otimes e_1\,\mu_+-e_2\otimes e_2\,\mu_- .
$$
Indeed $H_\sigma$ is the intrinsic Hessian in the corresponding principal direction. The measure on the right of (2) is supported on $K$ by testing off $K$.

For a surface test with value $f$, transverse derivative $g$ and transverse Hessian $h$ on the arc, the other Hessian entries there are $f''-\kappa g$ and $g'+\kappa f'$. One can use arbitrary compactly supported $C^2,C^1,C^0$ triples $(f,g,h)$ respectively. To justify this, use local graph coordinates in which the arc is $(u,0)$ by a $C^2$ change of variables. The desired data amount to the corresponding value, first transverse partial and second transverse partial, of these same regularities. Indeed $w$ has nonzero transverse component and is $C^1$ along the arc. Approximate the latter two data in $C^1,C^0$ by smooth functions of $u$ and use the quadratic Taylor polynomial in the transverse coordinate, with a cutoff. The resulting tests extend locally in ambient graph coordinates as $C^2$ functions, adequate in (2) by approximation in $C^2$. Pass to the limit only in the traces used by (2).

Testing $h$ first gives $T_{ww}=0$, so with $\mu=\mu_++\mu_-$,
$$
 \mu_+=c^2\mu,\quad\mu_-=b^2\mu,\qquad
 F=T_{tt}=(c^2-b^2)\mu,\qquad G=T_{tw}=-bc\,\mu.
$$
Testing $g$ and $f$ in turn gives the distributional equations on the arc
$$
           2G'=-\kappa F,\qquad
           F''-2(\kappa G)'=\nu .                                    \tag{10}
$$
Both $F$ and $G$ have locally bounded densities. For $G$ its first derivative is a measure. For $F$ integrate the latter equation once, giving a measure as its first derivative since $\nu$ has a locally bounded primitive. Thus both densities are locally of bounded variation. So is the density $m$ of $\mu=(c^2-b^2)F-4bc\,G$.

On any connected open interval where $bc\ne0$, (10) gives
$$
     2bc\,m'+(bc)'m=0,\qquad m=\frac{C}{\sqrt{|bc|}},\quad C\ge0,        \tag{11}
$$
since $(bc)'=(c^2-b^2)\theta'$ and $\theta'=\kappa$ on the support. This uses the product rule with $C^1$ multipliers. If $C>0$, the interval cannot end at a zero of $bc$ inside the arc, by local boundedness of $m$.

At any point of $K$ shrink the carrier interval so at least one of $b,c$ stays nonzero. The measure with the square of the *other* factor has positive mass there by equality of supports. Thus some component of $\{bc\ne0\}$ in the interval has positive mass and therefore $C>0$ in (11). It must fill the interval. This proves both that $bc$ never vanishes on $K$ and that $K$ fills its local carrier. Compactness now makes $K$ a finite union of disjoint simple closed curves.

### Geometry along each component

Choose either orientation of a component. Choose signs for $e_1,e_2$ to have $c,b>0$ along it, which is globally possible by the two nonzero projections of its tangent. Since the intrinsic frame is parallel along the curve, the ambient arclength derivatives are
$$
   e_1'=\frac cR n,\quad e_2'=-\frac bR n,\quad
   n'=-\frac cR e_1+\frac bR e_2,\quad A'=2b e_2,\quad B'=2c e_1 .        \tag{12}
$$
Integrate the derivatives of $(x-p)\cdot e_1$ and $(x-p)\cdot e_2$ over the period to obtain
$$
   \int c[(x-p)\cdot n+R]\,ds=0,\qquad
   \int b[(x-p)\cdot n-R]\,ds=0 .
$$
The positive weights force (8), with strictness since neither integrand in brackets can vanish identically in view of the other integral. More generally every smooth ambient field $V$ satisfies
$$
 \int\!\left[t\cdot(DV)^T e_1+c\,n\cdot V/R\right]ds=0,\qquad
 \int\!\left[t\cdot(DV)^T e_2-b\,n\cdot V/R\right]ds=0 .
$$

With their own arclengths the center curves have tangent and principal normal pairs $(e_2,-n)$ and $(e_1,n)$ respectively and both curvatures are $1/(2R)$. They are $C^3$ in their own arclengths since their unit tangents in (12) are $C^2$. Put $\epsilon=\det(e_1,e_2,n)$. Differentiating their binormals gives torsions $-\epsilon c/(2Rb)$ and $-\epsilon b/(2Rc)$, respectively.

If the sphere is smooth everywhere, each component cuts off **two** disks each having integrated Gaussian curvature $2\pi$. Indeed the unit tangent angle relative to the parallel frame lies in $(0,\pi/2)$, so total geodesic curvature vanishes. Apply Gauss–Bonnet on each side. If in addition the pressure supports are invariant under three orthogonal plane reflections, each component lies in an open octant. Otherwise one reflection would fix a point and preserve that entire component, reversing its center curve torsion sign, impossible even if it reverses the parameter. Taking one disk inside that octant and its seven reflected copies yields $\int_S \max(K_S,0)\,dA\ge16\pi$. This reflection statement uses an extra symmetry assumption beyond the three proper half-turns.

## The two center curves have linking number zero

**Additional necessary condition.** In the smooth mixed-pressure case above, let $\gamma$ be one of the simple closed support curves. Its two center curves satisfy
$$
                      \operatorname{Lk}(A,B)=0 .                      \tag{13}
$$
The assertion is valid as the degree of the Gauss map on the product of the two parameter circles even if one center curve has a self intersection. The two components themselves are disjoint.

Here is a proof using the spherical topology and the full reach condition. Let $d$ be globally signed distance to $S$, positive outside its bounded complementary component. For $0<\rho<R$ put
$$
             A_\rho=\gamma+\rho n,\qquad B_\rho=\gamma-\rho n .
$$
The normal map is an embedding on each parallel sphere $S_{\pm\rho}$. The curve $A_\rho$ bounds a disk on the outer parallel sphere, and that disk is disjoint from $B_\rho$, which lies on the inner parallel sphere. Thus their linking number is zero. The signed distance function is globally1-Lipschitz: when two points are on opposite sides, their joining segment meets $S$, and the sum of their distances to $S$ is bounded by the segment length. Consequently
$$
          |A_\rho(s)-B_\rho(t)|\ge2\rho
                         \quad\text{for every }s,t .
$$
Taking $\rho\uparrow R$ gives $|A(s)-B(t)|\ge2R$. For any fixed $\rho_0>0$ the Gauss maps of the two loops therefore give a continuous homotopy for $\rho\in[\rho_0,R]$, without any zero denominator. Their degree stays zero, proving (13).

Equations (12) also identify this as a pair of mutually corresponding curvature centers:
$$
                 B=A+2R N_A,qquad A=B+2R N_B,qquad
                 \tau_A\tau_B=\frac1{4R^2}.
$$
Here $N_A=-n$ and $N_B=n$. The regular tangent directions are perpendicular. Thus any proposed exclusion by space-curve geometry must use, in addition to these local Frenet identities, the **all-pairs** separation $2R$ and the zero linking constraint. We have not proved that these conditions exclude every such closed pair. The smoothness requirement above and the general $C^{1,1}$ case remain separate.
