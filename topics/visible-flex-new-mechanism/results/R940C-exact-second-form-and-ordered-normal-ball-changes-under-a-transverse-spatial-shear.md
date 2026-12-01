# R940C. Exact changes of the second form and of both normal-ball tests under a transverse spatial shear

Let a time slice of a $C^2$ surface be $X$, with unit normal $n$ and tangent vectors $T_i=\partial_iX$. Choose a constant unit world vector $v$, let $P=I-vv^T$, and put $w=PX$. Given a scalar $C^2$ function $f$ on $v^\perp$, define the physical map $Y=X+v f(w)$. A smooth periodic dependence of $f$ and of an orthonormal frame defining the plane gives the corresponding periodic family. Within each slice the differentiation below is purely spatial.

## A global invertible physical correction

The map $A(x)=x+vf(Px)$ fixes $Px$. Its inverse is $y\mapsto y-vf(Py)$. Its derivative is $J=I+v\otimes a$, with $a=\nabla f(Px)\perp v$, and its determinant is one. Thus an embedded input stays embedded at any amplitude. Each phase has the same enclosed volume as its input for this particular correction. Several such maps can be composed in different directions and in the actual chosen order. The inverse uses the reverse order, with each factor inverted. No conclusion about the radius of the normal tube follows from invertibility alone.

With $s_i=a\cdot T_i$, the new tangent vectors are $T_i+v s_i$ and their Gram matrix is exactly
$$
G'_{ij}=G_{ij}+(v\cdot T_i)s_j+(v\cdot T_j)s_i+s_i s_j.
$$
The oriented, unnormalized normal transported from the old unit normal is $N=J^{-T}n=n-(n\cdot v)a$. Its length is strictly positive. The new oriented unit normal is $N/|N|$. Direct differentiation gives
$$
\partial_{ij}Y=J\partial_{ij}X+
 v\,(PT_i)^T(\nabla^2 f)(PT_j),\qquad
\mathrm{II}'_{ij}=
\frac{\mathrm{II}_{ij}+(n\cdot v)(PT_i)^T(\nabla^2 f)(PT_j)}{|N|}.
$$
Here $N\cdot JZ=n\cdot Z$ and $N\cdot v=n\cdot v$. The true principal curvatures are the eigenvalues of $\mathrm{II}'$ relative to $G'$.

In particular, choose $v=n$ at one regular material label and require $f(w)=0$, $df(w)=0$ there. Its position and both tangents are fixed. At that label $PT_i=T_i$, $|N|=1$, so any prescribed symmetric change of the second form can be attained exactly by a symmetric Hessian on $v^\perp$. For example, prescribe $\mathrm{II}'$ in an orthonormal principal frame by changing each true principal value to its nearest point in a chosen closed interval. A Gaussian times a quadratic polynomial centered in $v^\perp$ attains the prescribed Hessian, with arbitrary positive width. This statement fixes the two principal values at that single label. The choice of width changes the surfaces and their geometry away from that label.

One can also prescribe the entire positive tangent Gram matrix at the anchor before using this second-form correction. Write $g$ for the desired matrix, $L L^T=g$, and take a thin singular-value decomposition
$$
L^{-1}T=U\,\operatorname{diag}(s_1,s_2)V^T ,
$$
where the rows of $T$ are the two current tangent vectors and $V$ has two orthonormal columns. Put $e_i=V_i$ and use the unit normal $n$ as a third axis. For each $i$, the ambient linear map multiplying $e_i$ by $k_i=1/s_i$ and $n$ by $1/k_i$, while fixing the other tangent principal axis, has determinant one. Their product makes the two tangent vectors have Gram $g$. A finite transverse shear realizes the elementary matrices $U(a)=\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)$ and $L(b)=\left(\begin{smallmatrix}1&0\\b&1\end{smallmatrix}\right)$ in the $(e_i,n)$-plane as its derivative at the anchor. Multiply its linear scalar profile by a smooth transverse cutoff equal to one at the center with zero gradient there. Its value vanishes at the anchor, so every factor fixes that physical point. If $k=1+ab>0$, direct multiplication gives
$$
U(a)L(b)U(-a/k)L(-bk)=\operatorname{diag}(k,1/k).
$$
For $k\ne1$ one may use $a=\sqrt{|k-1|}$ and $b=(k-1)/a$; $k=1$ needs no factors. Apply the factors from right to left, in the fixed world axes, with their true finite parameters. After both tangential rescalings, evaluate the actual new second form. The subsequent quadratic profile with zero value and gradient sets its two-by-two matrix to any prescribed symmetric target without disturbing the new Gram matrix. In this way a composition of global ambient diffeomorphisms simultaneously realizes any positive Gram matrix and any symmetric second form at this one anchor. For a localized time change, multiply each scalar profile by a smooth periodic window equal to one at the anchor time. Earlier anchors or nearby labels need their own checks.

## The ordered pair formula

Let $x,x+d$ be any two physical positions on the same phase of the original surface, with initial anchor normal $n$ at $x$. Set $h=Pd$, $\Delta f=f(w+h)-f(w)$, and write $d'=d+v\Delta f$. Then
$$
N\cdot d'=n\cdot d+(n\cdot v)\big(\Delta f-\nabla f(w)\cdot h\big).
$$
The bracket has the exact representation
$$
\int_0^1 (1-t)\,h^T\nabla^2 f(w+th)h\,dt .
$$
In particular it is bounded by $\frac12|h|^2\sup_{[w,w+h]}\|\nabla^2 f\|$. This expression provides cancellation of all first-order scalar changes on short chords. The original normal coefficient $n\cdot d$ still requires trustworthy material data when the two labels nearly coincide.

For either sign, a radius-$\tau$ open ball centered at $Y(x)\pm\tau N/|N|$ misses $Y(x+d)$ exactly when
$$
|d|^2+2(d\cdot v)\Delta f+(\Delta f)^2
\ \geq\ \pm\frac{2\tau}{|N|}
\left[n\cdot d+(n\cdot v)\big(\Delta f-\nabla f(w)\cdot h\big)\right].
$$
Apply the formula again with source and target interchanged for the reverse order. A composition updates both positions and the source normal at each factor. For the requested shell criterion $\tau=0.1D_0$ uses the diameter of the actual initial body after all factors. A factor can also change the material displacement at both ends of each correspondence. These are independent of the global injectivity of the spatial change.

The transverse form allows volume-changing corrections as well. With $x=w+sv$, take
$$
A(x)=w+v\,[e^{b(w)}s+f(w)] .
$$
Its inverse sends $w+s'v$ to $w+e^{-b(w)}(s'-f(w))v$, and its determinant is $e^{b(w)}>0$. This variant permits changes of volume. It has its own differentiated Gram, normal and second form. The two displayed geometrical formulas above concern the additive shear $b=0$.

The existing finite Cartesian principal-curvature and ordered-ball constructions can be used for the remaining genuine displacements. For this shear the displayed formulas describe a finite globally invertible map with both spatial derivatives known from the same position. Passing finitely many checks on a time grid still leaves the unsampled positions and phases to be controlled. [Finite curvature and both ordered balls](R935-finite-cartesian-curvature-with-the-measured-tangent-plane.md)
