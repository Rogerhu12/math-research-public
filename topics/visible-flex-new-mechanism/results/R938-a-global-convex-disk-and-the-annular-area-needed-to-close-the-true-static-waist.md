# A global convex disk for the static round tail and the exact annular work needed to reach it

Use the material sphere and the single static cap problem of [the exact near-stadium waist and both true disks](R938-one-static-Gauss-equation-with-the-exact-near-stadium-waist-and-both-polar-disks.md). The radius of the round unit-curvature material tail is $R=\pi/2-181/400$. The argument works for any $0<R<\pi/2$. It constructs an exact positive Gauss–Codazzi tensor throughout the closed disk for **every smooth Dirichlet input** and gives the exact remaining scalar boundary equation on the true annulus. The annular area balance below uses only its actual second-form fields and the fixed meridian label. It applies to the alternative [negative-curvature entrance](R938-an-exact-negative-entrance-for-the-full-marked-near-stadium-waist.md) whenever a subsequent annulus reaches such a round disk.

## 1. A Euclidean convex Dirichlet problem with arbitrary smooth boundary

Write $\sigma=dr^2+\sin^2r\,du^2$ on the material disk, $\mathbf n=(\cos r,\sin r\,e_r)$ in $\mathbb R^3$, and $e_r=(\cos u,\sin u)$, $e_\theta=(-\sin u,\cos u)$ in a fixed oriented plane. Every smooth symmetric Codazzi tensor $b$ on this disk is $\nabla_\sigma^2 h+h\sigma$. Indeed the Cartesian-valued form $d\mathbf n\circ b^\sharp$ is closed. Its tangential exterior derivative vanishes by Codazzi and its normal exterior derivative by symmetry. Integrate it on the simply connected disk to a vector $Z$. For $h=Z\cdot\mathbf n$ one gets $Z=h\mathbf n+d\mathbf n(\nabla h)$ by differentiating $h$. Differentiating this last expression proves the representation. Its only ambiguity is $h\mapsto h+a\cdot\mathbf n$ for a constant vector $a$.

Use the planar material coordinate $\xi=\tan r\,e_r$ on $|\xi|\le q=\tan R$. Set $W=(1+|\xi|^2)^{1/2}$ and $H(\xi)=Wh(\mathbf n)$. The degree-one homogeneous extension of $h$ evaluates at $(1,\xi)$ to $H(\xi)$. Its Hessian at $\mathbf n$, restricted to the tangent plane, is $b$ and its radial kernel contains $\mathbf n$. The tangent projection of $(0,v)$ at $\mathbf n$ is $W d\mathbf n(v)$. Homogeneity of the Hessian now gives $D_iD_jH=Wb_{ij}$ in $\xi$ coordinates. The sphere metric is $W^{-2}I-W^{-4}\xi\xi^\top$ with determinant $W^{-6}$. Therefore
$$
     \det_\sigma b=W^4\det D^2H,\qquad
     b>0\ \Longleftrightarrow\ D^2H>0 .
$$
Given any smooth rim data $F$, solve
$$
   \det D^2H=(1+|\xi|^2)^{-2},\quad H|_{|\xi|=q}=F,\quad D^2H>0 .
   \tag{1}
$$
There exists a unique strictly convex smooth solution up to the boundary. The disk is bounded with smooth uniformly convex boundary. The right side is smooth and bounded below by $(1+q^2)^{-2}>0$. A smooth extension of $F$ exists and adding a large constant multiple of $|\xi|^2-q^2$ gives a strict convex subsolution with the same boundary. These are the hypotheses of Caffarelli, Nirenberg and Spruck, *The Dirichlet Problem for Nonlinear Second-Order Elliptic Equations I*, Theorem 1.1, pp. 369–370 (1984). [Author's paper](https://math.jhu.edu/~js/Math742/cns1.pdf)

Setting $h=H/W$ now yields $\det_\sigma b=1$ and exact Codazzi on the entire disk, including the pole in a regular Cartesian chart. An immersed position with first form $\sigma$ and second form $b$ follows from the fundamental theorem of surfaces: the Gauss–Weingarten connection is flat, its frame has trivial holonomy on the simply connected disk, and the solder form is closed. This immersion is unique up to one common proper Euclidean motion with oriented frames. The auxiliary $Z=h\mathbf n+\nabla h$ used to represent the tensor has first form $b\,\sigma^{-1}b$ in general. The physical immersion uses the frame integration above. The conclusions here only require an immersion. Global embeddedness and its actual normal tube require additional evidence.

## 2. A single nonlinear boundary function for the true second form

At the rim set $s=\sin R,\ c=\cos R$. Let $L,M$ be the tangential-tangential and tangential-inward entries of the annular shape in the orthonormal frame $(s^{-1}\partial_u,-\partial_r)$. Write $f=h|_R$ and $\eta=h_r|_R$, with radial derivative directed out of the disk. The known connection of $\sigma$ gives
$$
      L=f+f''/s^2+(c/s)\eta,\qquad
      M=-(\eta'-(c/s)f')/s.                         \tag{2}
$$
Suppose $\int M=0$ and take its periodic zero-mean primitive $J$. For general data require the first sine and cosine coefficients of $L+cJ$ to vanish. In the present reflection class $L$ is even, $M$ is odd, and both are $\pi$-periodic, so all three linear conditions hold. Integrating (2) gives
$$
     (1+\partial_u^2)f=s^2(L+cJ)-scC,\qquad
     \eta=(c/s)f-sJ+C.                              \tag{3}
$$
Changing the additive constant $C$ or the first harmonics of $f$ adds precisely $a\cdot\mathbf n$ to the disk potential and its radial derivative. One may take $C=0$ with zero first harmonics. In planar coordinates this ambiguity is addition of an affine function to $H$ and preserves (1).

Solve (1) with $F=f/c$. For this input define the full angular discrepancy
$$
             \mathcal D(L,M)(u)=H_\rho(q,u)-c\eta(u)-s f(u),
             \qquad \rho=|\xi| .                     \tag{4}
$$
The derivative of $h=\cos r\,H(\tan r,u)$ proves the signs and factors in (4). An exact annular immersion on the same metric with smooth $L,M$ and $L>0$ extends by a positive round disk with matching two-jets if and only if (4) vanishes identically (and the stated three linear conditions hold). Necessity follows from the representation and uniqueness of (1). Conversely (4) makes the full first jets of the two potentials at the rim the ones in (3), so the two entries (2) coincide. Both metrics have $K=1$ at the join. The remaining entry on either side is $(1+M^2)/L$. Align the two oriented frames and positions at one mark. Along the rim their angular frame equations use the same intrinsic connection and the two common entries $L,M$. Uniqueness of this angular ODE matches the whole oriented rim and its position. Equality of the complete second form gives all Cartesian two-jets. This argument assumes a genuine annular immersion; a numerical shape with unresolved annular Gauss defect still has that separate equation. If an orientation gives a negative definite disk, reverse all three second-form signs before applying the positive convention.

The scalar has an exact mean correction. Replacing $L$ by $L+\lambda$ at fixed $M$ in (3) adds $s^2\lambda$ to $f$ and $sc\lambda$ to $\eta$. The unique solution of (1) acquires the constant $s^2\lambda/c$. Thus (4) changes by the constant $-s\lambda$. Choosing $\lambda=\operatorname{mean}(\mathcal D)/s$ cancels the mean in one step, provided the resulting true $L$ is positive. The annular Codazzi equations really allow this mean direction at fixed $p$: choose any smooth $\phi$ supported away from both ends with $\int p'\phi\,dt=p(t_*)$ where $t_*$ denotes the seam. Such a function exists since $p'(t_*)=-c\ne0$. Set $\delta n=\lambda\phi,\delta m=0,\delta l=\lambda p^{-1}\int_0^t p'\phi$. The waist and its prescribed noncircular shape are unchanged and $\delta l(t_*)=\lambda$. The annular Gauss equation must still be satisfied after a correction. The nonconstant part of (4) is independent of this additive mean.

## 3. The gradient-image area and boundary convexity checks

For the Dirichlet gradient at the rim the desired value is the planar vector
$$
             G=(c\eta+s f)e_r+(f'/s)e_\theta .
$$
Differentiating and using (2) gives $G'=s(Le_\theta-cMe_r)$. In particular the latter field must integrate to zero. Define the closed curve $P$ up to translation by $P'=Le_\theta-cMe_r$. A positive matched disk requires
$$
    {\cal A}(P):=\tfrac12\oint P\times P'\,du=\pi,\qquad
    (P(u)-P(v))\cdot(e_r(u)-e_r(v))>0
        \quad (u\ne v\ \mathrm{mod}\ 2\pi).            \tag{5}
$$
Here $x\times y=x_1y_2-x_2y_1$. Indeed $G=\nabla H(q e_r)=sP+\mathrm{constant}$. The area identity follows by Stokes applied to the exact gradient:
$$
       s^2{\cal A}(P)=\int_{|\xi|\le q}\det D^2H\,d\xi
       =\pi q^2/(1+q^2)=\pi s^2 .
$$
Strict convexity, integrated along the chord joining the two boundary points, gives the second inequality. Both readouts use only the incoming angular second form. Neither replaces the full function (4).

## 4. Exact signed transport of the waist deficit through the annulus

Let $g=dt^2+p(t)^2du^2$ with $t$ directed from waist to disk and $p>0$ through the full annulus. Use $l,m,n$ in the true orthonormal frame $(p^{-1}\partial_u,\partial_t)$. Work with $C^1$ fields and $C^2$ meridian, or piecewise such fields with matching boundary values for which each following integral and limit exists. Keep $\pi$-periodic $l,m,n$. The two equations of Codazzi are
$$
    p l_t=m_u+p'(n-l),\qquad p m_t=n_u-2p'm .
$$
Set $K=-p''/p,\ E=1+pp''-p'^2$, and take periodic planar primitives
$$
             S_u=p(l e_\theta+p'me_r),\qquad V_u=m e_r .
$$
Their right sides are antiperiodic over a half-turn. Consequently both full-period integrals vanish, and smoothly chosen additive constants do not affect the area or its derivative. Direct differentiation gives
$$
        (S_t)_u=\partial_u(m e_\theta+p'n e_r)+E V_u .
$$
For $A={\cal A}(S)$ one has $A'=\oint S_t\times S_u\,du$. Since
$(m e_\theta+p'n e_r)\times S_u=p p'(ln-m^2)$, it follows that
$$
 \boxed{\quad (A+\pi p'^2)'=
   p E\oint V\times(l e_\theta+p'me_r)\,du
       +p p'\oint(ln-m^2-K)\,du .\quad}                \tag{6}
$$
In the current symmetry class the derivative of the area can also use the scalar Fourier inverse on the zero-first-harmonic subspace. Indeed write $S=a e_r+b e_\theta$. Its defining ODE gives $(1+\partial_u^2)b=p(l_u-p'm)$ up to the translation harmonics. Integration by parts in the first term of (6) gives $E\oint S\times V_u=-E\oint b\,m$. This signed term distinguishes which regions actually transport the required area. The term involving $ln-m^2-K$ separately records any annular Gauss error for inputs paying Codazzi exactly.

At a true unit round tail, $p(t_*)=s,\ p'(t_*)=-c$. Hence $S=sP+\mathrm{constant}$ and (5) gives $A(t_*)+\pi p'(t_*)^2=\pi$. At the actual waist $p(0)=1,\ p'(0)=0,\ l(0,u)=\kappa(u),\ m(0,u)=0$ and $\int\kappa=2\pi$. The initial primitive has derivative $\kappa e_\theta$. Write $a''+a=\kappa$ with zero first harmonics, so this primitive is $a e_r+a'e_\theta$. For
$\kappa=1+\sum_{j\ge2}(\alpha_j\cos ju+\beta_j\sin ju)$ this gives
$$
 \pi-A(0)=\frac{\pi}{2}\sum_{j\ge2}
            \frac{\alpha_j^2+\beta_j^2}{j^2-1}>0         \tag{7}
$$
for every nonconstant $\pi$-periodic waist. For the first near-stadium input of radius $9/25$, curvature floor $10^{-4}$ and smoothing support $\epsilon=10^{-5}$, already $\alpha_2=2(1-10^{-4})\sin(9\pi/25)\widehat\eta(2)/((9/25)\pi)$, with $\widehat\eta(2)\ge\cos(2\epsilon)$. In particular $\sin(9\pi/25)>\sin(\pi/3)=\sqrt3/2$, $\cos(2\epsilon)>0.999$, and $3.14<\pi<22/7$ give $\pi\alpha_2^2/6>1$. No spatial or temporal sampling enters this bound. For a new smooth two-curvature waist the same formula uses its own high/low curvature difference and high-arc angular width.

For an exact immersion the last term of (6) vanishes, so the first term must integrate in $t$ to precisely (7). Annuli with $m\equiv0$ or with $E\equiv0$ cannot cap any of these nonconstant waists by this true round disk. For a computed annulus and a computed cap the left side, the signed shear contribution, the Gauss defect, and the discrepancy from area $\pi$ have separate meanings. The balance allows a search to enforce genuine transport from the prescribed physical waist while (1) eliminates the unknown polar interior. These results do not solve the remaining nonlinear annular equation or prove normal thickness, marked displacement, or image change of a completed surface.
