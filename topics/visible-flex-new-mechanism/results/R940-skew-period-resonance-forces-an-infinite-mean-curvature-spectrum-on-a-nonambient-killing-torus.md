# Reconstructing a torus from its nonconstant mean curvature modes and the obstruction from a skew period

**Proved.** Give the plane the metric $f(x)^2(dx^2+du^2)$, where $f>0$ is $C^2$ and $L$-periodic. Use the identifications
$$
 X(x,u+2\pi)=X(x,u),\qquad X(x+L,u)=X(x,u+\gamma).
$$
If a $C^2$ isometric immersion of this torus in $\mathbb R^3$ has signed mean curvature of uniformly finite Fourier degree in $u$, every material shift in $u$ is induced by an ambient rotation. This includes arbitrary shear $\gamma$ and changing signs of Gaussian curvature. There is no Cartesian bandwidth hypothesis.

The [two-pole proof for a sphere](R938-finite-angular-mean-curvature-forces-ambient-rotation-on-a-complete-rotational-sphere.md) uses vanishing scale at both ends. Here the top mixed mode can survive that step. The missing constraint comes from a resonance of the lower modes on the transverse period. The [finite Cartesian degree theorem](R940-a-closed-surface-with-a-rotational-metric-and-finite-angular-Fourier-coordinates-is-a-surface-of-revolution.md) assumes control of the three embedding coordinates. We also give an inverse prescription for an unrestricted spectrum, including a scalar quadrature for the average Gauss equation.

## Fourier variables on the material torus

Let $A,B,C$ be $\mathrm{II}_{xx},\mathrm{II}_{xu},\mathrm{II}_{uu}$ in this order and put
$$
 z=f'/f,\qquad \eta=2 f^2 H=A+C.
$$
Gauss and Codazzi give
$$
 AC-B^2=-f^2 z',\qquad B_x=A_u,\qquad C_x=B_u+z(A+C). \tag{1}
$$
Indeed the nonzero connection coefficients up to symmetry of the lower pair are $\Gamma^x_{xx}=z,\Gamma^x_{uu}=-z,\Gamma^u_{xu}=z$. Commuting derivatives of the orthonormal frame gives (1) distributionally at the stated regularity. All entries are continuous and the Gauss equation holds pointwise. With the convention $e^{iku}$ the $k$-th coefficients have multiplier $e^{ik\gamma}$ over $L$. In particular $B_k,C_k$ are $C^1$ since their derivatives in (1) are continuous.

For $k>0$ the equations reduce to
$$
 (B_k+iC_k)'=-k(B_k+iC_k)+i(k+z)\eta_k,\qquad
 (B_k-iC_k)'= k(B_k-iC_k)+i(k-z)\eta_k. \tag{2}
$$
A bounded homogeneous solution on the entire real line vanishes. Thus if $H$ has uniformly finite degree, so do all three entries.

## The highest mode has a real slope

Take $n>0$ the largest positive index occurring in at least one of the entries. The Gauss coefficient at $2n$ yields $A_n C_n=B_n^2$. On any component where $B_n\ne0$ let $q=B_n/C_n$. Then
$$
 q'=-z q(1+q^2),\qquad B_n'=in q B_n .
$$
The first equation preserves the real axis and has unique local solutions. On a component either $q$ is real or its imaginary part is of one strict sign. Consequently $|B_n|$ is monotone there. A proper component has two finite endpoints at which $B_n$ vanishes, by periodicity of its modulus. This excludes proper components. If the component is the whole line, periodicity of $|B_n|$ forces $q$ real, and $q$ is $L$-periodic. In the remaining case $B_n\equiv0$, (1) gives $A_n=0$ and $C_n$ a nonzero constant. We may then take $q=0$. In all cases
$$
 C_n\ne0\ \text{everywhere},\qquad B_n=q C_n,\qquad A_n=q^2 C_n,
 \qquad q\in\mathbb R,\quad q'=-z q(1+q^2).
$$

## A resonance for each lower mode

Use the real shear of the second form
$$
 D=B-q C,\qquad E=A-2q B+q^2 C,\qquad EC-D^2=-f^2 z'.
$$
Here $D_n=E_n=0$. Directly from (1), for every positive $j$,
$$
 \begin{aligned}
 D_j'&=(ijq-2zq^2)D_j+(ij-zq)E_j,\\
 C_j'&=(ijq+z(1+q^2))C_j+(ij+2zq)D_j+z E_j .
 \end{aligned} \tag{3}
$$
Suppose $D_k=E_k=0$ for all $k>j$, where $1\le j<n$. The coefficient $n+j$ of the determinant is $E_j C_n$, since $2j<n+j$. Hence $E_j=0$. If $D_j$ is nonzero somewhere, the first line of (3) makes it everywhere nonzero. The modulus of $C_n$ evolves by the factor $\exp\int z(1+q^2)$, so the integral of $z(1+q^2)$ over a period is zero. Write $Q(x)=\int_0^x q$ and $G(x)=\exp\int_0^x z(1+q^2)$. Then
$$
 D_j=d\,e^{ijQ}P,\qquad P(x)=\exp\left(-2\int_0^x zq^2\right)>0,\qquad d\ne0 .
$$
Both $P$ and $G$ are periodic, the former also by the modulus of $D_j$. The phase $e^{ijQ}$ has exactly the skew multiplier of $D_j$, hence also that of $C_j$. It follows that $C_j e^{-ijQ}/G$ is periodic. Its derivative integrates to
$$
 0=d\int_0^L(ij+2zq)P/G\,dx .
$$
After division by $d$, the imaginary part on the right is strictly positive. Thus $D_j=0$, proving the descending step. By reality only the means of $D,E$ remain. The coefficient $n$ of the determinant now gives $E_0 C_n=0$, so $AC-B^2=-D_0^2\le0$. A compact immersed surface has a positive curvature point. For example, maximize the squared distance to a fixed point outside its image. At the maximum the Hessian inequality with the radial normal bounds both signed principal curvatures above by minus the reciprocal of that distance. This contradiction eliminates every positive mode.

The metric and second form are therefore invariant under the entire circle. Matching position and an oriented frame determines a unique proper Euclidean motion carrying the map to each shifted map, by uniqueness for the frame system. They form a continuous circle action with a fixed point by averaging. Its nontrivial connected image consists of rotations about a common axis.

## Exact reconstruction allowing the missing modes

For a search one can prescribe $f,\gamma$ and only the **nonconstant** angular part of $\eta$. Suppose first that these data are smooth, with the stated multipliers. Extend all coefficients to the real line by those multipliers. The two solutions of (2) are
$$
 \begin{aligned}
 B_k+i C_k &=i\int_0^\infty e^{-ks}(k+z(x-s))\eta_k(x-s)\,ds,\\
 B_k-i C_k &=-i\int_0^\infty e^{-ks}(k-z(x+s))\eta_k(x+s)\,ds .
 \end{aligned}
$$
They obey the required skew relation. Each right side has sup norm at most $(1+\|z\|_\infty/k)\|\eta_k\|_\infty$. Take $A_k=\eta_k-C_k$ and negative modes by reality. Smoothness follows by differentiating the translated data in the integrals and summing the rapidly decreasing coefficients. Write $\widetilde A,\widetilde B,\widetilde C$ for the zero-mean series and let
$$
 R=\langle\widetilde A\widetilde C-\widetilde B^2\rangle
$$
denote their angular average of the determinant. Choose constants $J,T$ and set $B_0=J$. The remaining average equations require
$$
 C_0^2=f^2\left(T-z^2-2\int_0^x \frac{zR}{f^2}\,ds\right)-J^2,\qquad
 A_0 C_0=J^2-f^2 z'-R. \tag{4}
$$
In the integral all functions are evaluated at $s$. Indeed $C_0'=z(A_0+C_0)$ and the average Gauss equation imply
$$
 \left((C_0^2+J^2)/f^2+z^2\right)'=-2zR/f^2 .
$$
Thus $\int_0^L zR/f^2=0$ is compulsory. Choose a periodic signed square root of sufficient regularity. On $C_0\ne0$ the product determines $A_0$ and differentiation gives the omitted mean Codazzi equation even at $z=0$. At zeros require the product identity, continuity of $A_0$ and $C_0'=z(A_0+C_0)$ directly, in particular on any full zero interval.

The exact remaining functional equation has zero angular mean:
$$
 A_0\widetilde C+C_0\widetilde A-2J\widetilde B
   +\widetilde A\widetilde C-\widetilde B^2-R=0 . \tag{5}
$$
Equations (2), (4), (5) with the indicated zero tests imply (1) in every mode. For smooth completed data the Gauss–Weingarten equations on the plane then have a globally defined solution by flatness and simple connectivity. One must test **both** Euclidean periods, using a base point and oriented frame at displacements $(0,2\pi)$ and $(L,-\gamma)$. Their return is necessary and sufficient for descent by uniqueness. The construction is for a new isometric carrier whose physical shape is still free.

There is an alternative exact expression for the scalar forcing in (4) which gains one inverse angular derivative. Put $U=\partial_u^{-1}\widetilde B$ with mean zero. Then $U_x=\widetilde A$ by (1). Integration by parts in $u$ yields
$$
 R=\partial_x\langle U\widetilde C\rangle-z\langle U\widetilde\eta\rangle,\qquad
 \langle U\widetilde\eta\rangle=\langle U\widetilde C\rangle+\tfrac12\partial_x\langle U^2\rangle .
$$
For example the part of $\int_0^L zR/f^2$ from all frequencies $|k|>m$ has absolute value bounded by
$$
 \frac1{m+1}\int_0^L
 \| \widetilde B_{>m}\|_2
 \left(\left|(z/f^2)'\right|\|\widetilde C_{>m}\|_2+
 \frac{z^2}{f^2}\|\widetilde\eta_{>m}\|_2\right)dx ,
$$
using normalized angular $L^2$ norms and periodicity of angular averages. This estimates the scalar period, leaving the full angular equation and frame returns independent.

A closed nonambient solution would still need the material amplitude, reach and a genuine change of unmarked image. The [reversible torus construction](closing-a-killing-torus-at-a-second-reversible-geodesic.md) describes one way to change the image when a suitable local screw corridor is retained. The theorem concerns exact circle-invariant metrics. It imposes no fixed numerical lower bound on the residual of a sequence with increasing bandwidth.
