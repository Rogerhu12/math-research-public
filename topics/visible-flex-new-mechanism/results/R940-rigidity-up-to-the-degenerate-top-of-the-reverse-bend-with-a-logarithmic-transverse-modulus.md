# Rigidity up to the degenerate top of the reverse bend with a logarithmic transverse modulus

**Proved.** The [control at a strict section](./R940-an-entire-controlled-section-of-the-reverse-circular-bend-with-independent-frame-and-jet-data-at-finitely-many-sites.md) ceases to apply if the original negative metric and a sufficiently regular realization are required all the way up to $v=\pi/2$.

Let $0<\kappa<1$, $J=1-\kappa\cos v$, and consider the reference immersion and metric
$$
 X=(1/\kappa-\cos v)(\cos\kappa s,\sin\kappa s,0)+(0,0,\sin v),
 \qquad G=J^2 ds^2+dv^2,
 \quad 0\le s\le S,\quad 0\le v\le\pi/2 .
$$
Suppose a spatially $C^2$ isometric immersion has the same position and oriented frame on the left $s=0$ and the bottom $v=0$. The entire top and right section are free. With the reference normal $N=(X_s/J)\times X_v$ and the corresponding sign for the new immersion write
$$
            c=B_{vv},\qquad m=B_{sv},\qquad d=B_{ss}.
$$
Assume that on some collar of the top the **positive part** $m_+=\max(m,0)$ has the modulus
$$
    |m_+(s,v)-m_+(s,v')|\le C |v-v'|\log(2/|v-v'|)                            \tag{1}
$$
for small $|v-v'|$, uniformly in $s$. This holds, in particular, for any $C^{2,1}$ immersion, or if $m\le0$ in a collar even with just $C^2$ regularity. Then the immersion equals $X$ throughout. No smallness or length bound on $S$ is required. The proof leaves open unrestricted continuous $m_+$ at the top.

## A weighted conservation law

Use $q=\kappa J\cos v$, $b=J'/J$, $g=JJ'$. The equations, with the two differentiated ones understood weakly, are
$$
        cd=m^2-q,\qquad c_s=m_v+bm,\qquad m_s=d_v-bd-gc .                   \tag{2}
$$
For the weak form one can differentiate the continuous first derivatives of the moving frame in the sense of distributions and use the product rule with $C^1$ coefficients. Matching on the left gives $c=1,m=0$ there by differentiating the frame along the section. Matching on the bottom likewise fixes $d=-q$ and $m=0$ there. First work on a slab $0\le s\le s_1$ with $c>1/2$, which exists by continuity.

Put
$$
 \eta=\frac{m^2+q(c-1)^2}{2c},\quad
 F=\frac m2\left(\frac{m^2}{c^2}+q(1-c^{-2})\right),\qquad w=\cos v .
$$
We claim on the slab
$$
           (w\eta)_s-(wF)_v
                   =\frac{\sin v-3b\cos v}{2c^2}\,m^3 .                    \tag{3}
$$
For smooth solutions use $d=(m^2-q)/c$ and $q'=bq-g$ in (2). The coefficients of $c_v,m_v$ cancel in $\eta_s-F_v$, leaving
$$
               \frac m2\left(g(c^{-2}-1)-3b m^2/c^2\right).
$$
The quadratic part cancels after weighting since $w' q=-w g$.

Here is a justification of (3) at the stated regularity, avoiding a product rule for arbitrary continuous second form entries. Use first the coordinate $r$ with $dr/dv=J^{-2}$ and then
$$
   \rho=J^3 c,\quad M=-Jm,\quad Q=J^2 q,\qquad
   \rho_s+M_r=0,\quad M_s+\partial_r\left(\frac{M^2-Q}{\rho}\right)=b\rho .
$$
For the second equation the flux is $d/J$ and the right hand side is $J^2 J' c$. Define a $C^1$ coordinate $\mu$ by $\mu_r=\rho$, $\mu_s=-M$ and let $r=R(s,\mu)$ be its inverse at fixed $s$. These formulas follow from the first conservation law with continuous coefficients, for instance by integration around rectangles. Put $n=R_\mu=1/\rho$, $P=R_s=M/\rho$. The transformed equations are
$$
              n_s=P_\mu,\qquad P_s=\partial_\mu(Q(R)n)+b(R).
$$
For the second identity substitute a test function of $(s,\mu)$ in the momentum equation, using $d\mu=\rho\,dr$ at fixed $s$. The coefficient $Q(R)$ is $C^1$. Now mollify $R$ in both variables on the interior. For $R_\epsilon$ the residual of
$$
 (R_\epsilon)_{ss}-\partial_\mu\big(Q(R_\epsilon)(R_\epsilon)_\mu\big)-b(R_\epsilon)
$$
tends to zero locally uniformly. Indeed the differentiated commutator of multiplication by a $C^1$ coefficient $A=Q(R)$ with convolution on a continuous $n$ tends to zero. In the integral with the differentiated kernel subtract $n$ at the test point. The remainder is bounded by the local modulus of continuity of $n$ times a uniform first derivative bound on $A$. The constant part converges by continuity of $A_\mu$. For replacing $Q(R)$ by $Q(R_\epsilon)$, the first derivatives of the two coefficients converge uniformly to each other, their difference is $O(\epsilon)$, and $\partial_{\mu\mu}R_\epsilon=o(1/\epsilon)$ by continuity of $R_\mu$.

On every interior compact set the smooth changes $r=R_\epsilon(s,\mu)$ remain invertible locally with a common derivative bound and inverse derivative bound. Transforming back gives smooth approximations of $c,m$ converging locally uniformly and satisfying (2) with the differential residuals tending locally uniformly to zero. The first law holds exactly, and the second residual simply acquires bounded factors from the coordinate change. In the smooth calculation of (3) the residuals are multiplied by bounded coefficients. This proves (3) distributionally without a modulus assumption on $c$.

## No inflow under (1)

Integrate (3) over $v$. Since the flux is continuous with $F=0$ at the bottom and $w=0$ at the top, the nonnegative continuous function
$$
                     E(s)=\int_0^{\pi/2}w\eta\,dv
$$
is differentiable with derivative given by the integral of the right hand side of (3). This follows also by using cutoffs converging to the indicator of the interval. Choose a narrow collar $0\le z=\pi/2-v\le a$ with $\sin v-3b\cos v\ge0$ on it. Away from the top, $\int m^2$ is controlled by $E$ and $m$ is bounded. Therefore
$$
           E'(s)\le C E(s)+C\int_0^a m_+^3\,dz,\qquad
                       \int_0^a z m_+^2\,dz\le C E(s).
$$
For the last unweighted cubic choose a fixed cutoff equal to one for $0\le z\le a/2$, vanishing near $a$. The omitted part costs $O(E)$ since $z\ge a/2$. The product $f$ of the cutoff with $m_+$ satisfies (1) in $z$, and can be reflected evenly at zero. Smooth at radius $\epsilon<a/8$. Then
$$
 \|f_\epsilon-f\|_\infty\le C\epsilon\log(2/\epsilon),\qquad
 \|\partial_z f_\epsilon\|_\infty\le C\log(2/\epsilon).
$$
Use integration by parts,
$$
 \int_0^a f_\epsilon^3\,dz
       =-3\int_0^a z f_\epsilon^2\partial_z f_\epsilon\,dz
       \le C\log(2/\epsilon)\left(E+\epsilon^2\log^2(2/\epsilon)\right).
$$
The cubic approximation costs $O(\epsilon\log(2/\epsilon))$ by boundedness. Take $\epsilon=E$ for $0<E$ small. It follows that $E'\le C E\log(2/E)$. Since $E(0)=0$ and the reciprocal of the right hand side has divergent integral at zero, $E$ vanishes identically.

In particular $m=0,c=1$ below the top, hence on the closed slab by continuity. The formula for $d$ and the frame equations give the original immersion. The inequality $c>1/2$ now extends the argument by continuation to any fixed finite $S$.

This conclusion uses the fixed left and bottom data on the same metric up to the full degenerate top. Changing the upper profile before that line, supplying moving bottom data, or relinquishing a collar of the original top changes the boundary problem. In particular the free outlet controls on a truncated negative strip do not contradict (3).
