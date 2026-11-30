# One temporal Fourier harmonic on a closed isometric surface

Suppose $A,B,C$ are $C^2$ maps from a connected closed oriented surface $M$ to $\mathbb R^3$. Assume $X=C+A$ is an immersion and
$$
 F_\beta=C+A\cos\beta+B\sin\beta,\qquad F_\beta^*e=X^*e=g
$$
on an open interval of phases. Then each $F_\beta$ differs from $X$ by a Euclidean motion. More precisely, either only the translation depends on $\beta$, or there is a single constant unit vector $n$ and a translation $b(\beta)$ such that $F_\beta=R_n(\beta)X+b(\beta)$. The conclusion applies to the sphere without a convexity or reach hypothesis. Both the material displacement after rigid alignment and the image displacement vanish.

## Recovering a material axis

For a tangent $v$ put $a=dA(v), b=dB(v), c=dC(v)$. Equality of the squared lengths is a finite trigonometric identity, so it holds at every phase. Its first and second harmonics give
$$
 c\cdot a=c\cdot b=0,\qquad |a|=|b|,\qquad a\cdot b=0.
$$
These conditions hold for every $v$. At a point where $dA$ has rank one, $dB$ has the same kernel. Choose any $v$ with $a\ne0$ and define $n=a\times b/|a|^2$. Then $dB=n\times dA$ as vector-valued one-forms and $dC$ takes values in the line spanned by $n$. For the latter conclusion apply the orthogonality conditions to all vectors outside the kernel and then take limits.

If $dA$ has rank two, choose a basis on which its values are orthonormal $e_1,e_2$ and write $e_3=e_1\times e_2$. Polarizing the last two conditions gives orthonormal $dB_1,dB_2$ of the form
$$
 dB_1=h e_2+k e_3,\qquad dB_2=-h e_1+l e_3 .
$$
Thus $k^2=l^2$ and $kl=0$, whence $k=l=0$ and $h=\pm1$. Taking $n=h e_3$ again gives $dB=n\times dA$ and $dC$ parallel to $n$. In both cases the pointwise formula from one nonzero $a$ is independent of that choice. It defines a $C^1$ unit vector field wherever $dA\ne0$.

The open set $dA\ne0$ is closed as well. At a limiting point where $dA=0$, the continuous matrix $dC$ has rank at most one since this holds throughout the set. This contradicts the rank of $dX=dC+dA$. If the set is empty, $A$ and $B$ are constant vectors and the theorem follows. Otherwise the field $n$ exists on the entire connected surface. Splitting $dX$ into its $n$ component and its orthogonal plane gives
$$
 dC=n(n\cdot dX),\qquad dB=n\times dX,\qquad dA=dX-n(n\cdot dX).
$$

## A trace-free Codazzi tensor

Closing the vector form $dB$ gives $n_1\times X_2=n_2\times X_1$ in any coordinates. At a point use $g$-orthonormal material vectors, so $X_1,X_2$ are orthonormal. Taking three Cartesian components in that frame shows that both derivatives of $n$ are tangent to $X$ and that the endomorphism $S$ defined by $dn=dX\circ S$ has zero trace. Closing $dC$ and taking its scalar product with $n$ gives $d(n\cdot dX)=0$, since $n\cdot dn=0$. Equivalently $h_{ij}=n_i\cdot X_j$ is symmetric. It is the continuous symmetric tensor corresponding to $S$ under $g$.

Tangential projection of $d(dn)=0$ gives the Codazzi equation for $h$ in distributions. For details, differentiating the two products defining $h_{2j}$ and $h_{1j}$ gives
$$
 \partial_1h_{2j}-\partial_2h_{1j}=n_2\cdot X_{1j}-n_1\cdot X_{2j}.
$$
One can first smooth $n$ and pass to the limit in this identity. Since $n_i$ is tangent, replacing the derivatives of $X$ on the right by their Christoffel parts proves $\nabla_1h_{2j}=\nabla_2h_{1j}$.

In oriented isothermal coordinates $x,y$, write $h_{11}=-h_{22}=u$ and $h_{12}=v$. In the two Codazzi equations the conformal Christoffel terms cancel, leaving $u_x=-v_y$ and $u_y=v_x$. The continuous function $u-i v$ is weakly holomorphic and hence holomorphic. The coordinate changes give the global quadratic differential $(u-i v)(dx+i\,dy)^2$. This argument retains $C^2$ spatial regularity. A $C^2$ immersed surface admits local isothermal charts which are $W^{2,p}$ in the original surface coordinates for $p>2$, with locally invertible $C^1$ coordinate changes. In such a chart $X$ is $W^{2,p}$ and $n$ is $C^1$. The product identity still holds by smoothing, with the second derivatives of $X$ in $L^p$. The smooth trace-free Codazzi correspondence is also stated in Fox's Lemma 3.5(1). [M. Taylor, *Remarks on Nonsmooth Riemannian Manifolds*, §2, Proposition 2.1 and Remark 2.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2023/02/C2SURFMS.pdf) · [D. J. F. Fox, *Einstein-like geometric structures on surfaces*, §3, Lemma 3.5](https://www.numdam.org/item/ASNSP_2013_5_12_3_499_0.pdf#page=16)

## Closing the argument

On a topological sphere a holomorphic quadratic differential vanishes. In a complex plane coordinate on the Riemann sphere its entire coefficient must decay as $O(|z|^{-4})$ at infinity by the transformation law at the other pole. Consequently $S=0$.

In fact the same conclusion holds on any connected closed oriented surface. A nonzero holomorphic quadratic differential has isolated zeros, so the trace-free self-adjoint $S$ would be invertible on a dense open set. There $n\cdot dn=0$ and $dn=dX\circ S$ show that $n$ is a unit normal to $X$. Locally $S$ is then the shape operator up to sign, so $X$ has zero mean curvature on that set and by continuity everywhere. The coordinate functions of a closed minimal immersion into Euclidean space are harmonic and constant, contrary to immersion. This proves $S=0$ in all cases.

Now $n$ is constant. The differential of $F_\beta$ is precisely $R_n(\beta)dX$ by Rodrigues' formula. Integration on connected $M$ leaves only a translation. Reparametrizing the phase, composing each pose with an ambient rigid motion, or using the same harmonic on finitely many exactly isometric arcs cannot create relative material displacement in this class. For the last statement apply the theorem to each arc and use their common endpoint maps. The result concerns the exact Cartesian form displayed above. A phase-dependent material coordinate, a composition with a spatially nonlinear ambient map, or several temporal harmonics can produce a different field. No quantitative floor for a finite-error computation is asserted here.

## A material-dependent rotation speed with a fixed generator

There is also a conclusion for an angular velocity field whose magnitude may vary across the material surface. Let $X:M\to\mathbb R^3$ be a $C^2$ immersion of a connected closed oriented surface, and let $w:M\to\mathbb R^3$ be $C^1$. Denote cross product by $[w]v=w\times v$ and set $R(t,p)=\exp(t[w(p)])$. If the vector one-form $R(t,\cdot)\,dX$ is closed for each $t$ in any nonempty open interval, then $w$ is a constant vector. In particular, any family with these tangent maps has only rigid motions. The result assumes a fixed material generator along the path. Products of rotations with changing material generators have their own closure equations.

Write $X_i=\partial_iX$ and $w_i=\partial_iw$ locally. Differentiating the exponential in space and multiplying by $R^{-1}$ gives
$$
 R^{-1}\partial_i R=\left[\int_0^t R(-s,p)w_i\,ds\right].
$$
Indeed the matrix on the left has time derivative $R^{-1}[w_i]R$ and initial value zero. The closure equation is $(R^{-1}\partial_1R)X_2=(R^{-1}\partial_2R)X_1$. Differentiating in $t$ yields
$$
 (R(-t,p)w_1)\times X_2=(R(-t,p)w_2)\times X_1 .
$$
At each point the identity is real analytic in $t$, so it holds for all real $t$. The elementary frame computation used above says that $R(-t,p)\,dw$ takes values in $dX(TM)$ and has zero trace as a tangent endomorphism. In particular $dw=dX\circ S$ with $\operatorname{tr}S=0$.

Consider the open set $w\ne0$, $dw\ne0$. The rotation orbit of every $dw(v)$ lies in the fixed tangent plane of $X$. If a nonzero vector has a nonconstant orbit, the differences along its circle span $w^\perp$. Thus $w$ is normal to $X$ at that point. If all the orbits are constant, $dw$ takes values along $w$, which must then be tangent. These two alternatives are relatively open since the angle of the axis with the tangent plane varies continuously and takes only two distinct values there.

In the tangent alternative write $w=f e$ with $f=|w|>0$. The relation $dw\parallel e$ makes the unit vector $e$ locally constant in space, and $df$ is nonzero. The trace of $S$ is the derivative of $f$ in the material direction mapping to $e$, so that derivative vanishes. On a neighborhood one can use a transverse cross section in a plane perpendicular to $e$ and the unit-speed integral curves of $(dX)^{-1}e$. In these coordinates $X(u,v)=ue+\gamma(v)$, with $\gamma$ in that plane and $v$ its arclength. The metric is $du^2+dv^2$ and $f=f(v)$. Both $|w|$ and $|dw|_g=|f'(v)|$ are therefore constant and strictly positive along each such straight ruling, including as it passes between local charts.

An integral curve starting there continues at unit speed for all real arclength. At a finite maximal endpoint its material points have a limit by compactness and completeness. Continuity gives the same positive $|w|,|dw|_g$ and the same tangent axis $e$ at the limit, so the curve extends in that open set. Its image would thus be an entire affine straight line in the bounded set $X(M)$. This eliminates the tangent alternative.

In the normal alternative rotation about the axis acts on the tangent plane by each planar rotation. Write $J$ for a quarter turn there. The trace identities at $t=0$ and at the parameter that gives a quarter turn yield $\operatorname{tr}S=\operatorname{tr}(JS)=0$. In two dimensions the second equality makes $S$ self-adjoint. At $dw=0$ this conclusion is immediate. At a point $w=0$, $dw\ne0$, take a sequence with $w\ne0$, $dw\ne0$ and use continuity. The symmetric trace-free tensor belonging to $dw=dX\circ S$ is now globally weak Codazzi by the product identity from the preceding proof, with $w$ in place of $n$.

If its holomorphic quadratic differential is nonzero, $S$ is invertible off isolated zeros. There $w$ is normal whenever $w\ne0$. Those nonzero points are dense because the derivative has rank two. On each such open neighborhood tangency of $dw$ implies $|w|$ is a positive constant and $S$ is that constant times the derivative of the unit normal, up to orientation. Trace zero would make $X$ minimal on a dense set and hence everywhere. Compactness again rules this out. Thus $dw=0$ and connectedness proves the claim.
