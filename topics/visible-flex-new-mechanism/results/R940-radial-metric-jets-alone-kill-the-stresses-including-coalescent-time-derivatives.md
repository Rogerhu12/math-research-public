# A radial change alone removes the stresses for finitely many poses and time derivatives

**Proved.** In the [local inverse problem](./R940-a-support-preserving-differential-inverse-for-the-metric-differences-of-any-finite-list-of-poses.md) one can retain rotational invariance of the metric during preparation. We also allow coalescing times, in the sense of simultaneously prescribing arbitrarily many derivatives at finitely many times. The number and orders must be fixed in advance. The final metric after nonlinear correction can lose the rotational invariance.

Use a coordinate cylinder with
$$
          g=dv^2+R(v)^2d\theta^2,\qquad R>0,\quad R''>0 .
$$
Work at a point of $v=0$. Let the poses be indexed by $i=1,\ldots,n$ and let $r_i\ge1$ count the value and the desired subsequent time Taylor coefficients at each pose. Put $d=\sum r_i\ge2$. The independent time variables are local, with no factors of a time step. Write
$$
       A=\bigoplus_i \mathbb K[t_i]/(t_i^{r_i}),\qquad
       \tau(a)=\sum_i [t_i^{r_i-1}]a_i ,
$$
where $\mathbb K$ is either the reals or the field of real formal Laurent series in an amplitude $e$. In the latter case all geometric formulas below can be used on the expansions of real poses with nondegenerate zeroth order geometry. Prescribe formal Gauss-Codazzi jets over $A$ for this scalar metric, with the pure angular Cauchy jets of
$$
                  L=h_{\theta\theta},\qquad M=h_{\theta v}
$$
given and $L$ a unit. Assume the following conditions at the point.

1. The two asymptotic speeds of each pose, written with $v$ as evolution variable, have mutually distinct values across all $2n$ lines. In each block of length at least two both speeds have nonzero first time derivative.
2. The $n$ values of $L^2$ are distinct. In each block of length at least two the first time derivative of $L^2$ is nonzero.
3. The value of $M$ in each block is nonzero.

For Laurent series these tests are over the field, so leading differences may be arbitrarily small powers. Then one can change only finitely many **radial** Taylor coefficients of $R$ above any prescribed order, retaining the entire free angular data, to obtain a successful finite stress test. In the series case the changes may all be real constants times $e^q$ for any one preassigned positive integer $q$. The test gives a differential right inverse of the variation of the common metric equations, including all time derivatives. Its compact-region power bounds are stated below.

## The equations and the length of a seed

For an $A$-valued map $X$ the equations are that $\tfrac12 dX^T dX$ vanish modulo the line $\mathbb K\,1$ in each component, using the **same** scalar for all the value slots of that component and zero in every higher slot. Pair by $\tau(ab)$, which is nondegenerate by testing against complementary monomials in each block. Thus the adjoint stresses are $A$-valued symmetric contravariant densities with $\tau S=0$. Just as in the local inverse proof, their equations are
$$
        \partial_a S^{ab}+\Gamma^b_{ac}S^{ac}=0,\qquad h:S=0.            \tag{1}
$$
All algebraic projections to tangent and normal directions are valid over $A$ by the unit determinant. For nearby maps not satisfying the common metric equations one uses their actual $A$-valued connections and second forms. A full column rank finite test still gives a differential right inverse there by the matrix left inverse and formal adjoint in the local inverse proof, using the constant trace pairing or its expression in ordinary coordinates.

Use the divergence through order $b-1$ and the algebraic equation and trace through order $b$. At a homogeneous order $b$ with lower differences zero, lowering the upper indices by the coordinate area form gives in each block a symmetric form of degree $b+2$, by the divergence equations. Contraction by the cofactor of $h$ makes it a sum of the two pure powers at the two null covectors over that block ring. Indeed the two covectors are a basis and the contraction becomes a unit times a mixed derivative. Normalize each covector as $\xi=d\theta-\lambda\,dv$. The $vv$ stress entry has degree $b$ and is the sum of the same coefficients times $\xi^b$.

For $b\ge 2d$, imposing just the trace on this last entry, even **modulo terms divisible by $v^{2d}$** in the homogeneous Taylor polynomial, kills both coefficients in every block. The coefficients of $\theta^{b-j}v^j$ for $0\le j<2d$ test the trace pairings against all polynomials in the speeds of degree below $2d$, after removing nonzero binomial factors. Such polynomials can assign all $2d$ scalar entries independently. In fact their kernel is divisibility by the product of the linear factors of the value speeds to their respective multiplicities, since the first derivatives are units where required. The degree of that product is $2d$. Nondegeneracy of the trace pairing proves the assertion. In particular all stress orders above $2d$ are uniquely determined, when consistent, by the seed through order $2d$.

## A seed surviving all continuations would have fixed angular data

Among all finite admissible changes of the high radial coefficients and all finite prolongation orders at least $2d$, minimize the dimension of the surviving seed space. Fix a choice achieving the minimum and fix the radial coefficients it used. If the minimum is positive, choose a nonzero seed in that space. For **every** continuation changing only sufficiently high radial coefficients it extends uniquely through all orders. Indeed the new seed space is contained in the fixed one and cannot have smaller dimension. This argument works for real multiples of $e^q$ as well, minimizing the dimension over $\mathbb K$.

Write $u=S^{vv},\ w=S^{v\theta},\ z=S^{\theta\theta}$ and $a=R'$. For clarity the exact evolution formulas, with $\theta$ indicated by a subscript and prime denoting $v$, are
$$
 \begin{aligned}
 H&=h_{vv}=(M^2-Ra')/L,\\
 L'&=M_\theta+(a/R)L+RaH,\qquad M'=H_\theta-(a/R)M,\\
 z&=-(2Mw+Hu)/L,\qquad
 u'=-w_\theta+Ra z,\qquad w'=-z_\theta-2(a/R)w .
 \end{aligned}                                                        \tag{2}
$$
They follow from Gauss, Codazzi and (1), with $\Gamma^v_{\theta\theta}=-Ra$ and $\Gamma^\theta_{\theta v}=a/R$.

Compare two such high continuations, agreeing up to a difference divisible by $v^{m+2}$ in $R$, with $m>2d$ beyond the fixed test. From the same angular data and (2), the differences of $L,M$ are divisible by $v^{m+1}$ and that of $H$ by $v^m$. We claim the differences of $u,w$ are divisible by $v^{m+1}$ and that of $z$ by $v^m$. Here divisibility is in formal series in $(\theta-\theta_*,v)$.

Prove the claim in increasing total degree $b$. Below $m$ the equations are unchanged and the seed gives uniqueness. At degree $b\ge m$, in the algebraic equation for the new homogeneous differences the known forcing is divisible by $v^m$. In the two divergence equations the known forcing of degree $b-1$ is also divisible by $v^m$. This follows by induction since only undifferentiated lower stress entries enter the connection terms. There is a particular solution without trace conditions of the required divisibilities. Take zero angular data for the new $u,w$, solve the algebraic row for $z$ with the constant leading coefficients at the point, and integrate the two principal divergence equations in $v$ in increasing powers of $v$. The angular differentiations do not decrease a power of $v$. The remaining homogeneous solution has zero trace on its $vv$ entry modulo $v^m$, because the actual difference has zero trace. The polynomial test above kills it. This proves the claim. In particular the full pure angular germs of $u,w$ at the seam are the same for every high continuation.

## The radial test

In (2) the large derivative of the radial control is $a'$. Holding $R$ fixed and retaining only the coefficient of $a'$ gives the following differentiation with respect to $a$:
$$
        L_a=-R^2a/L,\quad M_a=-R(1/L)_\theta,\quad
        u_a=-R^2a u/L^2,\quad w_a=-R(u/L^2)_\theta .
$$
Use variables in which this derivative disappears. Set
$$
        C=L^2+R^2a^2,\qquad P=u/L,\qquad
        B=M+\partial_\theta J,\qquad E=w+\partial_\theta(PJ),
$$
where $J=J(C,R,a)$ is the local primitive in $a$ at fixed $C,R$ of $R/L$ and $L$ is the branch of $\sqrt{C-R^2a^2}$ through the given entry. This just uses formal Taylor expansion about the point, taking the primitive zero at the original constant $a(0)$. The square root branch exists by the unit condition, separately in each block. The displayed four variables have zero $a'$ coefficient in their evolution. Conversely recover $L,u,M,w$ by the displayed formulas and $R'=a$. Thus the new system has the form
$$
              Y'=\Phi(Y,\partial_\theta Y,\ldots,a),
                  \qquad Y=(R,C,P,B,E),                               \tag{3}
$$
involving finitely many angular derivatives, with no transverse derivative of $a$. It has common initial data for every continuation by the preceding argument.

Add $s v^k$ to $a$ for any sufficiently large integer $k$, integrating it into $R$. In the Laurent case first use $s=e^q c$ for all real $c$. Each fixed coefficient in the spatial recurrence (2) with the fixed angular data is polynomial in $s$ because the zero-order denominators do not vary. Hence every trace identity holds with $s$ a formal indeterminate in either case.

We specify a coefficient limit in (3). For each fixed $j\ge1$, the coefficient $[s^j]Y$ is divisible by $v^{kj+1}$, and for each fixed $l$ the coefficient at $v^{kj+l}$ tends to zero as $k$ increases. This limit is coefficientwise in the angle. Over $\mathbb K$ the assertion means that the coefficient is a rational function of the integer $k$ over the field, of strictly negative degree at infinity, or zero. For divisibility use multiplication and one integration in $v$. For the second assertion proceed in increasing $l$, taking all needed $j$ up to a fixed finite order. A source term at $v^{kj+l-1}$ after removing its shifts $v^{ki}$ only uses offsets at most $l-1$ of previously determined positive-order differences or the explicit $s v^k$. It is bounded at infinity in the stated sense. The integration divides by $kj+l$. The unvaried coefficients are independent of $k$. Taylor expansion about the unvaried solution at each order in $s$ uses only finitely many such products for each coefficient, including when angular derivatives occur.

Apply this limit to $\tau u=0$, or
$$
                  \tau\big(P\sqrt{C-R^2a^2}\big)=0 .
$$
For every $j,l\ge0$ take $[s^j v^{kj+l}]$, then the constant at infinity. All contributions from changes of $Y$ vanish and the explicit substitution for $a$ remains. Thus for the **unvaried full spatial germs**
$$
              \tau\big(P\sqrt{C-R^2(a+s)^2}\big)=0
                      \quad\text{as a series in }s .                   \tag{4}
$$
Pass if necessary to the fraction field of the scalar spatial germs. Expansion of (4) in $2R^2as+R^2 s^2$, a nonzero series of positive order, gives
$$
                         \tau\big(u(L^{-2})^j\big)=0
                         \quad(j=0,1,\ldots).
$$
Indeed all coefficients of $(1-x)^{1/2}$ are nonzero, and substitution of a nonzero scalar series of positive order is injective. By condition 2, polynomials through degree $d-1$ in $L^{-2}$ span the full block algebra over this fraction field, by the same interpolation as before. Hence $u=0$. The argument applies at every admissible continuation since further high changes remain available.

With $u=0$, (2) gives
$$
                  w_\theta=-2Ra(M/L)w .                                \tag{5}
$$
Here $w=E$, $P=0$, and $M=B-\partial_\theta J$. Repeat the limit for (5). The left side and $w$ on the right remain fixed, while $a$ on the right is replaced by $a+s$ at fixed $C,R,B$. To see that the resulting multiplier cannot be constant, in a single value block write $x=a+s$ and differentiate with respect to $x$. At fixed $C,R,B$ one has
$$
           L_x=-R^2x/L,\qquad M_x= R C_\theta/(2L^3).
$$
If $xM/L$ were a constant $c$ in $x$ then $M=cL/x$, giving
$$
                   -c C(C-R^2x^2)=R C_\theta x^2/2 .
$$
The constant coefficient forces $c=0$ since $C$ is nonzero, contradicting condition 3. Thus in every block at least one positive coefficient in $s$ has nonzero value, and so is a unit over the fraction field. Equation (5) forces $w=0$ in every block, and $z=0$ follows. This contradicts the surviving nonzero seed. The minimum is zero and a finite successful radial preparation exists.

## Bounds when times are close or carry derivatives

The propagation of a nonzero formal minor on a connected spatially analytic region in the [shared jet proof](./R940-one-shared-intrinsic-jet-removes-the-finite-stresses-with-power-bounds-near-coinciding-poses.md) applies with one additional separation requirement. On the compact set used for the correction assume that the distinct value speeds have pairwise differences bounded below by a positive multiple of $e$ in absolute value and the first derivatives in every longer block have the same lower bound. Assume bounded jets at every fixed order used and nondegeneracy of each individual geometry uniformly down to zero. Conditions 2 and 3 need only have held at the one preparation point.

Indeed at any one homogeneous order $b\ge2d$ the principal equations without trace have a bounded inverse on the complement of their kernel. The area-form reduction and two simple lines within each block use only uniformly bounded changes of basis with bounded inverses, or use constant rank and compactness. On the kernel the remaining trace system on the first $2d$ coefficients is the transpose, up to fixed binomial factors and the trace pairing, of polynomial evaluation in the speed blocks. Prescribe ordinary Taylor derivatives by inverting the time series substitution in each block through the required length, which costs at most a power of $1/e$ by the first derivative bound. Interpolate these ordinary jets at the distinct values by taking for each point the product of the factors of all the other points with their multiplicities and dividing the requested jet by that product there. Truncate the quotient to the required length and multiply back. This costs at most another power of $1/e$. The same proof applies to nearby map jets with their own block metrics. These are precisely the principal estimates needed for the adjugate and scaled Taylor argument in the linked proof. That argument and the resulting polynomial bounds on the finite differential right inverse therefore hold also with these time derivatives. The matrix sizes, orders and exponents can depend on the entire list of lengths.

This preparation uses no angular modes of the intrinsic metric. It makes it possible to use the unchanged angular action in a formal family before correcting a finite collection of time derivatives. There is no inverse here for a continuum of independently prescribed times.
