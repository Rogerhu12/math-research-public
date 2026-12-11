# A common negative-curvature rectangle for genuinely curved data of both signs and straight data

In local material coordinates $x,y$ with old side $y\le0$, consider the same metric at every phase,
$$
 g=dx^2+(1+x^2y_+^4)dy^2,\qquad y_+=\max(y,0).
$$
Its Gaussian curvature on the new side is $-y^4/(1+x^2y^4)^2$, negative immediately. A common rectangle of the new side can realize either of the following boundary data on an open segment of $y=0$:

* An affine isometry of the old side into a plane.
* A unit-speed circular cylindrical isometry, in possibly oblique coordinates, with constant signed second form $k(1,q)^T(1,q)$, $.04\le |k|$, $|q|\le.6$ and $|k|(1+q^2)\le1.059$. Here $k$ is a signed second-form entry, with either sign allowed.

For each of the data use $|x|<.05$, $0\le y<.005$. The cylinder or plane can be formally continued on the **old** side to supply initial data over the entire horizontal interval. Only the region where it actually agrees with the prescribed material may be used for gluing. On the new side the maps have absolute normal curvatures below $1.06$. They glue in $C^2$ to the given old patch. The construction does not require the coefficient $k$ to have the same sign at the different times. The formula at $k=0$ is separate; no continuous dependence through arbitrarily small nonzero $k$ is asserted.

## Straight data

Take an orthonormal frame $T,E,N$ from the old data at the origin. Hold $E$ fixed and rotate $T,N$ by
$$
 T'=y^2N,\qquad N'=-y^2T .
$$
Use $X=X_*+x T(y)+yE$. The two derivatives are $T$ and $E+xy^2 N$, giving the required metric. With $H=\sqrt{1+x^2y^4}$, the surface normal is $(N-xy^2 E)/H$. In the orthonormal frame $\partial_x,H^{-1}\partial_y$ the second-form entries are $0,y^2/H^2,2xy/H^3$. All vanish at zero. They satisfy the asserted curvature bound.

## Curved data and a quantitative analytic existence interval

Write $a,b,c$ for the coefficients of the second form in the same orthonormal frame. The connection along $\partial_x$ is zero and $\nabla_{H^{-1}\partial_y}\partial_x=(H_x/H)H^{-1}\partial_y$. The equations on the new side are
$$
 a_y=H b_x+2H_x b,\qquad b_y=H c_x+H_x(c-a),\qquad
 ac-b^2=K=-y^4/H^4 .
$$
Put $a=k(1+A)$, $b=k(q+B)$, $c=kC$. Initially $A=B=0$. Eliminate
$$
 C=\frac{(q+B)^2+K/k^2}{1+A}.
$$
The two evolution equations uniquely determine formal Taylor series in $y$ about the seam. We give an explicit convergence majorant rather than leave the radius unspecified.

Use nonnegative power series in $x,y$ and an auxiliary variable $Z$. Set
$$
 P=(1-x^2y^4)^{-1},\qquad Q=xy^4 P,\qquad R=625y^4P^2,
 \qquad L=\frac{(.6+Z)^2+R}{1-Z}.
$$
Then $P,Q,R$ dominate coefficientwise in absolute value $H,H_x,K/k^2$. This follows from the binomial series and $|k|\ge.04$. If $A,B$ are majorized by $Z$, the expression for $C$ is majorized by $L$, and its $x$ derivative by $L_x+L_Z Z_x$ where $L_x$ holds $Z$ fixed. Consequently the formal solution of
$$
 Z_y=F Z_x+G,\qquad Z(x,0)=0,\qquad
 F=P(1+L_Z),\quad
 G=2Q(.6+Z)+P L_x+Q(L+1+Z)
$$
has nonnegative coefficients and dominates both series. Indeed comparison of the coefficients at each successive order in $y$ uses only lower orders on the right and division by the same positive integer.

For the scalar equation solve the complex characteristic system
$$
 x'=-F,\qquad Z'=G,\qquad x(0)=\xi,\quad Z(0)=0 ,
$$
with independent variable $y$. On $|x|\le.12$, $|y|\le.005$, $|Z|\le.01$, direct substitution with absolute values gives
$$
 |P|<1.000001,\quad |Q|<7.51\cdot10^{-11},\quad
 |R|<3.91\cdot10^{-7},\quad |R_x|<1.3\cdot10^{-16},
$$
and $|L|<.377$, $|L_Z|<1.62$, $|F|<2.66$, $|G|<2.1\cdot10^{-10}$. For $|\xi|\le .07$ the characteristic therefore remains within $|x-\xi|<.014$, $|Z|<1.1\cdot10^{-12}$ for $|y|<.005$. These bounds follow by integrating on radial segments; existence and holomorphic dependence persist by continuation of the analytic ODE inside the displayed larger polydisk. For a specified $|x|<.05$ apply Rouché on $|\xi|=.07$ to the characteristic position minus $x$, compared with $\xi-x$. There is a unique simple root. The resulting holomorphic inverse gives the scalar solution throughout the stated bidisk, with the same $Z$ bound. Its Taylor coefficients are exactly the recursive majorant coefficients. This proves convergence of both physical series and
$$
 |A|,|B|<1.1\cdot10^{-12},\qquad |C-q^2|<4\cdot10^{-7}.
$$

The two Gauss and Codazzi equations now hold with a regular first form. Integrate the corresponding orthonormal frame and position equations on the simply connected rectangle with the given initial frame and position at the origin. Compatibility is precisely the equations above. Along $y=0$ uniqueness of the frame equations in $x$ reproduces the cylindrical data. The metric and its first derivatives there and the full second form are the old ones, giving both position jets. The perturbation of the constant shape matrix has operator norm below $10^{-6}$ by the bounds just obtained, so the absolute principal curvatures are below $1.06$.

## Actual local embeddings and balls

The constructed maps on $|x|\le.005,\ -.005\le y\le.003$ using the formal old plane or cylinder are injective and obey both ordered normal-ball inequalities at radius $.92$. Indeed the displayed metric extended using $y_+$ is complete on the plane. Between any two labels in this smaller rectangle a minimizing geodesic has length below $.014$ by comparison with the straight material segment. Clipping the $y$ coordinate to the interval of the endpoint heights can only decrease length, strictly for any excursion because the $dx^2$ coefficient is one. Thus it stays below $.003$ and above $-.005$. It also stays in $|x|<.019$ by length. Its image has curvature at most $1.06$ by the geodesic equation. Mid-tangent projection gives a nonzero chord for distinct endpoints, and the [short-segment normal-ball comparison](./R940-the-first-turn-has-both-tangent-balls-even-against-the-whole-oblique-flat-wing.md) applies. These are tests on the local immersion, not on distant parts of the unknown sphere.

This common local metric joins either a genuine curved arc or the interior of a straight gap. It does not join a *moving endpoint* between the two types of data. In particular the construction does not contradict the [transverse series restriction](./R940-an-end-of-a-turn-sweeping-a-seam-kills-the-curvature-series-in-a-class-of-radial-extensions.md) for matching through those endpoints. All estimates here use only the smaller rectangle for embedding; the use of an analytic extension in $x$ must not be interpreted as changing any other prescribed parts of the old surface.
