# A two-sided parabolic relabeling of thick spheres with error loss linear in heat time

**Proved.** Let $X=(M,g)$ and $Y=(N,h)$ be smooth connected closed Riemannian surfaces with $|K_X|\le A,\ |K_Y|\le B$. Let $f_0:X\to Y$ be a smooth diffeomorphism. Suppose
$$
                  (1-e_0)g<f_0^*h<(1+e_0)g,\qquad 0<e_0<.1.
$$
There is a strictly parabolic relabeling, uniquely defined for short time, with the following estimate throughout its smooth lifespan while $e(s)\le .1$:
$$
             (1-e(s))g<f_s^*h<(1+e(s))g,\qquad
             e(s)=e_0+C s,\quad C>3(A+B).                         \tag{1}
$$
In particular every $f_s$ is a diffeomorphism on this interval. The constant multiplying heat time contains **no derivatives of the original strain**. If both surfaces are flat, constant walls with non-strict inequalities are also valid by a first-contact argument with barriers as detailed below.

In application $Y$ is the actual physical image of a pose, with its induced metric. Thus every image-only test, including the full tube, the initial diameter and unmarked displacement, is exactly unchanged. If the image has reach at least $R$, use $B=R^{-2}$. The labeled positions move by $O(\sqrt{s})$ uniformly as shown below. This flow is for regularizing genuine motions, not for improving an already excluded fixed torus. The estimate permits a small loss in the true unweighted error. It gives no contraction for an incompatible pair of metrics.

## Equation tied to both moving bounds

Set $G=g^{-1}f^*h$, $L=1-e(s)$ and $U=1+e(s)$. Regard $\operatorname{cof}G=(\operatorname{tr}G)I-G$ as an endomorphism. Use the symmetric coefficient
$$
 Q= I+\frac{UI-\operatorname{cof}G}{U-L}(G^{-1}-I),
 \qquad q^{ij}=Q^i_k g^{kj},\qquad
                  f_s' = q^{ij}(\nabla df)_{ij}.                 \tag{2}
$$
Covariant derivatives use the two fixed Levi-Civita connections. In a $g$-orthonormal eigenframe of $G$ with eigenvalues $a,b$, the second coefficient is
$$
                   q_2=1+\frac{U-a}{U-L}(1/b-1),                 \tag{3}
$$
and the first has the exchanged formula. Within the two bounds the coefficients are between $1/U$ and $1/L$. The formula is smooth through repeated eigenvalues. The symbol is positive scalar times the target identity. For short-time existence use Hong Huang, [The Cauchy problem for fully nonlinear parabolic systems on manifolds](https://arxiv.org/abs/1506.05030) (2015), Theorem 1.1. In a neighborhood of the initial map write $f(x)=\exp_{f_0(x)}u(x)$ for a section of the pullback tangent bundle. Multiplication by the inverse vertical differential of the exponential cancels its vertical differential in the leading term. This gives the smooth strongly parabolic system on a vector bundle required there, with open conditions on the jets and zero initial section.

While the map is a diffeomorphism put $z=f^{-1}$. Differentiating the inverse identity twice gives
$$
       (\nabla dz)(df_i,df_j)=-dz\,(\nabla df)_{ij}.
$$
Hence $z'_s=(df\,q\,df^t)^{\alpha\beta}(\nabla dz)_{\alpha\beta}$. The coefficients in the corresponding orthonormal target frame are $a q_1,b q_2$. They are smooth spectral functions of the inverse Gram with eigenvalues $1/a,1/b$. In particular $bq_2=b+(U-a)(1-b)/(U-L)$ is **identically one as a function of $b$ at $a=L$**. This is essential at the lower bound.

## Upper contact for both maps

Use a generic map $u$ from one of these surfaces to the other satisfying the respective equation, with coefficient $D$. At the first upper contact of either $G$ with $U$ or the inverse Gram with $1/L$, choose normal orthonormal frames with first vector along the contacting direction. Write $\lambda,\rho$ for the two squared singular values of $u$, first the contacting one, and $H_{ij}=(\nabla du)_{ij}$. The spatial derivative of $|du_1|^2$ vanishes, so
$$
                          \langle H_{1k},du_1\rangle=0.
$$
Here and below the first vector is extended by parallel translation on radial geodesics. Its first and pure second covariant derivatives vanish at the point in the indicated geodesic directions.

In each case $D^{22}=1$ and $\nabla_1 D^{22}=0$. For the forward upper contact this follows from (3) and $\nabla_1a=0$. For the inverse contact use the formula for $b q_2$ and $\nabla_1(1/a)=0$. The derivative of a diagonal entry of a smooth spectral tensor at a simple eigenvalue is the derivative of that eigenvalue of the tensor in its moving eigenframe, since the frame derivative terms vanish. At repeated contact every direction attains the same upper bound, so the full first covariant derivative of the Gram vanishes by polarization and the assertion follows directly. It follows that
$$
              \sum_{ij}(\nabla_1D^{ij})\langle H_{ij},du_1\rangle=0,
$$
as the only term not already killed by the spatial maximum involves $22$.

Differentiating the equation, commuting the covariant derivatives of $du$ and using $H_{ij}=H_{ji}$ gives at this point
$$
 \tfrac12(\partial_s-D^{ij}\nabla_{ij})|du_1|^2
 =-\sum_i D^{ii}|H_{i1}|^2+
                D^{22}\lambda(\rho K_{\rm target}-K_{\rm source}).   \tag{4}
$$
Indeed the commutator terms paired against $du_1$ for index $i$ are the target curvature applied to $(du_1,du_i)du_i$ and the negative image of the source curvature applied to $(1,i)i$. The term $i=1$ vanishes, and for $i=2$ orthogonality gives the displayed two factors. Using absolute values gives the same estimate with either curvature convention.

Both squared singular values at the first contact are at most $10/9$ for the map under test. Thus the upper bound for the time derivative at a spatial maximum is at most $2(10/9)^2(A+B)<C$. Both prescribed upper bounds have derivative at least $C$, a contradiction. Before a possible first loss of invertibility the inverse test applies globally: a local diffeomorphism of closed connected surfaces homotopic through local diffeomorphisms to a diffeomorphism has one sheet, by constancy of the covering number along this path. A positive lower bound on the singular values prevents a first singularity of the differential while the solution is smooth. This proves (1).

For the flat case with $Q$ defined by constant bounds, take temporary test bounds widened by $\delta e^{Ms}$ on both sides. On a fixed compact smooth time interval near the prescribed bounds, the offending entry $\nabla_1D^{22}$ at contact is then $O(\delta e^{Ms})$ by (3) and the inverse formula, with a constant depending on that smooth solution. The contacting eigenvalue still has zero spatial derivative. The differentiated coefficient term in (4) is bounded by the same order. Taking $M$ sufficiently large and then $\delta$ sufficiently small excludes any such first contact, and letting $\delta\downarrow0$ proves the constant bounds.

## Uniform displacement in physical coordinates

If $Y$ is a smooth closed surface in Euclidean three-space with reach at least $R$, let $Z$ be the physical position. Its equation has the form
$$
          Z'_s-q^{ij}\nabla^g_{ij}Z
                  =-q^{ij}\mathrm{II}_{Y}(df_i,df_j),              \tag{5}
$$
where the second form takes normal-vector values. The right side has norm bounded by $2U/(LR)$ from (1). On a fixed finite set of source charts the ordinary first-order terms on the right also have a common bound from the first-derivative estimate. Each component is uniformly spatially Lipschitz. At any center $x_0$ and any sufficiently small $s>0$, restrict to the Euclidean coordinate ball of radius $\sqrt s$ and the time interval $[0,s]$. A convenient larger cylinder for comparison uses a fixed small chart radius $r$ and the same time interval. Compare each component minus its initial value at $x_0$ with both signs of
$$
                  C_1\sqrt s + C_2|x-x_0|^2/\sqrt s+
                                  C_3 \tau/\sqrt s,\quad 0\le\tau\le s .
$$
The initial comparison follows by the Lipschitz bound. On the lateral boundary of the **fixed** cylinder the quadratic term dominates the common position oscillation for small $s$; the image diameter is bounded by $\sqrt U$ times the intrinsic source diameter. Choose $C_3$ large enough for the bounded source and upper coefficient bound. Scalar comparison gives $\sup |Z(s)-Z(0)|\le C_4\sqrt s$, with constants depending only on $g$ and $R$ in the stipulated regime. The marked displacement therefore loses at most $2C_4\sqrt s$ when both compared poses are relabeled. This last estimate does not require uniform higher derivatives in a family. The argument for smooth data does not yet give a uniform smooth lifespan, nor does the estimate imply that iteration of the flow reduces the metric discrepancy.