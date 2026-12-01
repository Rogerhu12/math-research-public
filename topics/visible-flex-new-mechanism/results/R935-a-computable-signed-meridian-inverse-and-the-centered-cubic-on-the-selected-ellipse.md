# A computable signed inverse on the regular meridian and a centered integral for an elliptic cubic

The [eight interior growth tests](R935-eight-regular-meridian-inverses-and-a-fourth-order-bending-of-one-exact-elliptic-sphere.md) use the exact auxiliary threefold ground $b=b_{3,*}$ and prove existence through order four on the compatible horizontal elliptic material. Here both the positive and negative spectrum matter. Explicit distances from zero bound the error in the spatial fields that occur in the next signed work. The same circular linear operator is used throughout static horizontal choices of $P=L^{-1}L^{-T}$.

## Two endpoint counts enclose an entire energy spectral gap

Put $h=\rho''/\rho$, let $\mathcal H=\{u\in H^1(0,1):u(1)=0\}$, and equip it with the norm $\|u'\|_2$. Write $A_k$ for the bounded self-adjoint operator represented by
$$
\langle A_k u,v\rangle_{\mathcal H}=\int_0^1 u'v'-(k^2-1)h\,uv .
$$
The center condition is natural Neumann. The positive part of $h$ is bounded and supported away from the pole. The negative part grows at most as a constant times $(1-z)^{-2}$. Hardy's inequality $\int u^2/(1-z)^2\le4\int|u'|^2$ gives boundedness. The operator associated to the positive part of $h$ is compact by the compact one-dimensional embedding on its support. Thus $A_k$ is the identity plus a nonnegative operator minus a compact operator. Its spectrum below one is discrete with finite multiplicities on each compact subinterval below one.

Choose $0<\delta<1$. At either $\lambda=\pm\delta$ put $\gamma=(k^2-1)/(1-\lambda)$. With $P=\rho^2$ and $H=2PP''-(P')^2$, solve the ordinary initial-value problem
$$
4P^2 f''+\gamma Hf=0,\qquad f(0)=1,\quad f'(0)=0.
$$
It is exactly the homogeneous equation of the form $A_k-\lambda I$. For the fixed quartic $P=(1-z^2)(b+(1-b)z^2)$, $H'=2PP'''=-48(1-b)zP<0$ on $(0,1)$, so a negative value at $c$ stays negative up to the pole. If $H(c)<0$ and $f(c)f'(c)>0$ at some interior $c$, the growth argument excludes any further zeros and also excludes any eigenfunction at $\lambda$, since $u(1)=0$ in $\mathcal H$. Let $N(\lambda)$ be the number of zeros in $(0,c)$. This is the negative index of $A_k-\lambda I$: choose $c<d<1$ and impose a Dirichlet endpoint at $d$. The regular Neumann–Dirichlet Sturm oscillation theorem identifies the negative index with the count just obtained. It is independent of $d$. Functions vanishing on a neighborhood of one are dense in $\mathcal H$. Indeed a cutoff on $[1-2\epsilon,1-\epsilon]$ with slope bounded by $2/\epsilon$ costs $o(1)$ in energy by $|u(z)|^2\le(1-z)\int_z^1|u'|^2$. Extension by zero and approximation of a basis of any finite-dimensional negative subspace transfer the index identity to the full interval. Consequently,
$$
N(-\delta)=N(\delta)\quad\Longrightarrow\quad
[-\delta,\delta]\cap\operatorname{spec} A_k=\varnothing,\qquad
\|A_k^{-1}\|_{\mathcal H\to\mathcal H}\le1/\delta .
$$
This yields the same upper bound from a weak residual in $\mathcal H^*$ to its solution in $\mathcal H$. It applies to the entire $b$ interval when both endpoint counts hold there. For a resonant $k=3$ one may instead use unequal counts differing by one: if the ground at the true $b_{3,*}$ has known simple zero eigenvalue, the same $1/\delta$ bound holds on its energy-orthogonal complement, with the compatibility condition separately imposed.

## Keeping the orientation through a projective change

Propagate $(f,f'/k)$ in ordinary $z$ up to the first certified growth point. At each center use the existing directed ordinary Taylor recurrence twice, on the two independent fundamental initial data. The fundamental matrix for $(f,f'/k)$ is obtained by multiplying the upper off-diagonal entry by $k$ and dividing the lower by $k$. On the exact ODE the determinant is one. One component of the incoming jet is normalized to one and its removed sign is saved. The ratio in the other component belongs to $[r_0,r_1]$. Test the two endpoints to choose an output denominator whose interval hull excludes zero. For each $b$ that denominator is affine in $r$, hence nonzero on the whole interval. The output ratio is fractional linear with derivative of fixed sign. Taking the hull of directed output quotients at $r_0,r_1$ thus encloses the actual ratio for all $b$. Multiplying the removed sign by the sign of the denominator retains the actual sign of $f$. Either chart can certify growth when its ratio is strictly positive.

There is a simple bound on how many zeros could lie between successive known signs. On $h>0$, $P''>0$ gives $z^2<(1-2b)/(6(1-b))$. Hence $P\ge b$ there and $h\le P''/(2P)\le (1-2b)/b$. Between two consecutive zeros at distance $a$, integration of the ODE gives $\int f'^2=\gamma\int h f^2$ and the Dirichlet Poincaré inequality gives $a^2\gamma\sup h_+\ge\pi^2$. Thus any step interval from one certified sign of $f$ to the next whose squared length times the directed potential bound is less than nine contains at most one zero. Zeros are simple by uniqueness. Counting sign changes is exact in such a partition, including when a node with undecided sign has been skipped. The endpoint of the last sign is required to lie in the growth cone. The selected widths, the signs and ratios, the brackets of all counted zeros, and every unproved attempt are stored. Existing tests at $\lambda=0$ do not need to run again.

## A centered signed integral with a varying ground-field error

In evaluating the cubic on a selected static ellipse the calibrated $A(z),B(z)$ lie in fixed polynomial tubes $A_0+e_A$, $B_0+e_B$. The possible errors at different $z$ need not be constant. For an interval of width $h$ and center $c$, let $F(z,e)$ be the explicit density evaluated at independent nuisance parameters in their boxes. Use the centered expansion of the **nominal** scalar function $F(z,0)$:
$$
\frac1h\int_{\mathrm{cell}}F(z,0)\,dz
\in F(c,0)+\frac{h^2}{24}\,\operatorname{range}\partial_z^2 F(\mathrm{cell},0).
$$
This follows by integrating Taylor's remainder with its two signs; the integral of the odd linear term vanishes. The true variable tube correction is separately bounded on the whole cell by $e_A\partial_{e_A}F+e_B\partial_{e_B}F$, with derivatives taken on the full convex box. An interval for the static parameter $b$ may be retained throughout because it is fixed for the whole integral. This separates the true signed integral from first-derivative variation inside each cell while preserving the possible correlated ground-field changes. Bounds for absolute weak residuals and response norms are computed independently and added with both signs. A strict sign at each side of a chosen $q$ bracket and the exact quadratic dependence of the continuum work on $q$ isolate a true compatible ellipticity at that fixed mean. A certificate for this continuum choice and the actual continued binary surface describe their own inputs.

For this threefold ground the pure horizontal contraction has zero cubic work. The exact auxiliary solution for the horizontal projector in [the closed horizontal construction](R935-a-linear-horizontal-bearing-equation-and-the-cubic-over-all-meridian-widths.md) supplies one regular secondary field using only frequencies zero and six. The sixth even inverse is now known. The difference from a gauge-fixed field is therefore rigid in the zero mode. If $W_2$ changes by a rigid velocity $KX+c$, with $K^\top=-K$, the extra symmetric cubic term $dV^\top P KdX+(dV^\top P KdX)^\top$ lies in the range of $\mathcal L_X$, since it is $\mathcal L_X(-KP V)$. Hence the true horizontal cubic vanishes in this gauge as well. Angular weights rule out terms linear in $q$. With the vertical coefficient one it follows that the true work for every $\sigma$ is
$$
C(\sigma,q,1)=\sigma C(1,0,1)+(1-\sigma)C(0,0,1)+q^2 C(0,1,0).
$$
Here the three arguments are the horizontal mean, traceless part and vertical weight, in that order. The pure traceless formal evaluation is a contraction of the same symmetric multilinear expressions at a matrix parameter. No positive Euclidean elliptic body is asserted for that auxiliary matrix. These three coefficients use only the previously calibrated circular threefold ground, independent of which positive ellipse is later selected. Positive admissible intervals and thickness on a resulting true positive square root must still be tested. An exact extra root of the fifth work has not been inferred from the cubic coefficient table.
