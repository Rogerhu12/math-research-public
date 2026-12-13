# Explicit inhomogeneous position equations through every fixed order on the closed resonant sphere

**Proved.** Consider the smooth three-mirror revolution background of the [fourth harmonic calculation](./R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md). One can solve a general smooth finite angular sum of metric sources directly for all three physical coordinates. For each positive even angular frequency there is just one scalar compatibility integral when the decaying homogeneous mode has zero derivative at the waist. There is no test in the mean and none at other frequencies. This gives a recursive construction for any finite number of orders of the fixed-metric problem, including the obstruction at each order, with no coordinate frame integrations. Smoothness at the poles follows from a weak growth bound on the physical displacement. The result supplies no infinite-order convergence assertion.

## Forced equations

Take $X=e_r/f+z e_3$, $z'=1/f^2$, $f'=p$, $p'=B f$, on $0\le x<\infty$, with the reflected waist at zero. On the terminal interval $x\ge T$, write
$$
 y=e^{-q(x-T)},\qquad B=q^2,\qquad f=\alpha/y+\beta y,\qquad \alpha>0 .
$$
Let $G$ be a smooth symmetric two-tensor on the sphere with both axis reflections and waist reflection, a finite Fourier sum in these cylindrical coordinates. Seek $dX\cdot dV+dV\cdot dX=G$ with the same symmetries, using the symmetric tensor convention that the diagonal entries on the left are $2X_i\cdot V_i$. At positive frequency $m$ use
$$
 V=a\cos(m\theta)e_r+b\sin(m\theta)e_\theta+c\cos(m\theta)e_3 .
$$
Use the cosine coefficients of $G_{\theta\theta}$ and $G_{xx}$, and the sine coefficient of $G_{x\theta}$, to form
$$
 H=f G_{\theta\theta}/2,\qquad L=f^2G_{xx}/2,\qquad M=f^2G_{x\theta}.
$$
These are frequency coefficients, not pointwise products of different modes. Direct differentiation gives
$$
 a+mb=H,\qquad c'-pa'=L,\qquad
 p(ma+b)-mc+fb'=M.
$$
Consequently with $D=f(a-H)$, $W=m^2(pa-c)$ the complete solve is
$$
 \begin{aligned}
 D'&=W-mM, & W'&=m^2(BD+BfH-L), & W(0)&=0,\\
 a&=H+D/f, & b&=-D/(mf), & c&=pa-W/m^2 .                    \tag{1}
 \end{aligned}
$$
Parity gives the smooth reflected solution at the waist. For the mean take the actual means in $H,L$, set $a=H$, $b=0$, $c(0)=0$, $c'=L+pH'$. The mixed equation is then automatic.

## Single end condition and pole regularity

All three coordinate entries of $G$ are $O(y^2)$ with any fixed number of $x$ derivatives on the terminal interval. Indeed $y(\cos\theta,\sin\theta)$ are smooth disk coordinates and the two coordinate vectors are $O(y)$. In particular $fH,L,M$ are bounded. On this interval the regular condition on the two unknowns is
$$
 Q(x)=W(x)+m qD(x)
    =-m^2\int_x^\infty e^{-m q(s-x)}
               (BfH-L-q M)(s)\,ds .                                    \tag{2}
$$
For necessity the left side is bounded for any smooth equivariant displacement, since horizontal components vanish at the pole by half-turn symmetry and are $O(y)$. Differentiating gives $Q'=m q Q+m^2(BfH-L-q M)$, proving (2). Conversely imposing (2) at $T$ gives it throughout the end. The equation $D'=-m qD+Q-mM$ then makes $D$ bounded, hence $W$ bounded. The horizontal components are $O(y)$ and $c$ bounded. In the mean we have at worst $c=O(1+|\log y|)$.

Thus in smooth coordinates the reconstructed displacement is locally $L^2$ across each pole, with at most logarithmic growth. The linear strain equation holds there distributionally. Indeed its boundary term on deleting a disk of radius $\epsilon$ is $O(\epsilon(1+|\log\epsilon|))$ on each smooth test. For clarity write the tangential covector and normal component as $v,u$, and the smooth positive second form as $b_{ij}$, so
$$
                 \nabla_i v_j+\nabla_j v_i+2u b_{ij}=G_{ij}.
$$
Eliminate $u$ by projecting modulo $b$. This first order system for $v$ is elliptic, since a symmetrized product of a nonzero real covector and another covector can only be a multiple of the positive form when the latter covector is zero. In a frame with the first covector horizontal this follows from the bottom diagonal entry and then the other two entries. Interior elliptic regularity gives smooth $v$, then smooth $u$ by contraction. Equivalently one can apply the local first-order estimate of the [polar displacement proof](./R940-lifting-the-poles-by-an-order-one-amount-in-the-differential-with-vanishing-exterior-cost.md) successively on shrinking disks. This argument excludes hidden nonsmooth angular terms at the pole without a formal expansion of the tail integral.

## Solvability and iteration

Let $Y''=m^2 B Y$, normalized by $Y=y^m$ on the terminal interval. Taking the derivative of $YW-Y'D$ gives
$$
 I_m=\int_0^\infty \left[m^2 Y(B fH-L)+m Y'M\right]\,dx
                         =Y'(0)D(0).                                    \tag{3}
$$
More explicitly the left side minus $Y'(0)D(0)$ equals the limit of $YW-Y'D$ at infinity for a solution started at $0$ with $W(0)=0$. On the tail the latter expression is $y^m Q$. Its limit vanishes exactly under (2), by the first order equation for $Q$. Thus (3) is also sufficient. If $Y'(0)\ne0$ it determines $D(0)$ uniquely. Otherwise $I_m=0$ is necessary and sufficient, and $D(0)$ is arbitrary. Modes outside the prescribed list can be taken zero or supplied separately as homogeneous solutions. Necessity for general smooth solutions follows by projection onto each requested mode.

In a polynomial $X+\sum_{j=1}^n t^j V_j$ take
$$
          G^{(j)}_{uv}=-\sum_{i=1}^{j-1}
                        \partial_u V_i\cdot\partial_v V_{j-i}
$$
at each step. These tensors are smooth finite angular sums when the previous displacements are, and the cylindrical frame brackets preserve the frequency addition rule. Starting with frequency two and keeping only frequencies at most $2j$ at order $j$, the new test list ends at $2j$. This proves the recursive assertion by induction. A solved polynomial has Gram error $O(t^{n+1})$ on the entire material sphere with any fixed number of derivatives in smooth charts and is embedded for small $t$ by openness.

For example take $F''=4BF$, $F(0)=1$, $F'(0)=0$, with the decaying end. In the first-order field take the cylindrical amplitudes $(u,-u/2,w)$ with $u=F/(3f)$ and $w=pu-F'/12$. Then $w'=p u'$. At order two the amplitudes for (1) are
$$
 \begin{aligned}
 H_4&=-H_0=f(9u^2/4+4w^2)/4,\\
 L_4&=-f^2(u')^2(p^2+3/4)/4,\qquad L_0=L_4-f^2(u')^2/8,\\
 M_4&= f^2u'(3u/2+2pw)/2 .
 \end{aligned}
$$
Indeed the first-order angular derivative has cylindrical components $(-3u/2,0,-2w)\sin(2\theta)$, and the meridian derivative has components $u'(\cos(2\theta),-\sin(2\theta)/2,p\cos(2\theta))$. The mean and fourth fields reconstructed from these five functions therefore correct the actual embedded position through second order. Their addition to a numerical basis need not conserve the amplitude relation between the two coefficients, which can instead be tested independently in the data.