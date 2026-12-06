# R1363. Intrinsic recovery of circular tube geometry excludes every re-registration of the equal-area torus

**Proved.** The initial and terminal induced metrics of the complete R1262 torus are intrinsically nonisometric, allowing every material diffeomorphism. The conclusion holds for its actual adjusted radius, without knowing whether that adjustment is zero at the terminal phase. More generally an isometry between regular circular tubes that preserves the meridian homology class up to sign is induced by a Euclidean motion. Thus an exact flex through such tubes requires leaving this class of images if its material meridian class is constant. All results here concern constant radius along each individual spine. The radius may differ between candidate tubes.

## Two intrinsic quantities

Let $X$ be an embedded regular tube of radius $a>0$ about a smooth closed unit-speed spine $\gamma$, with $a\max\kappa<1$. Use a parallel orthonormal frame $E_1,E_2$ of the normal bundle on the arclength cover. Write $T=\gamma'$, $T'=\kappa_1E_1+\kappa_2E_2$, $Z=E_1\cos v+E_2\sin v$, $q=T'\cdot Z$, and $H=1-aq>0$. Then
$$
 X=\gamma+aZ,\quad X_s=HT,\quad X_v=aZ_v,\quad
 I=H^2ds^2+a^2dv^2,\quad dA=aH\,ds\,dv .
$$
With unit normal $-Z$ and shape operator minus the derivative of that normal, the principal curvatures are $-q/H$ and $1/a$. Hence $K=-q/(aH)$. At each fixed $s$ the values of $q$ fill $[-\kappa(s),\kappa(s)]$. Since the displayed function of $q$ is strictly decreasing, the two extrema of $K$ occur at $q=\mp\kappa_{\max}$. A regular closed spine cannot have identically zero curvature. Both extrema therefore have nonzero denominators in the first formula below:
$$
 \boxed{\ a^2=\tfrac12(K_{\max}^{-1}+K_{\min}^{-1})\ },\qquad
 \boxed{\ \int_\gamma\kappa^2\,ds=
            \frac a\pi\int_X\frac{K^2}{1-a^2K}\,dA\ } .
$$
For the second formula, $1-a^2K=1/H$ and the integrand including area becomes $q^2\,ds\,dv/a$. At each $s$, $\int_0^{2\pi}q^2\,dv=\pi\kappa(s)^2$. The parallel frame can return rotated after one trip around the spine. Both computations use entire normal circles and hence descend through that deck transformation. In particular the two boxed numbers are determined by the unmarked first fundamental form.

## Application to the whole R1262 endpoints

[R1262, §§2–4](R1262-an-adjustable-radius-gives-a-closed-equal-area-conformal-movie-with-full-material-displacement.md) uses initial radius $r_0=.23$, unscaled terminal radius $r_1\in(.2298,.2302)$, and terminal dilation $\sqrt{r_0/r_1}$. The actual terminal radius is $\sqrt{r_0r_1}$. The unscaled spine curvatures are below $2.001$ by [R1258, §§1,4](R1258-a-closed-angular-fold-gives-an-exact-saddle-collar-and-a-thick-moving-torus-with-one-metric-row-left.md); uniform scaling preserves the bound $a\kappa_{\max}<1$. If $r_1\ne r_0$, the first boxed invariant separates the endpoints. If $r_1=r_0$, their scales are both one and R1258 §4 proves their spine energies are different by pairing $\theta$ and $\theta+\pi/4$ in the explicit endpoint integrals. The second boxed invariant then separates the endpoints. This argument uses no choice of conformal coordinates.

Consequently re-registering *these two fixed images* cannot even give a sequence tending to zero common-metric error. Indeed, if both pullback metrics on a common material surface lie between $(1-\epsilon_n)g_n$ and $(1+\epsilon_n)g_n$ with $\epsilon_n\to0$, the induced bijection of the fixed endpoints and its inverse have length distortion at most $\sqrt{(1+\epsilon_n)/(1-\epsilon_n)}$. Compactness gives a subsequence converging uniformly in both directions to mutually inverse distance isometries. Such an isometry of smooth Riemannian surfaces is a smooth intrinsic isometry: two squared-distance coordinates to nearby fixed points with independent gradients give smooth local coordinates near a given point, and the isometry preserves those functions. This contradicts the invariants above. The argument gives no numerical lower bound to compare with one ppm. Deforming the actual spatial images changes its hypotheses.

## Why changing the spine alone also cannot yield a marked exact movie

The distinguished meridian class is represented by a normal-plane circle traversed once. Its pullback to the universal cover has endpoints differing by $(0,\pm 2\pi)$ in $(s,v)$, regardless of the normal holonomy. For any loop of this class,
$$
  L=\int\sqrt{H^2\dot s^2+a^2\dot v^2}\,dt
   \ \ge a\int |\dot v|\,dt\ \ge 2\pi a.
$$
The equality cases are exactly complete meridian circles up to monotone reparametrization. Thus the metric together with the class up to sign recovers $a$ and the entire line field tangent to the meridians. With the normal sign fixed as above, the meridian direction has principal curvature $1/a$ and its orthogonal complement has principal curvature $aK$. A class-preserving isometry therefore identifies both fundamental forms of the actual embeddings. Align a frame and the position at one point by an orthogonal motion and translation. The Gauss–Weingarten equations transport that equality along every path on the connected material surface, so the same Euclidean motion identifies both entire parametrized embeddings. Reflections are allowed.

In particular this applies to any continuously parametrized tube movie with continuously tracked material meridian circles, since their integral homology class is constant. In R1262 even an unmarked isometry would identify these circles: any loop winding nontrivially along the unscaled spine has length at least $2\pi(1-.2302\cdot2.001)>2\pi\cdot.2302$. The remaining noncontractible classes are nonzero multiples of a meridian, whose length lower bounds are $2\pi a$ times the multiplicity. Uniform dilation multiplies all these lengths by the same factor. Hence exactly the once-traversed meridians are systolic at either endpoint. Circular tubes about moving spines supply useful geometric priors, but an exact same-metric macro family with these tracked meridians needs additional spatial shape freedom, for example varying the normal section away from a circle.
