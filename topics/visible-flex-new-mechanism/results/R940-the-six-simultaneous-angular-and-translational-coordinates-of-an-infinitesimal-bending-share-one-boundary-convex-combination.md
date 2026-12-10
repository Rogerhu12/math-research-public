# One six-dimensional hull, including the degenerate projected directions

Let $X$ be a regular $C^2$ disk, with positive Gauss curvature in the interior. Use the orientation where $dN$ is positive. Consider a continuous rotation field $\omega$ with $dY=\omega\times dX$, $Y$ a $C^1$ infinitesimal bending (for our radial problem $Y=X_\phi$). Put $t=Y-\omega\times X$. The full six-vector satisfies
$$
  (\omega,t)(D)\subset \operatorname{conv}(\omega,t)(\partial D).
$$
The **same** weights give both fields; one may take at most seven boundary sites. The assertion holds on every closed subdisk. In particular there is no center restriction in the [reciprocal translation test](R940-polar-reciprocity-converts-the-complete-translation-of-the-angular-bending-into-a-second-hull-test-at-every-interior-center.md). No assumption of global convex support or sign on the boundary normal is needed here.

Use the [local Gauss chart and regularity argument](R940-the-angular-rotation-field-on-a-positive-disk-obeys-a-component-hull-test-and-orders-the-two-mirror-crossings.md). With normal parallel to $(p,1)$, $p\in\mathbb R^2$, write $B=(p,1)\cdot X$ and $h=(p,1)\cdot\omega$. We have $X_{1,2}=\nabla B$, $Q=D^2 B$ continuous positive definite, $H=D^2 h\in L^2_{\rm loc}$ and $(\operatorname{cof}Q):H=0$ almost everywhere. Consequently on a smaller chart $-\det H\ge c|H|^2$ for some $c>0$, by conjugating to a trace-free symmetric matrix. Both $\omega,t$ belong to $W^{1,2}_{\rm loc}$.

## A companion of comparable scale through a zero

First fix $a,b$ with $a\cdot b\ne0$ and put $f=a\cdot\omega+b\cdot t$. As $dt=X\times d\omega$,
$$
 \nabla f=H W,\quad A=a+b\times X,\quad W=A_{1,2}-A_3p.
$$
We construct locally a second **constant** pair $\tilde a,\tilde b$ and the analogous $g,\widetilde W$ with
$$
 \det(W,\widetilde W)\ge c_1(|W|^2+|\widetilde W|^2).                        \tag{1}
$$
Where $W\ne0$ at the chart center take $\tilde b=0$ and choose $\widetilde W$ there to be a positive quarter turn of $W$. Otherwise center the Gauss chart at the exceptional point with $p=0$. Then $A(0)=\lambda e_3$ and $\lambda\ne0$ since $A\cdot b=a\cdot b$. Write $\beta=b_3$ and $J$ for the positive planar quarter turn. Since $dX_3=0$ at the center,
$$
 W=-\lambda p+\beta JQ(0)p+o(|p|).
$$
Take $\tilde b=-\lambda e_3$, $\tilde a=\beta e_3-\tilde b\times X(0)$. This gives
$$
 \widetilde W=-\beta p-\lambda JQ(0)p+o(|p|).
$$
The determinant of the linear terms is $(\lambda^2+\beta^2)p^t Q(0)p$, proving (1) **even at this simultaneous zero**. Merely applying the maximum principle on a punctured chart without controlling its ellipticity would not suffice.

## Local maximum principle and closure

Almost everywhere
$$
 -\det(\nabla f,\nabla g)
   =(-\det H)\det(W,\widetilde W)
   \ge c_2(|\nabla f|^2+|\nabla g|^2).
$$
Where $u=\nabla f\ne0$, write $J\nabla g=\alpha u+\gamma Ju$. The estimate forces $\alpha\ge c_2$ and both coefficients bounded; where $u=0$, $\nabla g=0$ and we can take $\alpha=1,\gamma=0$. Thus $\operatorname{div}((\alpha I+\gamma J)\nabla f)=0$ weakly on the whole chart. The ordinary interior strong maximum principle for continuous weak solutions of uniformly elliptic divergence form equations applies. Compactness and connectedness place both extrema on the boundary. Approximate arbitrary $(a,b)$ by pairs with nonzero scalar product and pass to uniform limits. Separation proves the six-dimensional hull assertion.

## The angular disk

At the marked north pole on the vertical axis, $(\omega,t)=(e_3,0)$. In a mirror-symmetric family this particular six-vector may already be inexpensive by averaging reflections. Use instead a complete **interior mirror path**, as the same weights must recover its angular velocity and its translational component. This changes the input needed for the unit-height test: the horizontal rotation and a horizontal translation at an extremizing interior latitude cannot be selected at two different mixtures of boundary sites.
