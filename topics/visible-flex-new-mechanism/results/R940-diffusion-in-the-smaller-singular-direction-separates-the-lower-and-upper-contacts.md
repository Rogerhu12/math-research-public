# Diffusion in the smaller singular direction separates upper speed from both lower constraints

**Proved for a smooth motion, with a separate strictly parabolic estimate.** Let $U$ denote a smooth diffeomorphism from the fixed material sphere $(M,g)$ to one image surface $S$, with the surface metric. Use $K_g,K_S$ for the curvatures at the two corresponding positions. Let $\lambda\ge\mu>0$ be the two speeds and $J=\lambda\mu$. Use one parameter $0<u\le .00016$ with
$$
 \Lambda=1+u,\qquad \theta=1+.8u,\qquad
      \lambda\le\Lambda,\qquad \mu\ge1/\theta,\qquad J\ge1 .          \tag{1}
$$
The extra condition here bounds the smaller speed directly, so it is different from the [cubic graph condition](./R940-an-upper-heat-barrier-for-the-square-of-the-large-speed-divided-by-the-small-speed.md#an-entry-cost-and-one-complete-input). A former input with $\lambda\le1+u_0$ and $J\ge1$ satisfies (1) with $u=1.25u_0$ when this is within the indicated range. The complete input through the repaired middle on the new comparison $\widehat g$ from that link also meets (1) strictly at $u=.000112$.

Take a compact continuous family of embeddings, smooth in space with continuous dependence in $C^4$, satisfying (1). Suppose
$$
            \mu^2 K_S<K_g\qquad\text{at every }\lambda=\Lambda
                       \text{ on the entire motion}.                \tag{2}
$$
Then one can strictly decrease $u$ by an arbitrarily small $C^2$ change of the entire motion, preserving $J\ge1$ and the same comparison. Only a reparametrization of each image followed by a common dilation is needed. The reach-to-diameter bound is preserved and strict simultaneous marked and image displacement witnesses persist. An initial position inducing $g$ can optionally be kept fixed by turning the changes off near that initial time, in which case the dilation is time dependent and at least one. The construction respects common domain and image isometries, including a time reversal with a coordinate exchange in the version using one common dilation.

Thus at a local minimum with positive $u$ subject to these conditions, some $\lambda=\Lambda$ has $\mu^2 K_S\ge K_g$. On the scaled repaired comparison from the linked proof and $R=.29866$, this implies
$$
         R^2K_S\ \ge\ -.99784\,\theta^2 >-.9981.                    \tag{3}
$$
The corresponding estimate also holds on $H_1$ itself. This leaves a curvature gap at at least one upper contact of any such smooth minimum. It does not put all upper contacts in that gap. A [pressure tangent](./R940-the-volume-fraction-separates-both-pressure-laws-and-forces-saddle-tangents.md) is a subsequential statement at a possibly nonsmooth limiting image. It does not give (2) uniformly over all upper contacts of the approximants.

## Direction of change

In orthonormal singular coordinates, order the directions by decreasing speed. Put $\theta_1=\theta+(\Lambda-\theta)/3$, $\theta_2=\theta+2(\Lambda-\theta)/3$. Take smooth increasing cutoffs in the weak sense, $0\le b,f\le1$, with $b=0$ for speeds at most $\theta_1$ and $b=1$ from $\theta_2$ onward. Take $f=0$ up through $(1+1/\theta)/2$ and $f=1$ from one onward. Use
$$
       B=1-(1-b(\lambda))(1-b(\mu)),\qquad
       A=\operatorname{diag}(Bf(\mu),B).
$$
This defines a smooth tensor on invertible differentials. Indeed $B$ is symmetric in the two speeds. Near coincidence it is a smooth even function of their half-difference, hence smooth in the squared half-difference, with the sum itself smooth. The even-function assertion follows by Taylor expansion at zero to arbitrarily high order with remainder. If the entries of $A$ differ, then $\lambda>\theta_1$ and $\mu<1$, separated by a fixed gap. Near any repeated speed the tensor is therefore scalar.

Use a variation into the same target with initial velocity
$$
                     W=A^{ij}\nabla_i\partial_j U .                 \tag{4}
$$
The Hessian is covariant in domain and target. We use a time parameter $s$ for this variation, distinct from the motion clock. When computing its first derivative write $\mathcal L=\partial_s-A^{ij}\nabla_{ij}$, with no factor two in (4).

At $J=1$ we have $\lambda\le\theta$ by the smaller speed bound. Thus $W$ vanishes on a neighborhood, and the first variation of $J$ is zero. At $\mu=1/\theta$, the two speeds are distinct since $\lambda\ge\theta$, and the first diagonal entry of $A$ vanishes in a neighborhood. At $\lambda=\Lambda$ the second entry is identically one near the point.

For completeness, use the notation for the covariant Hessian of $U$ from the [material flow calculation](./R940-a-single-tensor-heat-flow-preserves-the-area-floor-and-upper-speed-up-to-linear-time.md),
$$
        \nabla dU^1=\begin{pmatrix}p&q\\q&r\end{pmatrix},\qquad
        \nabla dU^2=\begin{pmatrix}d&e\\e&h\end{pmatrix},\qquad
        \Delta=\lambda^2-\mu^2 .
$$
Allow smooth diagonal entries $\alpha,\beta$ in the singular frame at distinct speeds. At a stationary point of $\lambda$ one has $p=q=0$, and at a stationary point of $\mu$ one has $e=h=0$. The identities at the respective points are
$$
 \begin{aligned}
 \mathcal L\lambda&=\beta\lambda(\mu^2K_S-K_g)
          +\beta_\mu er
         -\frac{\alpha\lambda d^2+
                  \beta[\lambda(r^2+e^2)+2\mu re]}{\Delta},\\
 \mathcal L\mu&=\alpha\mu(\lambda^2K_S-K_g)
          +\alpha_\lambda qd
         +\frac{\beta\mu r^2+\alpha[\mu(q^2+d^2)+2\lambda qd]}
                    {\Delta}.                                    \tag{5}
 \end{aligned}
$$
Indeed the curvature terms follow by commuting the two derivatives as in the cubic graph proof. Differentiating the tensor coefficients in the first equation contributes only $(\partial_1\beta)r$, since the derivatives of the first and off-diagonal entries multiply $p,q$. Likewise only $(\partial_2\alpha)d$ survives in the second. The simple-speed second differentials on a matrix increment $V$ with target index first are
$$
 \frac{\lambda(V_{12}^2+V_{21}^2)+2\mu V_{12}V_{21}}{\Delta},
 \qquad
 -\frac{\mu(V_{12}^2+V_{21}^2)+2\lambda V_{12}V_{21}}{\Delta}
$$
by the two eigenvalue formulas, giving the remaining terms.

In the lower contact equation the whole result is $\mathcal L\mu=B\mu r^2/\Delta\ge0$. Thus $\partial_s\mu\ge0$ there by the spatial minimum. In the upper equation $\beta=1$, $\beta_\mu=0$, and the bracket is nonnegative. At a repeated upper speed use any fixed directional test $|dU v|$ with unit $v$ extended by radial parallel transport. The entire second differential of $U$ vanishes there by metric compatibility and stationarity of every directional stretch. The upper estimate then holds for the directional derivative, exactly as in the linked proof. In each case the first variation of the tested upper speed is at most $\lambda(\mu^2K_S-K_g)$, strictly negative by (2).

## From the estimates to an actual motion

Take $U_s=\exp^S_U(s W)$ for small common $s$. This is a continuous family of reparametrizations by diffeomorphisms, by uniform $C^1$ proximity to the original embeddings, local invertibility and degree. The construction gives a $C^2$ family in space under the indicated regularity, for example by using the pulled-back metric on the material sphere for the exponential maps. By compactness the new maximum of $\lambda$ is at most $\Lambda-cs$ for some $c>0$. If there is no upper contact this follows by the old strict gap. The lower bounds for $\mu$ and $J$ are $1/\theta-o(s)$ and $1-o(s)$. These conclusions follow by taking maxima or minima over compact position, clock and unit direction data. A sequence of extremizers for $s\downarrow0$ has limiting data among the original extremizers, and the first derivatives of the test values are continuous. The directional tests avoid any need to differentiate the ordered speeds at a coincidence.

Reduce $c$ if necessary. Dilate by $1+cs/4$ in space. Both speeds multiply by that factor and $J$ by its square. The resulting speeds satisfy (1) with $u$ replaced by $u-cs/8$ for all sufficiently small positive $s$, since the required increase in the lower bound is $(.8/\theta^2)cs/8+O(s^2)$. The area bound holds as well. The ratios of reach to initial diameter are unchanged. The two displacement functionals at a fixed witness are continuous under uniform position perturbation on the compact family. For rigid motion infima it suffices to restrict translations to a common compact set, as rotations are compact and the images are uniformly bounded. This gives the assertion for strict witnesses.

If the initial position induces the comparison, choose a small initial interval where $\lambda<\theta$ and $\mu>1/\theta$ strictly. Here (4) vanishes identically. Let the dilation rise continuously from one to its full value strictly within that interval. The strict speed gaps and $J\ge1$ suffice on the interval, the initial diameter is unchanged, and no reach is decreased. Keeping an additional terminal inequality exactly sharp would require its own variation estimate.

## A strictly parabolic version

The preceding descent only uses an initial velocity, so it does not require existence theory for a degenerate evolution. For a separate short-time estimate take
$$
       A_\varepsilon=A+\frac{\varepsilon}{J}(I+P/J)^{-1},
       \quad P=g^{-1}U^*g_S,\qquad 0<\varepsilon\le1,
$$
and use $\partial_s U=A_\varepsilon^{ij}\nabla_i\partial_jU$. The added entries in the singular frame are $\varepsilon/(\lambda w),\varepsilon/(\mu w)$ with $w=\lambda+\mu$. On smooth data this is strictly parabolic at each invertible jet and has a smooth short-time solution by the quasilinear map theorem cited in the material flow proof. For that solution there are bounds
$$
 \min J\ge1-C\varepsilon s,\qquad
 \min\mu\ge1/\theta-C\varepsilon s,\qquad
 \max\lambda\le\Lambda+Cs .                                       \tag{6}
$$
Here $C$ depends only on curvature bounds in the domain and target for the displayed range of $u$. We assert these estimates while the smooth solution exists and $s$ is sufficiently small in terms of $u,C$. They do not supply a uniform existence time independent of higher geometry or $\varepsilon$.

To see this, test the three barriers at first contact with a large strict constant $C$, in the region $.9<\mu\le\lambda<1.1$. These speed bounds are ensured prior to any first equality by restricting time. At a lower area barrier $\lambda\le(1-C\varepsilon s)/(1/\theta-C\varepsilon s)<\theta_1$ for small $s$. Thus only the added part is active. At the spatial minimum of $J$, differentiating its factor $1/J$ gives zero. The old area cancellation gives exactly
$$
                   \mathcal L J=\varepsilon(JK_S-K_g)
$$
where $\mathcal L$ now uses the new tensor. At a lower speed barrier the speeds are distinct for small time by the area bound and $\theta>1$. Here $\alpha=\varepsilon/(\lambda w)$, so
$$
   2\lambda+\Delta\,\partial_\lambda\log\alpha
       =2\lambda-\Delta(1/\lambda+1/w)
       =\mu(1+\mu/\lambda)\le2\mu .
$$
Consequently the quadratic in $d,q$ of (5) is nonnegative, giving $\partial_s\mu\ge-C_0\varepsilon$. The factor $1/J$ in the added tensor is used in this estimate.

At an upper barrier $\beta=1+\varepsilon/(\mu w)$ and
$$
       -\beta_\mu\le 2\beta/w
$$
since $\varepsilon\lambda\le2\mu^2w$ in the indicated speed range. Hence $2\mu-\Delta\,\partial_\mu\log\beta\le2\lambda$, and this coefficient is positive. The upper quadratic in (5) is nonpositive. The same upper estimate without that quadratic holds in the repeated case. It follows that $\partial_s\lambda\le C_0$ in the directional upper test. Taking $C>C_0$ with the area estimate included gives (6), using a vanishing strictly positive initial slack if needed.
