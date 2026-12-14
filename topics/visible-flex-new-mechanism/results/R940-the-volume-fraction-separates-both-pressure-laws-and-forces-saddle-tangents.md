# The volume fraction separates both pressure laws and forces saddle tangents

**Proved under the contact hypotheses of the [two-center identity](./R940-a-convex-potential-and-a-product-bound-for-the-two-reach-pressures-near-a-force-set.md#contact-geometry-and-test-identity).** Work on the limiting embedded $C^{1,1}$ sphere $S$ of reach $R$. Assume there are no diameter contacts or nontrivial circular arcs on empty tangent balls of radius $R$. Take $B=x-Rn$, $C=x+Rn$, $Y_+=B$, $Y_-=C$ for the outward unit normal $n$. Both center maps are injective. With $\sigma=\pm1$, the finite nonnegative measures $\Lambda_\sigma$ on unit tangent pairs have position projections $\mu_\sigma$. Put $\mu=\mu_++\mu_-$. Use the equations
$$
 \int\Psi\,d\nu=4\sum_{\sigma=\pm1}\sigma
                      \int L_\sigma\Psi\,d\Lambda_\sigma,
 \quad L_\sigma=\partial^2_{Y_\sigma,vv}
                    +\frac{\sigma}{2R}n\cdot\nabla_{Y_\sigma}.     \tag{1}
$$
Here $\Psi$ is any smooth test of both centers, $\nu$ a finite signed measure on the contact graph, and $v$ the unit pressure direction. All tests may be cut off identically outside a fixed compact neighborhood of the graph.

* There is one sequence $r_j\downarrow0$ along which, simultaneously at almost every directional pair of **each** pressure, the rescaled normal tends on all compact sets to a tangent-plane reflection. In tangent coordinates with first axis $v$, third axis $n(x)$, and sheet height $u$, the precise statement is
$$
 \frac{u(r_j p)}{r_j^2}\longrightarrow
        \frac{\sigma}{2R}(p_1^2-p_2^2)
                          \quad\text{in }C^1_{\rm loc}(\mathbb R^2).
                                                                    \tag{2}
$$
   This needs no assumption of common measure between the signs.
* Where the geometric Gaussian curvature has a continuous representative $K$, both pressures are carried by $\{K=-1/R^2\}$. In particular a strict $K>-1/R^2$ throughout excludes *all* nonzero pressure under (1). More generally, a locally uniform almost-everywhere lower bound strictly above $-1/R^2$ suffices.
* The test for (2) uses volume on the two sides of the sheet. We first show a bound for the differentiated test integrated against each pressure separately.

The result concerns the pressure laws under the stated hypotheses. A positive spectral-error bound alone gives no required lower bound on curvature.

## A shifted average with a thin normal direction

We use the [skew translations](./R940-skew-translations-control-the-whole-normal-graph-at-both-signs-of-reach-pressure.md) and their notation $U$ with $\nabla U(2x)=B(x)$ and $0\preceq D^2U\preceq I$. In this proof let $H=D^2U_{r^3}$, using the even convolution of radius $r^3$, and
$$
                  M_+=I-H,\qquad M_-=H .
$$
For every fixed $D>0$ we have, uniformly for $|t|\le D r^2$,
$$
 \sum_\sigma\int \int_{|p|\le1}
       M_\sigma(2x+2rp+t n)[v]\,dp\,d\Lambda_\sigma(x,v)
                                                    \le C_Dr^2 .    \tag{3}
$$
Here $p$ runs in the tangent plane, $dp$ is plane area and a matrix applied to one vector denotes its quadratic form.

To see this, in the translating test set $\tau=2r/R$ and use
$$
  \zeta=B+C+\tau A(C-B)+t(C-B)/(2R),\qquad
  \Psi=U_{r^3}(\zeta)-(|B|^2+|C|^2)/2+2R^2-\tau B\cdot AC
$$
for a constant skew matrix $A$ with norm at most one. The extra term has size and first derivatives $O_D(r^2)$ and zero second derivatives. The convolution changes the potential and gradient by $O(r^6)$ and $O(r^3)$ respectively. The value estimate and both first-derivative estimates of that test therefore remain valid up to $O_D(r^2)$. In the Hessian calculation evaluate $H$ at this **new** $\zeta$. The two directions become $v\mp\tau Av\mp t v/(2R)$, with the upper signs used for $B$. Their squared lengths are $1+O_D(r^2)$. Thus (1) again bounds the two nonnegative Hessian defects in these directions by $O_D(r^2)$ after integration. Removing the $O_D(r)$ direction changes costs the same order by positivity. Averaging over $A w=a\times w$ with $a$ uniform on the unit ball gives (3), since $2R\tau=4r$.

## The directional Hessian on the true sheet

For each $(x,v)$ choose the tangent graph as in (2). Shrink the common radius if necessary so the graphs exist on every disk used below. The heights satisfy $u(0)=0$, $Du(0)=0$ and have uniformly bounded second derivatives almost everywhere. For every smooth $w$ supported in the unit disk,
$$
 \int\left|\int w(p)\big(u_{11}(rp)-\sigma/R\big)\,dp\right|
          d\Lambda_\sigma\le C_w r^2 .                            \tag{4}
$$
It is important that the outer absolute value remains after the spatial integration.

In fact define
$$
 f(p)=v\cdot\big(\nabla U_{r^3}(2x+2rp)-B(x)
                          -2rp\,\mathbf1_{\{\sigma=+\}}\big).
$$
Then $\partial_1 f=-2\sigma r M_\sigma(2x+2rp)[v]$. Also
$$
 \int\int_{|p|\le1}
       \big|f(p)-\big(Ru_1(rp)-\sigma r p_1\big)\big|\,dp\,d\Lambda_\sigma
                                                        \le C r^3. \tag{5}
$$
To prove (5) move from $2x+2rp$ to $2y=2x+2rp+2u(rp)n$. The swept normal displacement lies in $[-D r^2,D r^2]$ for a fixed $D$. The absolute normal derivative of the scalar $v\cdot\nabla U_{r^3}$ is $|v\cdot Hn|=|v\cdot M_\sigma n|\le\sqrt{M_\sigma[v]}$ because $v\perp n$ and $0\preceq M_\sigma\preceq I$. Apply (3) and Cauchy–Schwarz at each normal offset, then integrate over this whole interval. This costs $O(r^3)$. At $2y$ the gradient is $B(y)+O(r^3)$. Since $n(y)\cdot v=-u_1(rp)/\sqrt{1+|Du(rp)|^2}$, replacing the denominator by one costs another $O(r^3)$. This proves (5). Integrate by parts against $\partial_1 w$ in (5) and use (3) at $t=0$ for $\partial_1 f$. Dividing by $Rr$ proves (4).

## A smooth function of the physical position

Let $\Omega$ be the bounded side, and $\psi$ a nonnegative radial smooth unit-mass kernel in $\mathbb R^3$, positive on the open unit ball and supported on its closure. Use
$$
     \ell_r(x)=\frac{(\mathbf1_\Omega*\psi_r)(x)-1/2}{r},\qquad
           \psi_r(x)=r^{-3}\psi(x/r).
$$
In (1) this is a function of $x=(B+C)/2$. Put $w(p)=\psi(p,0)$ and $h(p)=u(rp)/r$. Integration in the vertical variable gives
$$
     \ell_r(x)=\int w(p)\frac{u(rp)}{r^2}\,dp+O(r^2).              \tag{6}
$$
Here $h=O(r)$, $\psi_3(p,0)=0$ and the integral is over the unit disk. The error bound is uniform, so $\ell_r$ is uniformly bounded on the sheet.

Differentiate in the ambient coordinates while keeping this same graph patch and frame. For the normal and the direction $v$ this gives
$$
 \begin{aligned}
 \partial_n\ell_r &= -r^{-2}\int\psi(p,h)\,dp,\\
 \partial_v\ell_r &= r^{-2}\int\psi(p,h)u_1(rp)\,dp,\\
 \partial_{vv}\ell_r &= r^{-2}\int\psi(p,h)u_{11}(rp)\,dp
                 +r^{-3}\int\psi_3(p,h)u_1(rp)^2\,dp .
 \end{aligned}                                                     \tag{7}
$$
The differentiation holds also for the $C^{1,1}$ graph by the weak chain rule followed by integration against a smooth kernel, or by smoothing the graph first. The second term of the last line is bounded since $u_1(rp)=O(r)$ and $\psi_3(p,h)=O(r)$. Replacing $\psi(p,h)$ by $w(p)$ costs $O(r^2)$ inside each integral. Thus (4) and the exact factor
$$
           4L_\sigma\ell_r=
                       \partial_{vv}\ell_r+(\sigma/R)\partial_n\ell_r
$$
give a uniform bound on $\int|L_\sigma\ell_r|\,d\Lambda_\sigma$. In the equation for $\partial_v\ell_r$ the contribution of $\sigma r p_1/R$ with weight $w$ vanishes by oddness. Equation (1) of the skew translation proof, applied to $y=x+rp+u(rp)n$, gives
$$
       \int\sup_{|p|\le1}|u_1(rp)-\sigma r p_1/R|^2
                                     d\Lambda_\sigma\le Cr^4 .
$$
We have proved the uniform bound
$$
 \int\left(|L_\sigma\ell_r|+|\partial_v\ell_r|^2\right)
                                         d\Lambda_\sigma\le C.    \tag{8}
$$

## Separating the measures without differentiating the opposite center

At $\Lambda_\sigma$-almost every directional pair, each subsequential $C^1_{\rm loc}$ limit of $u(rp)/r^2$ has the form
$$
        U_0(p)=\sigma p_1^2/(2R)+b(p_2),\qquad
        b(0)=b'(0)=0,\quad |b''|\le1/R\quad\text{a.e.}              \tag{9}
$$
Indeed compactness follows from the uniform $C^{1,1}$ graph bound. The single-component conclusion of the skew translation proof gives the first derivative, and the two tangent ball inequalities on the original graph give
$$
 |D^2u(y)[a]|\le R^{-1}\sqrt{1+|Du(y)|^2}(|a|^2+(a\cdot Du(y))^2)
$$
at almost every $y$, by the second-order expansion in the tangent ball bounds there. This passes to the limit as the slopes tend to zero. By radial symmetry in (6), (9) implies $\liminf_{r\downarrow0}\sigma\ell_r(x)\ge0$ at almost every such pair.

We claim that $\ell_r\to0$ in $\mu$-measure. Fix a smooth nonnegative $\chi$ vanishing on a neighborhood of $(-\infty,0]$, and set $a_r=\chi(\ell_r)$. For the negative pressure, $a_r$ and $\chi'(\ell_r)$ tend to zero almost everywhere. By (8),
$$
 \int(|a_r|+|\partial_v a_r|)\,d\Lambda_-\longrightarrow0,\qquad
 \sup_r\sum_\sigma
      \int\left(|L_\sigma a_r|+|\partial_v a_r|^2\right)d\Lambda_\sigma
                                                      <\infty.      \tag{10}
$$
The derivative convergence uses Cauchy–Schwarz and the bounded convergence of $\chi'(\ell_r)$ in the square integral against $\Lambda_-$. The uniform second derivative estimate uses the chain rule and (8).

Test (1) with $a_r\Psi$ and pass to a subsequence of any sequence decreasing to zero. The products $a_r\Lambda_+$ have a weak measure limit $\lambda\ge0$, after extraction. Terms containing $L_\sigma a_r$ or $a_r\nu$ have finite signed measure limits on the graph. The mixed term on the minus side tends to zero by (10), while on the plus side it contains only $\nabla_B\Psi$. Including the drift on the plus side with this first derivative term, we obtain
$$
    \int\partial^2_{B,vv}\Psi\,d\lambda
           =\int \nabla_B\Psi\cdot dV+\int\Psi\,dW                \tag{11}
$$
for a finite vector measure $V$ and scalar measure $W$ supported on the graph. The same extracted measures work for every test by weak compactness on the compact graph and its compact unit tangent bundle.

Use $\Psi=f(C)g(B)$ for arbitrary smooth $f$ and for $g$ equal in turn to $1$, each coordinate of $B$ and $|B|^2/2$ on a neighborhood of the graph. Smooth functions of $C$ are dense in continuous functions on the graph, by injectivity, compactness and polynomial approximation. Taking $g=1$ gives $W=0$. The coordinate tests then give $V=0$. The quadratic gives $\lambda=0$ since $|v|=1$. No spatial regularity of the inverse map to $C$ is required.

Consequently $\int a_r\,d\mu_+\to0$. Using instead $\chi(-\ell_r)$ interchanges the two signs and the roles of $B,C$, giving the same conclusion for this cutoff on the minus side. With cutoffs equal to one from any prescribed positive threshold onward, this proves the claim.

## Consequences for the normal and the metric

Choose one sequence $r_j\downarrow0$ with $\ell_{m r_j}\to0$ $\mu$-almost everywhere simultaneously for each positive integer $m$. For instance ensure that the sum of the measures where $|\ell_{m r_j}|>1/j$ over $m\le j$ is less than $2^{-j}$. For each subsequential limit (9), (6) now implies
$$
  \int w(p)\left[\frac{m^2p_2^2}{2R}+\sigma b(mp_2)\right]\,dp=0
                      \qquad(m=1,2,\ldots).
$$
The bracket is nonnegative and continuous by (9), and the weight is positive on the open disk. This forces $b(t)=-\sigma t^2/(2R)$ on the entire line. All subsequential limits agree, proving (2).

The rescaled horizontal unit normals $N_j(p)=R n_h(x+r_j p+u(r_j p)n)/r_j$ converge locally uniformly to $(-\sigma p_1,\sigma p_2)$ with uniformly bounded Lipschitz constants. Their Jacobians are $R^2K(x+r_jp+u(r_jp)n)$ almost everywhere, by the [horizontal graph determinant formula](./R940-skew-translations-control-the-whole-normal-graph-at-both-signs-of-reach-pressure.md#continuous-gaussian-curvature-determines-the-other-derivative-too). Those Jacobians converge in distributions to $-1$ by the weak continuity argument there. This proves both curvature assertions. In particular the conclusion holds for an exact $C^{1,1}$ realization of a fixed metric with continuous curvature in the frame sense specified in that proof. The argument does not imply that approximate realizations at a positive limiting error have that curvature.


## Application to the fixed repaired middle

The [physical bridge and its endpoint](./R940-a-physical-change-of-the-middle-turn-with-a-full-bridge-under-0-128-ppm.md) have reach at least $.299$. Thus the particular metric $H_1$ induced by its $C^2$ endpoint has continuous $K\ge-1/.299^2$. Its curvature form has this density even though the parametrization only needs two continuous derivatives, by the frame calculation in the skew translation proof applied to the endpoint itself. For an exact $C^{1,1}$ realization of $H_1$ the same frame calculation gives the same curvature almost everywhere. Consequently at $R=.29866$ a sphere realizing this metric under the contact hypotheses above cannot carry nonzero pressure satisfying (1), since $-1/.299^2>-1/.29866^2$. The force $\nu$ must then vanish as well. This conclusion neither asserts the existence of such a realization nor transfers its curvature to a motion with a positive metric error.

## Independent check of the pressure separation

The key localization in (11) was independently checked against the preceding skew-translation estimates. Push the finite zeroth and first order coefficient measures to the compact center-pair graph before using the three choices of $g$. The map from this graph to its $C$-image is a homeomorphism by compactness and injectivity; restricted polynomials in $C$ are therefore dense in continuous tests there. The test $g=1$ eliminates the pushed scalar measure, and the three coordinate tests eliminate each component of the pushed vector measure. With these gone, $g=|B|^2/2$ and $f=1$ eliminate the entire positive measure on the directional bundle by its unit trace. Distinct directions over a single point never need to be separated by functions of $C$.

The thin-normal-offset estimate (3), the one integration by parts in (4), and the bound (8) were checked with the factors from $x=(B+C)/2$. No convergence of second derivatives of the positive-error metric is used. The conclusion for the repaired middle depends on an exact realization and on all the stated contact hypotheses; the positive-error case remains the saddle-tangent statement (2).
