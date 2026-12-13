# Strict physical descent on a whole time interval with the target metric fixed

**Proved.** Let $M$ be a real analytic two-sphere, $g$ one real analytic Riemannian metric, and $F_t$, $0\le t\le1$, a continuous motion in $C^2$ of embedded spheres. Suppose that each $F_t$ is real analytic in the material coordinates. No joint analyticity, common complex radius or time derivatives are required. Write
$$
       E(F)=\max_{t,p,\ |v|_g=1}\big|\,|dF_t(v)|^2-1\big|.
$$
Whenever $0<E(F)<1$ there are a vector polynomial $P$ in the three world coordinates and time, and numbers $a,c>0$, such that for **every** $0<h<a$ the physical motion
$$
             F_{t,h}=F_t+h P(t,F_t)
       \quad\text{satisfies}\quad E(F_{\cdot,h})\le E(F)-ch .            \tag{1}
$$
The same $g$, material labels, initial time and final time are used throughout. The correction may change the initial position. Strict marked, unmarked and whole-time reach-to-initial-diameter margins persist. Fixed finite orthogonal symmetries can be retained as specified below. One may impose any finite number of exact poses at times having strictly smaller error than $E(F)$.

The essential point is the absence of a stress of **either sign combined** on the true maximizing directions. The argument allows a continuum of maximizing material points and times, separate upper and lower active directions at the same label, saddle regions and parabolic points. In particular there is no requirement that the active points form a finite set or avoid the mirrors. The statement does not include a uniform lower bound on $ac$ along successive refits.

## The single-position alternative

Fix one maximizing time, put $X=F_t$, $A=X^*g_{\rm Eucl}$ and $e=E(F)$. In the compact unit tangent bundle take the two active sets
$$
 \mathcal K_\sigma=\{(p,v): |v|_g=1,\ A(v,v)=1+\sigma e\},
                  \qquad \sigma\in\{+1,-1\}.
$$
Use their disjoint union with the sign as a coordinate. For an arbitrary smooth displacement $V:M\to\mathbb R^3$ consider
$$
               \sigma\, dX(v)\cdot dV(v).                               \tag{2}
$$
If no $V$ makes this strictly negative on the entire compact set, the linear space of the functions (2) is disjoint from the open cone of strictly negative continuous functions. Separation and representation of positive functionals on continuous functions give a nonzero finite positive measure $\lambda$ on the signed set annihilating (2). Indeed the separating functional vanishes on the linear space and is nonpositive on all nonpositive functions by continuity. Set
$$
        S=\int \sigma\, v\otimes v\,d\lambda
$$
as a symmetric contravariant tensor measure on $M$, meaning that the unit directions are pushed to their base points. The local equilibrium equation is
$$
     \int \partial_i X\cdot\partial_j V\,dS^{ij}=0                       \tag{3}
$$
for every test supported in a chart. The measure $(A-g):S$ equals $e$ times the base pushforward of $\lambda$, even at points where both signs occur. In particular $S$ is nonzero. All tensors in this argument are intrinsic to the material labels, and (3) allows arbitrary physical variations including both normal and tangential components.

## What a stress could support

There is no straight segment in $X(M)$. In fact, a line containing an open subinterval in this compact surface would continue in it past either finite endpoint of any maximal such interval. At the endpoint use the local analytic defining function of the embedded surface restricted to the line and the identity theorem. This contradicts boundedness.

We record two consequences of (3).

* **One smooth direction on a patch is impossible.** Suppose on an open patch $S=Z\otimes Z\,\mu$ for a smooth nonvanishing vector field $Z$ and a signed scalar measure. Rescale $Z$ and $\mu$ so that $U=dX(Z)$ has length one. In a flow box with $Z=\partial_x$, (3) is $\partial_x(U\mu)=0$. Dotting with $U$ and using $U\cdot\partial_x U=0$ gives $\partial_x\mu=0$, hence $(\partial_x U)\mu=0$. A scalar measure constant in the first variable in this sense is ordinary Lebesgue measure in that variable times a transverse measure. Indeed test functions with zero integral along each $x$ interval are derivatives of compactly supported functions, and tensoring the remaining integrals with one fixed unit-integral bump gives this description. At any point in the support the whole local $x$ interval belongs to the support, and $U$ is constant along it. This gives the excluded straight segment.
* **Support in a proper analytic zero set is impossible.** Suppose the support lies in the zero set of a nonidentically zero analytic function on the connected surface. If the support is nonempty, choose a coordinate box meeting it and the least order of a nonzero partial derivative of this function at any support point in that box. The order is finite by analyticity and at least one. A suitable derivative of order one less vanishes on the entire support in the box and has nonzero differential at one of its points. Shrink there and straighten its zero set to $y=0$. Test (3) with functions $yW$ for arbitrary smooth compactly supported vector functions $W$. This gives $\sum_i\partial_i X\,S^{iy}=0$, so both entries $S^{iy}$ vanish by immersion. Symmetry now leaves only the $xx$ entry, excluded by the first consequence. The same local argument works whenever near a support point the support lies in a smooth curve.

## Using both spectral faces

Consider the analytic scalar functions
$$
        d_\pm=\det\big(g^{-1}A-(1\pm e)I\big).
$$
If neither vanishes identically, the support lies in the proper analytic zero set of $d_+d_-$. If both vanish identically there is a nonsingular tangent line field given by the larger eigendirection at every point. On a two-sphere it can be oriented globally by simple connectivity. On the standard sphere a continuous unit tangent field would homotope the identity to the antipodal map by following the great semicircles in those directions, contradicting their opposite degrees.

It remains to treat exactly one identically vanishing determinant, say $d_\sigma$. If $A=(1+\sigma e)g$ identically, take $V=-\sigma X$ for strict negativity. Otherwise
$$
         f=d_{-\sigma}\,
                 |A-(1+\sigma e)g|_g^2
$$
is a nonidentically zero analytic function. Off its zero set, every active direction is in the single simple eigenline for $1+\sigma e$. Locally the line has a smooth unit section and $S$ has the first excluded form. Thus $S$ is supported on the zero set of $f$, which is also impossible. This finishes all cases and proves strict descent in (2).

The proof also works for any connected compact analytic embedded surface on which $A$ does not have the two distinct extreme eigenvalues everywhere at any maximizing time. For example, equality of the total area of every pose with that of the fixed target rules out this last exception, because its area ratio would be the constant $\sqrt{1-e^2}$. The descent itself is unrestricted in area.

## One polynomial for all times

At the chosen time we can take $V=P_0(X)$ for a polynomial vector function. Extend a smooth $V$ first to a neighborhood using a smooth retraction onto the embedded surface, and cut off inside a cube. Tensor Bernstein polynomials on that cube converge with their first derivatives. For the latter assertion each differentiated polynomial uses the forward difference quotients as coefficients with degree reduced by one in that variable. The quotients converge uniformly to the corresponding sampled derivative by uniform continuity. The binomial weights concentrate uniformly at the argument by their variance bound. This proves the claim, and strict negativity on the compact active set survives approximation.

Now form the compact space of signed unit directions including all times. The old objective on it is $\sigma(A_t(v,v)-1)$. The polynomial found at a maximizing time gives a uniform negative derivative on its maximizing fiber. By compactness this property, with some negative margin, holds at every global maximum in an open time neighborhood. Use a finite cover of the maximizing times and the complement of that closed time set. Take a continuous partition of unity in time, using zero displacement on the complement. This yields a finite sum of fixed world polynomials with continuous time coefficients giving a strictly negative derivative on the global maximizing set. If exact times of lower error are prescribed, multiply first by the product of the squared time differences from those times, positive on the compact maximizing set. Approximate the original continuous coefficients by time polynomials, retaining this exact factor. This gives $P$.

For any fixed finite group acting by $g$-isometries on the material surface, by isometries of the interval and by orthogonal transformations in space, if the original motion intertwines these actions, average the polynomial under the actions. The maximizing set is invariant, the derivative is linear in the displacement and all summands are strictly descending. To keep prescribed lower-error times in this version include their entire finite orbits. For zero displacement on neighborhoods instead, the coefficients can be left continuous rather than polynomial in time.

The derivative bound holds with half its margin on a neighborhood of the maximizing set. Off that neighborhood compactness gives a strict old value gap. The exact new objective is quadratic in $h$ with uniformly bounded coefficients. This gives (1) on reducing $a$ and choosing $c>0$. The motion remains continuous in $C^2$ and analytic in space. The two motion distances are continuous in the uniform norm by the triangle inequality, as is the initial diameter. For a strict tube margin choose a fixed radius between the required radius and the infimum of the original reaches. The compact normal layers at this radius are embeddings with nonsingular differential. They persist by $C^1$ openness of embeddings on a compact domain, uniformly by compactness of the original motion in $C^2$. Reducing $a$ once more absorbs the change of initial diameter.

## Relation to a fixed-input search

If the initial error is positive, (1) can be applied any prescribed finite number of times, stopping early only at zero error. Each application keeps the same analytic $g$ and the same time interval. The resulting curves can even be required to stay in any prescribed open $C^2$ neighborhood by summably small steps. This gives neither a vanishing limit of the errors nor a positive lower bound on the useful sizes of the steps. The analytic hypothesis here concerns the whole material sphere. Analyticity separately in the interiors of spline elements does not suffice for the zero-set argument across their seams.
