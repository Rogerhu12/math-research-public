# A closed symmetric reference with two resonant asymptotic circles and a regular moving interface

**R643.** For every sufficiently large integer $m$ there is a smooth embedded reference sphere, invariant under a proper half-turn $Q$, with the following properties.

* A middle circle fixed as a set by $Q$ separates the sphere into two disks interchanged by $Q$. It has everywhere nonzero normal curvature. The two second-form matching conditions of [R641](R641-a-reversible-cauchy-chart-for-a-moving-rim.md) hold on the reference.
* On opposite sides of the middle circle, at distances comparable to $1/m$, there are two closed asymptotic circles, also interchanged by $Q$. The intermediate annulus has strictly negative curvature. Both circles have a double return with precisely the order-$m$ resonance of [R637](R637-variable-torsion-and-one-stationary-side.md).
* Each disk with the induced metric admits a nonconstant continuous family of actual isometric embeddings, fixed on its entire outer cap up to the corresponding asymptotic circle. This family reaches the middle interface and extends across it on a common positive collar for that $m$. The reference is the zero member. The middle interface remains noncharacteristic.

The two independent disk families need to be matched for nonzero parameters. The construction realizes the entire reference matching, the stationary open caps, the emergence of the deformation, and transport all the way to a regular matching circle in **one** metric. The widths and allowable parameters of the nonlinear solutions need not be uniform as $m$ grows.

## 1. Equivariant transverse jets

Use the [reversing unknot](R640-a-zero-framed-reversing-half-turn-and-a-moving-rim.md) $\gamma$ with arclength $s$ starting at the bottom pole, period $L$, and its signed frame $T,N,B$. Thus
$$
 \gamma(-s)=Q\gamma(s),\quad T(-s)=-QT(s),\quad N(-s)=-QN(s),\quad B(-s)=QB(s).
$$
Here the rotation axis is the vertical line through the origin. The torsion $\tau$ is strictly positive and even, the signed curvature $k$ odd. Take a smooth positive even $H$. Then $\int kH/\tau=0$ and
$$
 w=(kH/\tau-q)/2,\qquad h' = wh,\quad h(0)=1,\quad q=\tau'/\tau
$$
give an even positive periodic $h$. We can arrange
$$
 J_0=\overline{h(kq/2+HV/\tau)}\ne0,\qquad
 V=-\tau^2/2-q'/4+q^2/8.
$$
Indeed $V(0)\ne0$ by R640. Use the variation of R637 with an even unit integral bump at zero. The first moment stays zero by parity, the variation of $\log h$ tends uniformly to zero and the variation of $J_0$ tends to $V(0)/(L\tau(0))$.

Take the family of actual ribbons
$$
 X(s,y)=\gamma(s)+yN(s)+
 \left[t+\tfrac12 H(s)y^2+b\,k(s)y^3+e\,k(s)y^5\right]B(s).
$$
All have $X(-s,-y)=QX(s,y)$. We use bounded parameters near fixed values and a sufficiently narrow common ribbon. At $t=0$ the first and second forms along $y=0$ have entries $(1,0,1)$ and $(0,\tau,H)$. Choose normal $B$ there. The nearby fast asymptotic field is $D=\partial_s+f(s,y)\partial_y$, where $f$ is the small root of
$$
 X_{ss}\cdot n+2 f X_{sy}\cdot n+ f^2 X_{yy}\cdot n=0.
$$
At $t=0$ one has $f(s,0)=0$, $f_y(s,0)=w(s)$. In fact $n_y=-\tau T-HN$, $N''\cdot B=\tau'$, giving $\partial_y(X_{ss}\cdot n)=\tau'-kH$. At arbitrary small $t$, along $y=0$ the tangent vectors are $T-t\tau N,N$, so the normal stays $B$ and the second-form entries are exactly $(-t\tau^2,\tau,H)$. In particular $\partial_t f(s,0)|_{t=0}=\tau/2$.


## 2. Three independent return coefficients

On the section $s=0$ let $P$ be the first return in the $y$ coordinate after increasing $s$ by $L$. Work with real germs on one fixed interval, decreasing it as needed. Reversibility gives $P(-P(y))=-y$. This follows by traversing any trajectory backwards and applying the half-turn. The new transverse parameter $r=(y+P(y))/2$ has positive derivative. Put
$$
 D_0(r)=P(y)-y .
$$
It is smooth and even, since $-P(y)$ has parameter $-r$ and the same displacement. Use Taylor coefficients in $r$, denoted by $[r^j]$. When $t=0$ the constant term vanishes and $P'(0)=h(L)=1$. For any fixed $b,e$,
$$
 \partial_t D_0(0)\big|_{t=0}=\int_0^L \frac{\tau}{2h}\,ds>0 .
$$
The moving origin of the $r$ coordinate contributes zero since the displacement has vanishing first derivative there.

At $t=0$ vary the normal height by $k(s)y^j$ for $j=3$ or 5. The first variation of $n$ begins with $-jk\,y^{j-1}N+O(y^j)$. This follows by differentiating its two orthogonality conditions, using the identity first form at zero. Direct variation of $X_{ss}$ starts at order $j$. Hence the change of $X_{ss}\cdot n$ starts with $-jk^2 y^{j-1}$. The mixed coefficient changes by $O(y^{j-1})$ and the last coefficient by $O(y^{j-2})$. In the asymptotic equation they have the additional factors $f$ and $f^2$. Thus
$$
 \delta f=\frac{j k^2}{2\tau}y^{j-1}+O(y^j).
$$
Since the original trajectory from $x$ is $h(s)x+O(x^2)$, variation of constants gives
$$
 \delta [r^{j-1}]D_0=\int_0^L \frac{j k^2 h^{j-2}}{2\tau}\,ds>0.
$$
All lower coefficients are unchanged. Indeed changing $y$ to the midpoint variable in this variation costs an additional order because $P(y)-y=O(y^2)$. These derivative formulas are independent of the parameters $b,e$ on $t=0$. Finite arbitrary values of these two parameters are allowed by shrinking the ribbon. First choose $b$ to make $[r^2]D_0=0$, then $e$ to give $[r^4]D_0=C$ with $C$ of the same sign as $J_0$, for example $C=J_0$.


## 3. Splitting the fourth order return

Keep this $e$ fixed, and denote the selected $b$ by $b_0$. Write $D_0(r;t,b)=W(r^2;t,b)$. The function on the right is smooth up to zero in its first argument, jointly with the other two. This follows by even Taylor expansion with remainder to arbitrarily high order, using $(2r)^{-1}\partial_r$ for each derivative in the squared variable. For the implicit function theorem one can extend through zero to any fixed finite order by the Taylor polynomial on the negative half. At $(0;0,b_0)$ the pair $W,W_z$ vanishes, where $z$ denotes the first argument. Its Jacobian in $t,b$ is triangular with positive diagonal by Section 2. For small $a>0$ solve
$$
 W(a^2;t(a),b(a))=W_z(a^2;t(a),b(a))=0.
$$
The solutions are smooth functions of $a^2$ up to zero by uniqueness. Taylor's integral formula gives
$$
 W(z;t(a),b(a))=(z-a^2)^2 C_a(z),\qquad
 C_a(z)=\int_0^1(1-u) W_{zz}(a^2+u(z-a^2);t(a),b(a))\,du .
$$
As $a,z\to0$, $C_a(z)\to C\ne0$. Since $W(0;0,b)=0$ for all $b$, we get
$$
 t(a)\sim a^4 C\bigg/\int_0^L\frac{\tau}{2h}\,ds .
$$
In particular the middle curve $y=0$ is noncharacteristic everywhere. Its $L$-entry in the second form has a strict fixed sign by Section 1, which suffices in [R641](R641-a-reversible-cauchy-chart-for-a-moving-rim.md) after choosing the normal.

There are exactly two fixed points near zero, $y=\pm a$ on the section. Indeed for $D_0=0$ we have $y=r$. At either fixed point $P'=1$ and $dr/dy=1$. The coefficient of $(y\mp a)^2$ in the return displacement is $4a^2 C_a(a^2)$. The corresponding trajectories are smooth simple asymptotic circles
$$
 y_\pm(s)=\pm a h(s)+O(a^2)
$$
in every fixed differentiability order, by the smooth ODE and the size of $t(a)$. They are exchanged by $Q$. The only periodic fast trajectories in this small annulus are those circles because the return is strictly increasing.

Take arclength increasing with $s$ on each circle, starting on the section. Use the oriented tangent, surface conormal and surface normal as the signed frame there. Since the circles are asymptotic, these give exactly the signed Frenet equations of R637, even at inflections. They converge smoothly to $T,N,B$ in the original parameter. In particular the torsion is positive, the signed curvature changes sign, the transverse normal curvature is positive and there is a curvature zero with nonzero $V$ close to the original pole (use the sign change there, or the isolated odd-order zero in R640). Let $L_a$ be the length, and define $q_a,w_a,h_a,J_a$ on each new circle by the same arclength formulas as above. In its Fermi coordinates the return derivative is $\exp\int w_a=1$, so $\int k_a H_a/\tau_a=0$ and $h_a$ is periodic with $h_a(0)=1$. Thus $J_a\to J_0$. Reversal together with $Q$ preserves $H_a,\tau_a,V_a$, changes the signs of $k_a,q_a,w_a$ and identifies the two normalized $h_a$ by reversal. Hence the two $J_a$ agree.

To compute the coefficient $c_a$ used in R637, use the local map from the old section to the Fermi section at the basepoint, following the fast field for a short signed time. Its transverse derivative $\lambda_a$ is positive and tends to 1, since at $a=0$ the two sections have the same tangent $N$. Under this conjugacy a quadratic displacement coefficient is divided by $\lambda_a$. In Fermi distance $v$, integrating $v'=w_a v+w_{2,a}v^2+O(v^3)$ for one period gives the coefficient $L_a c_a$ with $c_a=\overline{h_a w_{2,a}}$. Hence
$$
 c_a=\frac{4a^2 C_a(a^2)}{L_a\lambda_a},\qquad
 \frac{c_a}{J_a}\sim\frac{4C}{LJ_0}\,a^2.
$$
The two values of $c_a$ agree, since reversal inverts the return and simultaneously negates Fermi distance. This quotient is positive near zero. By continuity it equals $1/((m+2)(m+3))$ at some $a_m\sim\sqrt{LJ_0/(4C)}/m$ for every sufficiently large integer $m$. The second-jet choice of R637 is thus realized on each of these actual ribbons. Its proof after the choice of that coefficient uses only the realized jets and the smooth higher coefficients of the reference. In particular no further change of its metric is required.


## 4. An actual cylinder of ordinary evolution

Fix $m$ and $a=a_m$ from now on. On the intermediate annulus let $\Phi_z$ be the flow of $D$ for time $z$, and put
$$
 R(s,y)=\frac1L\int_0^L \pi_y\Phi_z(s,y)\,dz .
$$
Work on a slightly larger ribbon for this definition. We have $R_y$ bounded below by a positive constant, since the vertical differential of a scalar smooth flow is a positive exponential with bounded exponent. On either boundary circle $R$ equals the average of its periodic height, thus equals $\pm a\overline h+O(a^2)$. In the open intermediate annulus
$$
 DR=(\pi_y\Phi_L(s,y)-y)/L
$$
never vanishes. A zero would give an additional periodic orbit. Throughout this annulus $R_s=O(a)$ by smooth dependence from $a=y=0$ with partial derivative taken at fixed $y$. The other asymptotic slope tends to $-2\tau/H$, bounded away from zero. Consequently every intermediate level of $R$ is a smooth noncharacteristic graph over the full circle for both fields. The entire curve $y=0$ has $R=O(a^4)$, since $f(s,0)=O(t(a))$ uniformly and the flow time is bounded.

Apply the one-sided conclusion of R637 to one circle with its stationary side pointing away from the intermediate annulus. One may use either sign of transverse distance for its moving side, solving on that punctured half and using the reference on the other. Choose a level of $R$ so close to that boundary that it lies strictly inside the common moving collar of R637. At this level the actual periodic Cauchy data converge in each fixed smooth norm to the reference data as the deformation parameter tends to zero. This uses the smooth solution on the punctured collar, away from its limiting characteristic. We claim that all sufficiently small members continue to a level *beyond the whole waist*, for instance $R=\mp a\overline h/2$ when starting from the $\pm$ circle.

In coordinates $(s,R)$ the reference has strictly negative $K$ and $L_{\rm II}=II(\partial_s,\partial_s)$ bounded away from zero on this compact subcylinder. Here $\partial_s$ holds $R$ fixed. For the second-form entries $(L_{\rm II},M_{\rm II},N_{\rm II})$ eliminate the last by
$$
 N_{\rm II}=(M_{\rm II}^2+K\det g)/L_{\rm II}.
$$
The principal rows of Codazzi in $R$ are $\partial_s M_{\rm II},\partial_s N_{\rm II}$, with smooth terms of order zero from the prescribed metric. The two characteristic eigenvalues are $(M_{\rm II}\pm\sqrt{-K\det g})/L_{\rm II}$. Thus exactly the symmetrization of R641 applies, including for nondiagonal $g$ and either sign of time. The smooth reference on the compact cylinder has a finite uniform Sobolev bound, say in $H^6$, and positive separation and denominator margins. Cover the finite evolution by finitely many short time intervals given by the local existence estimate on twice that bound with halved margins (enlarge the bound if needed). Continuous dependence on each successive interval gives an open neighbourhood of the initial reference data that reaches the last level with the same margins. Smoothness for each smooth input follows by higher differentiated estimates there.

Darboux integration from the given actual initial slice is single-valued by flatness and its identity Euclidean monodromy. The continuation agrees on overlaps by uniqueness and is $C^2$ continuous in the parameter, including in the limit to the reference. Injectivity on compact pieces persists by $C^1$ openness of embeddings. The same construction from the opposite boundary gives the two independent families. The nonzero leading coefficient at either departure circle guarantees they are nonconstant on the corresponding disks. The reference and its entire middle strip are invariant under the given half-turn. For the nonzero members the noncharacteristic margin at $y=0$ persists after decreasing the parameter interval, with $m$ held fixed. Nothing in this extension argument asserts equality of the two outgoing sets of Cauchy data.


## 5. Closing the reference and the stationary ends

We give the framing detail since an arbitrary choice of a transverse ribbon on an unknot need not admit the two disks used above. In the notation of R640 the increasing half of the curve has horizontal component $W_*(z)$ and the other has $-W_*(z)$, $0<z<1$. Let $E$ be the normalized normal-plane projection of the horizontal vector $iW_*/|W_*|$ used on **both** halves. It satisfies $E(-s)=-QE(s)$. At the bottom and top $E\times T$ is respectively minus and plus the vertical vector, exactly $B$. The change of the lifted relative normal angle on the increasing half is zero by the half-arc calculation of R640. Thus
$$
 B=\cos\phi\,(E\times T)+\sin\phi\,E
$$
with smooth real $\phi$, zero at both poles, odd under reversal. Indeed the lift based at zero returns to zero at the other pole, and the parity follows by uniqueness of the lift. First homotope the angle to zero. This preserves the equivariant framing with conormal given by the normal vector crossed with $T$.

For clarity, a framed isotopy from here to a round circle is as follows. On the increasing half use a lift $\psi$ of $\arg W_*$ and continuously replace it by $(1-u)\psi$ for $0\le u\le 1$, keeping modulus and height, with the other half specified by $Q$. At either pole the horizontal odd function in the regular local variable factors as that variable times a smooth even nonvanishing function. The angular change is therefore smooth across the poles, and the new horizontal derivative there stays nonzero. The two arcs stay disjoint by their opposite nonzero horizontal components. Transport the projected $E$ by the very same prescription using the current horizontal component and unit tangent. Projection is never zero by strict positive vertical derivative in the interior of the increasing arc and perpendicularity at the poles. At the planar end $E$ is constant along the positive second coordinate axis. Interpolate the planar parametrized oval linearly to
$$
 \big(\tfrac12\sin(2\pi s/L),0,\tfrac12(1-\cos(2\pi s/L))\big).
$$
Both have strictly increasing heights and positive first coordinates on the increasing half, and the same nonzero signs of the horizontal derivatives at the endpoints. The interpolation is consequently embedded, and $E\times T$ ends at the outward sphere normal.

Reverse this isotopy. It gives a path of embedded narrow ribbons by using displacement $y$ in the current conormal, with a single sufficiently small width by compactness and transversality. At its beginning use the actual round spherical collar, interpolating its order-two and higher terms to zero. At its end interpolate in the order-two and higher terms of Section 1 at $t=0,b=b_0$, then vary $(t,b)$ to $(t(a),b(a))$. All operations commute with the involution $(s,y)\mapsto(-s,-y)$ and $Q$ in space. The higher terms are uniformly small in $C^1$ on sufficiently narrow ribbons. The last parameter changes are small in $C^1$ there for all sufficiently large $m$. Smooth time reparametrization may be used at the joins.

This ribbon isotopy extends on a narrower ribbon to an ambient isotopy commuting with $Q$. Extend its velocity along the normal tubes of the current ribbons and use smooth cutoffs both in normal distance and near the two ribbon edges. A uniform tube exists on the smaller compact ribbons by smooth dependence, compactness of the time interval and injectivity. Average the extended velocity with its pushforward by $Q$, preserving it on the smaller ribbons, and integrate the compactly supported time-dependent vector field. The image of the initial round sphere is the desired embedded closed reference sphere. Its two complementary disks are interchanged because that holds initially and the isotopy is equivariant. Each departing solution now uses the unchanged reference outside its own circle and the prescribed extension up through and slightly beyond the waist. At the departure the glued regularity is that of R637, in particular at least $C^2$. Compactness and $C^1$ closeness on each slightly enlarged disk give the claimed embeddings.

This closes only the reference. For example, for reflected copies at the same parameter the remaining equalities are exactly evenness in arclength of the two entries in R641, after aligning the basepoint at the lower fixed point. A rigid placement of the second stationary cap is free if the required grip lies on the first. Neither these equalities for a whole nonconstant interval nor the quantitative displacement and reach inequalities for a closed moving surface follow from the construction.
