# Reciprocity at every higher harmonic of the signed waist amplitude

**Proved.** Suppose the frequency two and the frequency $2k$ linear solutions are resonant, $k\ge2$. In a three-mirror amplitude jet, the obstruction created in frequency $2k$ by $k$ copies of the fundamental is proportional to the return into the fundamental from the resonant mode and $k-1$ copies of the fundamental. We give the proportionality including normalizations. This lets one use a higher resonance to adjust an odd compatibility condition at fixed metric. It does not by itself give nonzero coupling.

Use the smooth reference and real exponential Fourier conventions of the [sixth-order construction](R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md), equations (1)–(2) there. In particular $U,V$ at index $j>0$ mean $2U\cos(2j\theta)$ in $u$ and $2V\sin(2j\theta)$ in $v$. Use $s$ for meridian arclength from the waist, $x$ for the radial ODE variable, $R=1/f$, $p=f_x$, $g_0=1+p^2$. The outward normal derivative has angular entry $n=f(1+g_0u)/\sqrt{g_0}$ and mixed entry $m=f^2v$.

## Statement in terms of mismatches

Write $e$ for the amplitude and $b$ for the additional amplitude. At first order in each take global modes $P=(P_U,P_V)$ and $H=(H_U,H_V)$ of indices $1,k$, respectively. The homogeneous system at index $j$ is
$$
                 U_x=2jV,\qquad V_x=2j B U,\qquad B=f_{xx}/f.
$$
Use the planar waist condition $V=0$ and regularity at the pole. Assume the pure $e$ equations agree from the two ends through order $k-1$, using no indices beyond order. For the terms linear in $b$, require agreement only at the lowest possible index $k-d$ in $be^d$, $0\le d<k-1$. Use no indices below $k-d$. These mixed requirements after $d=0$ are solvable whenever $2,\ldots,k-1$ are nonresonant, by the linear boundary conditions. Only the already matched pure and mixed data can feed these requirements.

Consider the left and right solutions at the following two entries, using the appropriate end condition on each side. Denote by $J_k$ and $J_1$ their vector differences, **waist side minus pole side**.

| monomial | index | cut |
|---|---:|---|
| $e^k$ | $k$ | $s_k$ |
| $be^{k-1}$ | $1$ | $s_1$ |

The cuts may differ. With $[A,B]=A_U B_V-A_V B_U$ and $w_j=1/(2j((2j)^2-1))$, the identity is
$$
              w_1[P,J_1](s_1)=k\,w_k[H,J_k](s_k).                         \tag{1}
$$
If each difference is taken by matching $U$ exactly, the determinants are $P_U(s_1)J_{1,V}$ and $H_U(s_k)J_{k,V}$. Adding any free homogeneous mode to either two-ended calculation does not change that side of (1), since at resonance it is a multiple of the corresponding global mode.

Here and below the coefficients of $be^d$ are ordinary polynomial coefficients. To interpret (1) as a derivative at order $2k-1$, set $b=\beta e^k$. Vary the free coefficient by adding $\beta H$ at order $k$. Even if the pure coefficient has a mismatch at that order, take its two continuations separately. The derivative in $\beta$ at order $2k-1$ and index $1$ uses only the lowest mixed indices just listed, since the remaining $k-1$ factors can lower the index by at most $k-1$. The mismatch is affine in $\beta$ as two uses of the new coefficient would cost degree $2k$. No resonance condition on an unused higher index is needed.

## A closed one-form on a disk

Let $X$ be an isometric family to the finite orders used, on either disk cut out by one material parallel. For its two derivatives write $\partial_e X=Y,\ \partial_b X=Z$ and use rotation vectors $A,C$ so that
$$
                     dY=A\times dX,\qquad dZ=C\times dX.
$$
Such vectors exist by differentiating the orthonormal frame of an isometric immersion. With $d$ denoting surface differentiation,
$$
       (A\times C)\cdot dX=A\cdot dZ,\qquad d(A\cdot dZ)=0.
$$
Indeed the alternating product is $-C\cdot(dA\times dX)=0$ by $d^2Y=0$. Thus the integral around the parallel is zero on the polar disk. On the waist side the same conclusion follows by evaluating the integral on the planar waist where both rotation vectors are vertical, in a normalization fixing the horizontal mirror. Each statement is coefficientwise, so only the differentiated finite orders are needed.

For specificity both sides can be filled independently before comparing the indicated entries. Use formal monomials through $e^k$ and $be^{k-1}$, dropping $b^2$. On the waist side prescribe $V=0$ and choose the mean of $u$ zero. The geodesic in the horizontal plane then turns once and closes by half-turn symmetry. On the polar side use the regular polynomial polar rule of the linked construction. It applies to this finite quotient by taking one coefficient at a time with the same degree argument in the radial variable, allowing the finitely many extra angular indices. Equivalently, give $b$ weight $k$ and work up to weight $2k-1$ before taking the indicated quotient. Integrate the flat frame and position equations from each end. The waist turn and the regular pole ensure periodicity separately. No matching is imposed in the unused entries. Reflection in both fixed vertical planes can be used in each normalization, by starting with the indicated symmetric waist or with the polar frame on the axes.

## Pairing at a cut

Use the frame of increasing $s,\theta$ and exterior normal, denoted by $E,T,N$, with $E\times T=-N$. Differentiation of the frame along a parallel gives
$$
         \partial_\theta A=R\big((\partial_e n) E-(\partial_e m)T\big).
$$
Indeed $E_\theta=R'T-RmN$, $T_\theta=-R'E-RnN$ where $R'=dR/ds$, and $N_\theta=RmE+RnT$. The analogous identity holds for $C$. Compare the two fluxes in **their own moving frames**, so that the integrand uses the components of the rotation vectors and the same fixed vector of components for $R T$. At the reference put
$$
    E=-\sin\alpha\,e_\rho+\cos\alpha\,e_z,\quad
    N=\cos\alpha\,e_\rho+\sin\alpha\,e_z,\quad
    T=e_\theta,\qquad \cos\alpha=1/\sqrt{g_0}.
$$
At nonzero amplitude the same rotation of $E,N$ by this prescribed reference angle defines the computational frame in place of $e_\rho,e_z$.

The reference rotation equation with input $\delta n=n_l\cos l\theta$, $\delta m=m_l\sin l\theta$, $l=2j>0$, has
$$
 A=a\sin(l\theta)e_\rho+b_*\cos(l\theta)e_\theta+c\sin(l\theta)e_z,\quad
 a=\frac{R(m_l-l\sin\alpha\,n_l)}{l^2-1},\qquad
 c=\frac{R\cos\alpha\,n_l}{l}.
$$
This follows by solving $la-b_*=-R\sin\alpha\,n_l$ and $a-lb_*=-Rm_l$. Hence the integrated product for inputs of the same index is
$$
 \frac{\pi R^3\cos\alpha}{l(l^2-1)}
       (n_l^A m_l^C-m_l^A n_l^C)
           =4\pi w_j [ (U_A,V_A),(U_C,V_C)] .                             \tag{2}
$$
Different indices pair to zero by orthogonality.

We justify use of the reference pairing in the difference of fluxes. In components the rotation ODE has constant coefficients at order zero and higher coefficients linear in the changes of $n,m$. Its inversion at order zero preserves each angular index. There is no homogeneous ambiguity in the two-mirror class. A constant ambient axial vector fixed as a rotation vector by both plane reflections is zero, since rotation vectors transform by the determinant times the orthogonal map. This also gives uniqueness in the mean. Therefore at $b=0$ the coefficient of $e^d$ in $A$ has indices at most $d+1$, and in $C$ it has indices at least $k-d$ for $0\le d\le k-1$. These follow inductively by multiplying the coefficient changes of order $i$, whose indices are at most $i$, by earlier terms. In the lowest index for $C$ only earlier lowest indices can contribute. The same support argument in the radial equations, or the multiplication rule in the linked construction, permits arbitrary unused mixed data within this support.

At a common cut compare the coefficient of $e^{k-1}$ in the two zero fluxes. Every paired index must attain the upper and lower bounds simultaneously. The matched intermediate data cancel. The difference at $e^{k-1}$ in $A$ in index $k$ has reference input $kJ_k$, and the difference in $C$ in index $1$ has reference input $J_1$. Thus (2) yields
$$
                      w_1[P,J_1]+k w_k[J_k,H]=0 .
$$
Finally, at each of the two selected entries both sides solve the same inhomogeneous equations, because their sources use only matched earlier data. The jumps consequently propagate by the homogeneous traceless system. Each determinant in (1) is constant when its own cut moves. This proves (1) also at different cuts.
