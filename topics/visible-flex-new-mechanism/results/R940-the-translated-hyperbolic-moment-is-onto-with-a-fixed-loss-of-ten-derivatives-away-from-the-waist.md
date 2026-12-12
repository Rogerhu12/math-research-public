# The full time moment has a right inverse with exactly ten Sobolev orders of loss on a fixed strip

**Proved.** On the [translated hyperbolic motion](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md) there is a closed material strip strictly separated from the waist and contained in the translation patch such that
$$
            \mathcal A H(t)=\langle S_t,H\rangle
$$
on tensors with only the $rr$ entry supported there maps spatial $H^k$ boundedly onto $H^{k+10}(I)$, $I=[-1/2,1/2]$, for every integer $k\ge0$. The right inverse is bounded and linear for each such pair of orders. The same spatial strip works for all orders and can be put inside any prescribed neighborhood of the waist. This improves the earlier construction with bandwidth shrinking to the waist. It also identifies the exact smoothing order in this class. In particular all the static changes can now leave an **open** waist neighborhood unchanged. No assertion of a closed augmented branch is involved.

## Propagation of the tenth angular derivative

Use the periodic profile $P(x,r)$ of the cited construction. Set $a=\cosh(\lambda r)$, $f=a'/a$, $\lambda=.064$, $\omega=2\pi/l$, $x=\omega z$ at phase zero. In the orthonormal tangent frame let $k,h,b$ denote the longitudinal, mixed and radial second forms. Thus $P=ak$. Write $V=(k,h)$ and $b=(h^2-\lambda^2)/k$. The material Codazzi equations on the periodic continuation are
$$
 k_r=\frac{\omega}{a}h_x+f(b-k),\qquad
 h_r=\frac{\omega}{a} b_x-2fh .
$$
Equivalently $V_r+A(V,r)V_x=F(V,r)$ with
$$
 A=\frac{\omega}{a}\begin{pmatrix}0&-1\\ b/k&-2h/k\end{pmatrix}.
$$
The two speeds $c_\pm=\omega(-h\pm\lambda)/(ak)$ are separated, with $c_+>0>c_-$ on a small strip. Use the right eigenvector matrix $E$ with columns $(1,(h\mp\lambda)/k)^t$. These formulas follow also by substituting the original orthonormal components into the moving-label equations. We work before any signal from the transition cutoff reaches the region used for the moment.

Let $p_n(r)$ be the cosine coefficients of $P$, with $p_0$ its mean. We prove, **uniformly in $n\ge1$**, that
$$
       n^{10} p_n(r)=\eta\cos(n\gamma(r))+O(r),\qquad
       \gamma(0)=0,\quad\gamma'(0)>0 ,                          \tag{1}
$$
where $\gamma$ is the positive characteristic starting at zero. The negative one is $-\gamma$ by reflection ($k$ even, $h$ odd in $x$).

For a direct proof, use Fejér smoothing in $x$ of the initial periodic data. The initial tenth derivative of $k$ before smoothing is
$$
                -\eta\pi\delta_0+\eta/2
$$
on a circle of length $2\pi$, by the Fourier series in (2) of the translated construction. The ninth derivative is bounded, since a primitive of this measure with zero average is a bounded sawtooth. Smoothing gives the same formula with a nonnegative approximate identity of mass one in place of the delta. The ninth derivatives have a uniform supremum bound and the tenth derivatives a uniform $L^1$ bound. Below all constants can depend on the fixed $l,\eta$.

On a sufficiently short fixed strip the solutions have uniform derivatives through order nine in $x$. Indeed the bounds through order eight follow as in the translated construction by convergence of the initial data there. Differentiate the material system nine times and diagonalize by $E$ along the smooth solution. Terms containing the ninth derivative are linear with uniformly bounded coefficients, and the lower terms bounded, so integration along both characteristic families and Gronwall give the assertion. The same calculation at order ten gives, for $Z=E^{-1}\partial_x^{10} V$,
$$
       \partial_r Z_\pm+\partial_x(c_\pm Z_\pm)
                   =(B Z)_\pm+G_\pm
$$
with $B,G$ uniformly bounded in supremum. Terms with a tenth derivative of $A$ multiply only the bounded first derivative, and differentiation of the diagonalizer costs first derivatives only. Integration in divergence form along the two flows bounds $\|Z(r)\|_1$ uniformly by Gronwall. In particular the integrated sources have $L^1$ norm $O(r)$. Each $Z_\pm$ thus equals the pushforward by its own characteristic flow of the initial density plus an error of total variation $O(r)$.

At the initial $h=0$, each component of $Z$ receives half the initial tenth derivative of $k$. The pushforward of the uniform part differs from itself in $L^1$ by $O(r)$ because the velocities have bounded first derivatives. The flows converge uniformly as the smoothing is removed, by the lower-order convergence and uniform Lipschitz bounds. Hence the two initial approximate deltas tend after pushforward to atoms at $\pm\gamma(r)$. Sum the two components to recover $\partial_x^{10} k$, since the first row of $E$ is $(1,1)$. Pair with $\cos nx/\pi$, and use $a=1+O(r^2)$ to obtain (1). The error is uniform because these test functions are uniformly bounded. One may pass to the limit separately for each $n,r$ using the same bound. This calculation does not require ten classical derivatives.

## Oscillatory radial testing at fixed distance

Choose $d>0$ small, and a smooth nonnegative cutoff $\chi_d$ supported in $d<r<2d$, of integral one and at least $c/d$ on $[5d/4,7d/4]$, using a fixed rescaling. There is $b_0>0$ independent of small $d$ and of $n$ with
$$
        \int\chi_d(r)\cos^2(n\gamma(r))dr\ge b_0 .
$$
In fact $\gamma'$ has fixed positive lower and upper bounds, so on the central subinterval change variables to $\gamma(r)/d$. The new interval is of length bounded below inside a fixed bounded interval. For bounded $nd$ the assertion follows by compactness since $\cos^2$ cannot vanish identically there, and for large $nd$ by the elementary antiderivative.

Take $d$ so small that the error in (1) on the support is below $\eta b_0/4$. Approximate $\cos(n\gamma(r))$ uniformly there to error below $b_0/4$ by a smooth $v_n(r)$ of modulus at most one with $j$th derivatives bounded by $C_j n^j$. Indeed extend $\gamma$ as a Lipschitz function and convolve the **cosine** with a nonnegative smooth unit-mass kernel of width $c'/n$, choosing $c'$ sufficiently small. Then
$$
       a_n=\int\chi_d v_n p_n\,dr \ge \tfrac12 \eta b_0 n^{-10}.
$$
Set $v_0=1$ and take $a_0$ the corresponding positive average. This choice avoids any need for high derivatives of the characteristic phase. All tests use the same radial interval.

## Both directions of the Sobolev estimate

Use the fixed angular partition $\psi$ from the translated construction, supported inside the true translation rectangle, and one strip covering its support times $[d,2d]$. Put $x=\omega z$. The functions
$$
  \frac{\psi(z)\chi_d(r)}{l a_0},\qquad
  \frac{2\psi(z)\chi_d(r)v_n(r)}{l a_n}\big(\cos nx,\sin nx\big)
$$
as $rr$ entries have images $1,\cos nt,\sin nt$. Extend the time datum boundedly into the periodic $H^{k+10}$ space by the finite reflection formula of the earlier proof. Use these tensors with its Fourier coefficients. Before multiplication by the fixed cutoffs, the modes are orthogonal in $z$ over each full period. A derivative of total order $j$ costs at most $C_j(1+n)^{10+j}$ in that mode after normalization. Integrating over a finite number of periods covering the patch and applying the cutoff product rule gives
$$
                    \|H\|_{H^k}\le C_k\|f\|_{H^{k+10}(I)} .
$$
This proves synthesis by completion. It also gives smooth synthesis for a smooth periodic extension. Mirror copies may be included with weights summing to one.

Conversely for an arbitrary supported tensor of this type, fold the angular variable to one period by summation and let $u_n(r)$ denote the complex angular Fourier coefficients of its radial entry there. The squared sum of $(1+|n|)^k\|u_n\|_{L^2(dr)}$ is bounded by a constant times the spatial $H^k$ norm squared, by finite overlap and Parseval. Translation gives a periodic extension of the output with Fourier coefficients bounded by $C(1+|n|)^{-10}\|u_n\|_{L^2(dr)}$ by (1) and Cauchy–Schwarz in $r$. This proves the forward bound. In particular the image cannot contain all of a strictly rougher Sobolev space on $I$.

Thus on the base motion the **differentiated** moment admits a bounded right inverse from $H^{k+9}(I)$ to the same spatial $H^k$ by taking a time primitive first. The loss is additive and independent of $k$. For the [pressure criterion](./R940-one-pressure-parameter-and-a-stationary-phase-for-correcting-the-whole-closed-motion.md), one can use $k>3$ and compact embedding from spatial $H^k$ into $C^2$, leaving an exact open waist untouched by these metric changes. The Sobolev statement concerns the integrated response to a spatially varying tensor. The position family itself still has only the finite regularity used above. The complete closed pressure branch and its temporal estimates remain open.