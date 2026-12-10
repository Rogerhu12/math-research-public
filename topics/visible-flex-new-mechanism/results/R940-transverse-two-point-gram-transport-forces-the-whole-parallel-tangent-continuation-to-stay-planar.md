# Transverse two-point Gram transport forces a fixed plane on the whole parallel-tangent continuation

**Proved.** This removes the profile-affine ansatz on a continuation of a changing cylindrical arc. No common conjugate coordinates, planarity of the new guide, nonzero longitudinal curvature, spectral rule for its turn or separation of its new transverse profiles is assumed. The statement works at $C^2$ and includes intervening flat longitudinal intervals.

Take a fixed material rectangle $(x,y)\in[0,L]\times I$ and a family of $C^2$ immersions with one metric. Suppose only that at each $x$ all positively oriented longitudinal tangents in this rectangle are parallel:
$$
 Y_x=A(x,y)T(x,t),\qquad |T|=1,\qquad A>0 .
$$
Here $t$ denotes phase. The quantities
$$
 A=\sqrt{g_{xx}},\quad B=g_{xy}/A,\quad D=Y_y-BT,\quad |D|^2=g_{yy}-B^2
$$
show that $A,B,|D|$ are fixed material data. At the input $x=0$ assume
$$
 D(0,y,t)=\sqrt t\,h(y)n_0(t)+b_t(y)V_0(t),\qquad
 b_t=\sqrt{c(y)^2-t h(y)^2}>0 ,
$$
with orthonormal transverse vectors, $c>0$ fixed and $h^2/c^2$ nonconstant on an interval. The positive parameter $t$ ranges over a nontrivial interval. This includes the [full oblique crossing input](R940-a-curved-four-arm-crossing-welds-to-a-different-angle-by-an-exact-arclength-profile-and-closes-each-flat-face.md), using the true transverse arclength or any fixed regular relabeling of it. The input need only hold at one slice.

Then there are fixed scalar functions $\alpha,k$ of $x$ alone, $\alpha(0)=0$, such that at **every interior phase** there is an orthonormal frame $T,n,V$ with
$$
 \begin{aligned}
 V(x,t)&=V_0(t),\qquad m(x,t)=\sqrt{t+\alpha(x)}>0,\\
 D&=m h\,n+b_tV,\qquad
 T_x=\frac{k(x)}{m(x,t)}n,\qquad n_x=-\frac{k(x)}{m(x,t)}T .
 \end{aligned}
$$
In particular a change in the three-dimensional guide cannot rotate the propagated plane, even across intervals on which the guide is straight.

## A fixed kernel increment

Write $K=B_x-A_y$. Differentiating at fixed material labels gives
$$
 D\cdot T_x=K,\qquad D_x=-KT-BT_x .
$$
For arbitrary $y,z$ one therefore has the exact two-point identity
$$
 \partial_x\langle D(x,y,t),D(x,z,t)\rangle
   =-B(x,y)K(x,z)-B(x,z)K(x,y).
$$
The right side is independent of phase. Denote its integral from $0$ to $x$ by $H_x(y,z)$; the subscript here labels the slice. As a kernel in the two transverse labels it has rank at most four, since even one phase represents it as a difference of two Gram kernels of rank at most two. With $f^2$ now written as the rank-one kernel $f\otimes f$ to avoid pointwise ambiguity, one has
$$
 \operatorname{rank}\big(H_x+t h\otimes h+b_t\otimes b_t\big)\le 2.
$$

For distinct phases the functions $b_t$ are linearly independent in every finite selection. Divide by $c$ and put $w=h^2/c^2$. A relation of the functions $\sqrt{1-tw}$ holds on a nontrivial interval and continues analytically to zero. Taylor coefficients of orders $0,\ldots,N-1$ give an invertible Vandermonde matrix for $N$ distinct phases, since none of the binomial coefficients vanish.

The span of the columns of $H_x$ and $h$ has dimension at most five. Hence at least two of any seven distinct phases have $b_t$ outside it. For either such phase, adding $b_t\otimes b_t$ increases the rank of $H_x+t h\otimes h$ by exactly one. Indeed in a basis of its column space augmented by $b_t$ the symmetric coefficient matrix is block diagonal with an additional scalar $1$; independent functions admit a nonsingular finite evaluation matrix. Thus $H_x+t h\otimes h$ has rank at most one at two distinct values. Their difference is a nonzero multiple of $h\otimes h$. Two nonzero symmetric rank-one forms with independent generating functions would have difference of rank two, and a zero form causes no exception. It follows that
$$
 H_x=\alpha(x)\, h\otimes h .
$$
The scalar is $C^1$, by evaluation at one fixed nonzero $h$. Positivity of the Gram kernel gives $t+\alpha(x)\ge0$ since $b_t,h$ are independent. This is strict at interior $t$ by using any smaller phase.

## Persistence of the actual transverse axis

The rank-two Gram representation recovers unique unit vectors $n(x,t),V(x,t)$ in $T^\perp$ satisfying the displayed representation of $D$. To obtain them, invert the two by two coefficient matrix at two fixed labels where $h,b_t$ are independent. Their Gram identities give orthonormality, and the representation holds at every label by testing against this pair. The vectors are $C^1$ in $x$.

Since $K=D\cdot T_x$, the fixed function $K(x,\cdot)$ belongs to every span of $h,b_t$. Their intersection equals the line spanned by $h$: otherwise all $b_t$ would belong to one fixed two-dimensional space. Thus $K=k(x)h$ for a continuous $k$. Identifying coefficients gives $T_x=(k/m)n$, with no $V$ component. Now $V_x$ is perpendicular to both $V$ and $T$, and
$$
 0=\partial_x(V\cdot D)=V_x\cdot D+V\cdot D_x=V_x\cdot D.
$$
Testing at a label with $h\ne0$ proves $V_x=0$. This argument contains no division by guide curvature. The equation for $n_x$ follows from orthonormality.

## Closed material consequence

If one oriented longitudinal leaf is a regular simple closed curve with matching tangent, it lies in a plane orthogonal to $V_0(t)$. Its signed turn in the orientation supplied by $T,n$ is
$$
 \int_0^L \frac{k(x)}{\sqrt{t+\alpha(x)}}\,dx .
$$
The integral is continuous on the interior phase interval and hence would be identically $2\pi$ or $-2\pi$. Its scalar analytic continuation along the increasing real ray exists by compactness in $x$ and the positive denominator at an interior phase, and tends to zero. This is impossible. It also excludes a return to a different label of the same marked transverse slice when its offsets are matched: $V_0\cdot Y$ has strictly positive derivative $b_t$ in the transverse label and zero derivative along the leaf.

This strengthens the [regular profile-affine train test](R940-the-true-curved-cylinder-weld-propagates-one-planar-axis-and-excludes-a-closed-regular-profile-affine-train.md) for a parallel-tangent continuation from a single such arc. It does **not** force longitudinal tangents on an arbitrary isometric continuation to be parallel. In particular it leaves open two-directional changes of the tangent field on the transverse slice, or changes of the material coordinate net that destroy the stated alignment hypothesis.
