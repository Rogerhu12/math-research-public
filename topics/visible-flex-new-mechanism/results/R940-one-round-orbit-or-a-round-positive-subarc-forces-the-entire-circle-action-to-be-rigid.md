# One round orbit or a round positive subarc forces the entire circle action to be rigid

**Proved.** Let a $C^2$ embedded surface have material metric
$$
                ds^2+R(s)^2d\theta^2,\qquad \theta\bmod 2\pi,
$$
with $R>0$ of class $C^3$ away from any poles. Assume the simple zeros of $K=-R''/R$ separate the following open regions, and there are no other zeros away from the poles.

* A sphere has one negative annulus between two positive caps, with the angular circles shrinking to points at the two poles.
* A torus has one negative annulus and one positive annulus. Any transverse period $X(s+L,\theta)=X(s,\theta+\gamma)$ is allowed.

If any **whole** material circle away from the poles is a Euclidean circle, the entire angular action is induced by spatial rotations. On a positive region even a nonempty open subarc of a single orbit lying on a Euclidean circle suffices. This conclusion uses no prior bound on the total absolute curvature and no reflection assumption. It applies to exact isometric embeddings. The argument provides no quantitative stability estimate for an approximate circle or for small strain.

In particular a search for large registered motion by intrinsic shifts in these classes cannot use an exactly round inlet, a round cap fragment with a circular angular arc, or a full round cross section on the negative band. The conditions concern the specified orbits of the intrinsic action. A circle lying elsewhere on the surface need not be such an orbit.

## Circular data

As in the [tight torus argument](R940-a-tight-torus-with-a-material-circle-action-and-simple-parabolic-circles-must-be-a-surface-of-revolution.md), take $T=X_s$, $E=X_\theta/R$, a unit normal $N$ and the entries $k,m,n$ of $dN$ in the order meridian, mixed, angular. Put $w=R'/R$. We use
$$
  kn-m^2=K,\qquad
  \partial_s(Rn)-\partial_\theta m=R'k,\qquad
  \partial_s(R^2m)=\partial_\theta(Rk).                                     \tag{1}
$$
The last two hold weakly with continuous fields. Reversing $N$ is allowed on any whole strip under consideration.

On a circular arc of radius $b$ at fixed $s$,
$$
              E_\theta=-R'T-RnN,\qquad
              (R')^2+(Rn)^2=R^2/b^2 .
$$
Hence $n$ is constant on the arc, including when it vanishes. The unit vector in the direction of $E_\theta$ has derivative parallel to $E$ there, since the arc is circular. Differentiating the displayed formula with $T_\theta=R'E-RmN$ and $N_\theta=RmT+RnE$ therefore gives $m=0$. If $n\ne0$, then $k=K/n$ is constant as well. For a full embedded circle $b=R$.

## A circular subarc in a positive region

In the positive region choose the normal with $k>0$. Use the potential
$$
                    \Phi_s=Rk,\qquad \Phi_\theta=R^2m
$$
on its universal cover, justified by (1). For each sufficiently small fixed shift $\tau$, $z=\Phi(s,\theta+\tau)-\Phi(s,\theta)$ solves the divergence equation of the tight torus argument
$$
             \operatorname{div}(A\nabla z)=-w z_s .                          \tag{2}
$$
The coefficient matrix is the average over the segment between the two gradients of
$$
   \begin{pmatrix}-F_a&-F_b\\0&R^{-2}\end{pmatrix},\qquad
             F(s,a,b)=\frac{R^2K+b^2/R^2}{a}.
$$
Here $a$ denotes the meridian component of the gradient. The symmetric part is positive definite before averaging, with determinant $K/a^2$. The equation is uniformly elliptic on compact subregions, with bounded coefficients and bounded drift there.

On a smaller open part of the circular arc the function $z$ and its full gradient vanish by the circular data above. In a small rectangle with the arc on its midline extend the solution on one side by zero on the other. This is a weak solution of (2) on the rectangle, since the flux is continuous with zero trace on the midline. Equivalently, apply cutoffs in a shrinking strip along the midline and use that the flux there tends uniformly to zero.

By Giovanni Alessandrini, [*Strong unique continuation for general elliptic equations in 2D*](https://arxiv.org/pdf/1004.4527), 2012, Theorem 1.1, this solution vanishes in the rectangle. The theorem allows nonsymmetric real matrices and drift in $L^q$ for $q>2$. On the rectangle the uniform positivity and boundedness imply both required bounds on the matrix and its inverse. The coefficients may be extended by the identity and zero lower terms outside the rectangle. The solution is in $W^{1,2}$ there and vanishes on an open set. Applying the same theorem along overlapping interior rectangles proves $z=0$ on the connected positive region for each sufficiently small shift. Hence $\Phi$ is radial and $m=0$, with $k,n$ radial by (1).

On any such radial region $E_s=-mN=0$, and the angular frame equations at fixed $s$ have constant coefficients. Thus each orbit is a round circle. Indeed $E_{\theta\theta}=-[(R')^2+(Rn)^2]E$, and closure and injectivity give $(R')^2+(Rn)^2=1$. The same circles persist at either nonpolar end by $E_s=0$ and continuity. It now suffices to start from a full circle in the closed negative annulus.

## Propagation through negative curvature when the angular rate is nonzero

At the initial circle assume first $n\ne0$ and choose $N$ so that $n>0$ there. We prove uniqueness toward negative curvature. This includes the case in which $K=0$ at the initial circle. Orient $s$ to increase in the chosen direction of propagation.

Work locally in $s$ with $P=Rn>0$, and write
$$
        W=1/P,\qquad V=R^2m/P,\qquad
            \theta_s=-V/R^2,\qquad H=P\theta_\eta .
$$
Here $\theta$ is transported from an identity angular label $\eta$ on the initial circle. After composition we use the same letters for fields in $(s,\eta)$ coordinates. These coordinates are $C^1$ even at the regularity in the statement. To see this on the angle cover, put
$$
                   I(s,\theta)=\int_0^\theta P(s,u)\,du .
$$
Then $I_s=m(s,\theta)-m(s,0)+\int_0^\theta R'k\,du$ by (1), so $I$ is $C^1$. The equation for the new variable $I(s,\theta(s,\eta))$ has right side $-m(s,0)+\int_0^\theta R'k\,du$, continuously differentiable in $I$ since $P>0$. Thus the flow exists, is $C^1$ and descends to the angle circle by uniqueness. Its derivative with respect to the initial label is $H>0$, with
$$
       H_s/H=R'k/P=w(R^2 K W^2+V^2/R^2)=:b .
$$
The transformed divergence equations are
$$
            (HW)_s=-R^{-2}V_\eta,\qquad (HV)_s=R^2K W_\eta .                \tag{3}
$$
The first is commutation of the derivatives of $\theta$. For the second transform the flux $(R^2m,-Rk)$ of (1) using the new coordinates. Its components become $R^2m\theta_\eta=HV$ and $-Rk-R^2m\theta_s=-R^2 K W$. This change of variables is valid for the weak equations by testing with $C^1$ functions.

Compare with the radial fields
$$
       P_0=\sqrt{1-(R')^2},\qquad W_0=1/P_0,\qquad V_0=0,
                   \qquad b_0=w R^2 K W_0^2 .
$$
They are defined on a small strip since $P_0=P>0$ initially. In particular $W_0'=-b_0W_0$. Write
$$
                   A=W-W_0,\qquad \mu=-R^4K .
$$
The data are $A=V=0$ initially. In the interior $\mu>0$, and (3) reads
$$
     H A_s=-V_\eta/R^2-H(bW-b_0W_0),\qquad
                  H V_s=-\mu A_\eta/R^2-H b V .                           \tag{4}
$$
Here $H A_s$ means $(HA)_s-H_s A$, and likewise for $V$. For the nonnegative quantity
$$
                 \mathcal E=\int_0^{2\pi} H(\mu A^2+V^2)\,d\eta
$$
we have
$$
                \left|\mathcal E'-\mu'\int_0^{2\pi}H A^2\,d\eta\right|
                      \le C\mathcal E .                                     \tag{5}
$$
Indeed the angular terms combine to the integral of $-2\mu(AV)_\eta/R^2$, which vanishes. The remaining terms are bounded as indicated by $H_s=bH$ and
$$
              |bW-b_0W_0|\le C(\mu |A|+V^2).
$$
All constants in (5) are uniform up to the starting circle.

For the weak justification on a compact inner strip, first multiply the two equations of (4) by $R^2$ and $R^2/\mu$, respectively. The angular derivative terms are then $-V_\eta$ and $-A_\eta$. Mollify only in $s$. If $D,D_s,B$ are continuous, then
$$
        (D B_s)^\epsilon=D(B^\epsilon)_s+o(1)
$$
uniformly on compact inner strips, where $D B_s=(DB)_s-D_sB$. To see this, freeze $B$ at the evaluation point in the difference of the two expressions. The constant part cancels. In the remaining convolution the derivative of the mollifier is multiplied by $D(s')-D(s)=O(|s'-s|)$ and by the modulus of continuity of $B$, and the term with $D_s$ tends to zero as well. This applies to $D=R^2 H$ and $D=R^2 H/\mu$. The mollified equations give continuous angular derivatives for $A^\epsilon,V^\epsilon$. After restoring the two scalar factors they are (4) for the mollified fields with uniform errors tending to zero, since all lower terms are continuous. Integrating the energy identity between inner slices and passing to the limit proves (5).

If $\mu>0$ initially, (5) gives local uniqueness by Gronwall. If $\mu=0$ initially then $\mu'>0$ nearby by simplicity. First $\mathcal E=o(\mu)$ by (5), since $A$ tends uniformly to zero, so the first term on the right in
$$
                  \mathcal E'\le\mu'\int H A^2\,d\eta+C\mathcal E
$$
is $o(\mu')$. This follows by integration from inner slices and continuity at the initial circle. Now $(\mathcal E/\mu)'\le C\mathcal E/\mu$, giving uniqueness again. Thus the actual fields are the radial ones throughout a small strip.

The equality continues across the negative region in the chosen direction. At a first stopping point in its interior, $P_0$ cannot tend to zero because $k=R K/P_0$ would be unbounded there. Otherwise all the local arguments restart at that point. From an interior starting circle propagate in both directions. At both ends $m=0$ by continuity.

## When the angular rate vanishes on the initial circle

Here $n=m=0$, $K=0$ and $|R'|=1$. Put this circle at $s=0$ and orient $s$ into the negative region, so $K'(0)<0$. Choose $N$ with $k,n>0$ in the preceding positive region. We show that the initial meridian rate $k_*(\theta)=k(0,\theta)$ is forced even at $C^2$ regularity.

Equation (1) gives, against smooth angular tests,
$$
                      n(s,\cdot)/s\ \longrightarrow\ w(0) k_* .            \tag{6}
$$
Indeed the integrated $\partial_\theta m$ term divided by $s$ tends weakly to zero by $m(0,\cdot)=0$. For $s<0$ the quotient on the left is nonpositive, hence its total variation as a density is bounded by (6) with test $1$. We may multiply it by $k(s,\cdot)$ and pass to the weak limit $w(0)k_*^2$ by uniform continuity and approximation of continuous tests. Gauss gives $kn/s\le K/s$ for $s<0$. Thus
$$
                       w(0)k_*^2\le K'(0)<0 .
$$
It follows that $R'(0)=-1$ and $k_*>0$ everywhere. On the other side $k$ now has a uniform positive lower bound near zero. For $s>0$ we have $n/s\ge K/(sk)$, uniformly bounded below. Again (6) with test $1$ bounds the total variation. This time $kn/s\ge K/s$ gives the opposite inequality. We conclude
$$
                k_*(\theta)=\sqrt{R(0)|K'(0)|} .
$$

These are exactly the initial data of the [negative-side relative energy proof](R940-a-tight-torus-with-a-material-circle-action-and-simple-parabolic-circles-must-be-a-surface-of-revolution.md#entering-the-negative-annulus-with-a-new-independent-variable). The proof from its equations (6)–(8) is local at this circle. It uses $K<0$ for $s>0$, the simple zero, $R'(0)=-1$ and these initial fields. In detail, the potential with $\Phi_s=Rk,\ \Phi_\theta=R^2m$ is set to zero on the initial circle. Take $h=\Phi$ as the independent variable, with $s=S(h,\theta)$. The quantity $x=\int_0^S-R^2K\,ds$ satisfies
$$
       x_{hh}=\partial_{\theta\theta}G(x)-w(S),\qquad
                     G(x)=\int_0^S R^{-2}\,ds .
$$
The cited relative energy uses $(1-\partial_{\theta\theta})^{-1}$ on all modes and the increasing $G$. Near zero $G$ is concave and the growth coefficient is bounded by $C h^{-1/2}$. It gives agreement with the radial solution
$$
                    m_0=0,\qquad n_0=-\sqrt{1-(R')^2}/R,\qquad k_0=K/n_0 .
$$
In particular a small interior circle now has $n\ne0$ and is round by the angular frame equations. The preceding propagation applies through the rest of the negative annulus.

## Both ends and the ambient action

We have $m=0$ in the negative region and on its two boundary circles. On each positive component use (2) for every fixed shift. The potential exists on the cover, and its angular increments are periodic. They tend uniformly to zero at each end, since $\Phi_\theta=R^2m$ vanishes at each boundary circle and $m$ stays bounded as $R\to0$ at a pole. The [weak maximum argument](R940-a-tight-torus-with-a-material-circle-action-and-simple-parabolic-circles-must-be-a-surface-of-revolution.md#a-potential-and-angular-uniqueness-on-the-positive-annulus) applies unchanged. In fact any positive maximum has upper level sets in a compact inner cylinder, where ellipticity is uniform, and the same holds for a negative minimum. Hence every increment vanishes.

Now $E_s=-mN=0$ everywhere off the poles. On one round orbit $E=e'(\theta)$ with $e$ a centered unit circle in a fixed plane. This holds at all $s$ on the angular cover. Integration gives $X=C(s)+R(s)e(\theta)$, and $X_s\cdot E=0$ forces $C'$ perpendicular to the plane. Thus $C$ lies on a fixed line, with angular shifts acting by rotations around this line. In the torus case $E(\theta+\gamma)=E(\theta)$ forces $\gamma=0$ modulo $2\pi$. In either case an optimal spatial registration removes all motion from this angular action.
