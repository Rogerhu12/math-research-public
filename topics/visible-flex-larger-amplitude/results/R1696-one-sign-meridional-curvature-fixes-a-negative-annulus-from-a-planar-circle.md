# R1696. A one-sign meridional curvature at a planar circular start fixes the entire negative annulus

**Theorem.** Start with a complete planar circular first jet on a spatial $C^2$ isometric immersion of
$$
             ds^2+r(s)^2du^2,\qquad 0\le s<S,\quad u\pmod{2\pi}.
$$
Here $s$ points inward, $r>0$ is $C^2$, $p=r_s$, $p(0)=-1$ and $P=r r_{ss}>0$ on $0<s<S$. We assume $P$ locally Lipschitz in that open interval. Write $e(u)=(\cos u,\sin u,0)$ and $h=e_z$. In a fixed spatial registration the starting data are
$$
                F(0,u)=r(0)e(u),\qquad F_s(0,u)=-e(u).
$$
Make the following two assumptions on **some** arbitrarily short complete initial collar.

* $r^2 P=r^3r_{ss}$ is strictly increasing there.
* The meridional normal curvature $l$ has one weak sign on the collar, with zeros allowed, for one continuous normal.

Then $-1<p<1$ in the open annulus and for one constant sign
$$
           F(s,u)=r(s)e(u)\ \pm\ h\int_0^s\sqrt{1-p(\sigma)^2}\,d\sigma .
                                                                    \tag{1}
$$
In particular there can be no lateral shift, tilt or twist transfer to a second planar circle. There is no hypothesis on the angular normal curvature in the interior, no lower bound on the magnitude of $l$, no order of vanishing imposed at the start and no definite sign assumption beyond the initial collar. A planar first jet includes the case of matching a full planar collar. The theorem is conditional on an actual $C^2$ immersion.

This is a local-to-global test for a potential isometric transmitter with a free second circle. No second-ring position or height is prescribed. For the saturated two-ring inequality see [R1688](R1688-a-support-plane-and-a-sharp-height-defect-on-both-parts-of-a-closed-torus.md). [R958](R958-the-closed-characteristic-parallel-transmits-the-fixed-cap-for-all-C2-exact-immersions.md) already uses this integrated radial-curvature coordinate and the transformed scalar flux for a regular change of variables at a simple zero, with a nonzero common radial curvature and an elliptic outgoing side. See also how [sister R382](../../visible-flex-exact-nearby/results/R382-surviving-circular-sectors-and-uniqueness-through-a-simple-positive-root.md) treats a simple root. The present outgoing side has negative curvature. Here a coordinate built directly from Codazzi can have zero Jacobian even away from the seam. The proof uses a continuous inverse, measure derivatives and an angular energy of order minus one. The opposing sectors in [R1650](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md) do not obey the one-sign hypothesis. The conclusion applies for example to the R1650 metric on any sufficiently short interval if that hypothesis is imposed, and to the same test with a flatter start whenever $r^3r_{ss}$ is strictly increasing.

## Changing coordinates even where the Jacobian vanishes

Choose the sign of the normal to have $l\ge0$ on the given collar. Denote the second form in the orthonormal directions $(F_s,F_u/r)$ by $l,m,n$. It has $m=n=0$ on the starting circle by the prescribed jet. With either overall sign the Gauss and weak Codazzi equations are
$$
                r^2(m^2-ln)=P,\qquad
                (rn)_s=m_u+p l,\qquad (r^2m)_s=r l_u .             \tag{2}
$$
They follow by commuting frame derivatives in distributions, or by local $C^2$ smoothing with convergence of the metrics in $C^1$ and second forms in $C^0$. In particular $P(0)=0$. Put
$$
       X(s,u)=\int_0^s r l\,d\sigma,\qquad X_s=r l,\qquad X_u=r^2m .
$$
The last formula follows by integrating (2), fixing the constant with the zero mixed trace at the start. Thus $X$ is $C^1$.

For every fixed $u$, the map $s\mapsto X$ is strictly increasing on the collar. Indeed if it were constant along a nontrivial segment at $u_0$, the difference $X(s_2,u)-X(s_1,u)$ for any two ordered points of the segment would have minimum zero at $u_0$. Thus $X_u$ would be constant along that segment. But there $l=0$ and $X_u^2=r^2 P$ by (2), impossible. Consequently for $0\le X\le a$ with $a>0$ small enough there is a **continuous** inverse $s=s(X,u)$ on the full angular cylinder. This follows also by compactness and uniqueness of every inverse value. No differentiability of the inverse is needed.

Use the increasing functions
$$
           Y(s)=\int_0^s P\,d\sigma,\qquad V(s)=\int_0^s r^{-2}\,d\sigma
$$
and regard $V$ and $b=-p/r$ as functions of $Y$. On a smaller collar $b$ has positive lower and upper bounds. Moreover
$$
     V'(Y)=1/(r^2P)>0,\qquad d b/dV=p^2-P.                          \tag{3}
$$
Thus $V(Y)$ is concave, continuous down to $V(0)=0$, and $b$ is Lipschitz as a function of $V$.

## A weak scalar wave equation with zero initial velocity

Write $U(X,u)=Y(s(X,u))$. It satisfies
$$
                   U_{XX}=\partial_u^2 V(U)+b(U).                  \tag{4}
$$
In the zero extension of $U$ to $X<0$ the last term means $\mathbf 1_{X>0} b(U)$. There is no distribution supported at $X=0$.

Here are details valid for the degenerate coordinate. For tests supported below $a$, use the representation by sublevel sets
$$
            U(X,u)=\int_{0}^{s_*}P(\sigma)\mathbf 1_{X(\sigma,u)<X}\,d\sigma
$$
where $s_*$ is the outer limit of the chosen collar in the increasing $s$ direction. The same formula with $r^{-2}$ gives $V(U)$. In distributions $U_X$ is the positive pushforward of $P\,ds\,du$ by $(s,u)\mapsto(X(s,u),u)$, and $\partial_u V(U)$ is the pushforward of $-m\,ds\,du$ since $r^{-2}X_u=m$. These identities follow by testing and differentiating the lower endpoint of an integral in $X$.

For a smooth test $\psi(X,u)$ write $\psi^*(s,u)=\psi(X(s,u),u)$. By (2)
$$
\begin{split}
 \int P\,\psi_X(X(s,u),u)\,ds\,du
   &=\int \big(m\partial_u\psi^*-rn\partial_s\psi^*
                    -m\psi_u(X(s,u),u)\big)\,ds\,du\\
   &=\int\big(p l\psi^*-m\psi_u(X(s,u),u)\big)\,ds\,du .
\end{split}
$$
There is no starting boundary contribution since $n=0$. The first term uses $p l=(p/r)X_s$, so ordinary monotone substitution gives (4). In particular this calculation does not divide by $l$ or discard any possible singular part of the pushforward.

Use normalized angular integration $\langle\cdot\rangle$. Testing (4) with functions of $X$ alone and using the extension gives
$$
       \langle U\rangle=O(X^2),\qquad
       \langle U_X\rangle=\int_0^X\langle b(U)\rangle\,d\tau=O(X).
$$
For every smooth angular test the pairing with $U$ is twice continuously differentiable on $X>0$ by (4), with zero first derivative at zero. Positivity of the distribution $U_X$ implies a positive measure on each angular slice, of the displayed total mass. Indeed nonnegative smooth angular tests have nonnegative derivative of their pairing for every $X$. By the uniform mass bound these measures vary weakly continuously, including at zero.

## Relative energy with a singular sound speed

Let $z=z(X)$ be the increasing solution of $z''=b(z)$ with $z(0)=z'(0)=0$. It is obtained by inverting
$$
              X=\int_0^z \frac{dv}{\sqrt{2\int_0^v b(y)\,dy}} .
$$
In particular $z$ is comparable to $X^2$, and $z'$ to $X$ for small positive $X$. Shrink the interval so that both $z$ and $U$ are in the domain of (3). Define
$$
 W=U-z,\quad D=V(U)-V(z),\quad R=V'(z)W-D\ge0,\quad
 \Phi=\int_z^U (V(y)-V(z))\,dy\ge0.
$$
Write $G=(1-\partial_u^2)^{-1}$ on the angular circle, with Fourier multipliers $(1+n^2)^{-1}$. Its convolution kernel is continuous and bounded by absolute summability. Set
$$
                  E=\tfrac12\langle W_X,GW_X\rangle+\langle\Phi\rangle .
$$
Here the first term pairs a measure with a continuous function. In particular it is nonnegative and $\|GW_X\|_\infty\le C\sqrt E$ by Fourier Cauchy-Schwarz. This energy satisfies
$$
  E'= \langle GW_X\,(D+b(U)-b(z))\rangle-z'\langle R\rangle
                                                       \quad(X>0).     \tag{5}
$$

For rigor, first convolve $W_X$ in the angle by a smooth symmetric approximate identity. Differentiate the smoothed quadratic term using (4) and $G\partial_u^2=G-1$. The terms integrated in $X$ converge to the corresponding pairings because $D,b(U)-b(z)$ and the kernel of $G$ are continuous, uniformly on compact strips, and the measures have bounded mass. The unsmoothed term from $-1$ is $-\langle W_X,D\rangle$. At each $u$ the function $U$ is continuous and increasing in $X$. The Stieltjes chain rule for a continuous function of bounded variation gives the derivative of the potential term as $\langle W_X,D\rangle-z'\langle R\rangle$ in distributions. Equivalently integrate this identity over an $X$ interval at each $u$ and then over $u$, using the same positive measure $U_X$ in either order. These two terms cancel. All remaining expressions are continuous on compact interior intervals. This proves (5), even if $U_X$ is not a density.

Near zero $E=O(X^2)$. For the kinetic term use the bounded kernel and the $O(X)$ total variation of $W_X$. For the potential use $\Phi\le C(U+z)$ and the bound on $\langle U\rangle$.

To close (5), write $a_0=V'(z)>0$. Where $U\ge z$ concavity gives $D^2\le2a_0\Phi$ by integrating the triangle below the increasing graph with slope bounded by $a_0$. Where $U<z$,
$$
        |D|=a_0(z-U)+R,\quad
        \Phi\ge a_0(z-U)^2/2,\qquad 0\le R\le V(z).
$$
Thus $|D|\le\sqrt{2a_0\Phi}+\mathbf 1_{U<z}R$. The source difference is bounded by a constant times $|D|$ by (3). The right side of (5) is bounded above by
$$
 C\sqrt{a_0}\,E + C\sqrt{E\,V(z)\langle R\rangle}
               -z'\langle R\rangle
 \ \le\ C\left(\sqrt{a_0}+\frac{V(z)}{z'}\right)E .
$$
By concavity $a_0\le V(z)/z$. As $V(z)\to0$, the coefficient is $o(1/X)$, even for a start flat to all orders. In particular on a sufficiently short interval $E'\le E/X$. Integrate from $\epsilon$ to any $X$ in this interval and use $E(\epsilon)=O(\epsilon^2)$. This proves $E=0$. Strict increase of $V$ now gives $U=z$.

## Recovering the registration and continuing

The inverse and hence $X(s,u)$ are independent of $u$ near the start. Thus $m=0$. From (2) we have $l>0$ and $n<0$ on the positive-$s$ part of this collar with our choice of normal. If $T=F_u/r$, then $T_s=mN=0$ for the chosen frame convention. Hence $F_u=r e_u$, so $F=r e+c(s)$ and orthogonality gives $c'\parallel h$. Its speed is $\sqrt{1-p^2}$. This proves (1) on an initial collar. The magnitude of $l$ there is $r_{ss}/\sqrt{1-p^2}$, by direct differentiation.

Suppose this registration reaches an interior endpoint $s_1$ with $p(s_1)<1$. Then $l>0$ on a neighborhood and $X$ continues as a regular coordinate. The comparison with the angularly constant solution of (4) extends there with the same initial $U,U_X$ on the constant-$X$ slice corresponding to $s_1$. For clarity, $V'$ now has finite positive lower and upper bounds and is locally Lipschitz because $P$ is locally Lipschitz and positive. The identity (5) still holds without the sign of $R$. We have $|R|\le C|W|^2$, $|D|+|b(U)-b(z)|\le C|W|$ and $\Phi\ge c|W|^2$ for some $c>0$. Therefore $E'\le C E$ and equality continues by Gronwall. One can use $X=\int_0^s rl$ throughout this step because it is increasing on the whole established interval and its short extension. An interior endpoint with $p=1$ would force $|l|\to\infty$ since $P>0$ there, contrary to $C^2$ regularity. This proves (1) on the entire annulus.

If the terminal trace at finite $S$ also exists, continuity fixes the position and tangent registration there. In particular an annulus with the indicated curvature-density increase near its circular start and a noncoaxial exit must have meridional normal curvature of **both** signs on every initial collar, even if one of the sign sets becomes very narrow or the starting normal curvature vanishes on the entire boundary. This conclusion alone does not exclude that two-sign alternative, a nonmonotone onset of $r^3r_{ss}$, or a change of intrinsic type before the second circle.
