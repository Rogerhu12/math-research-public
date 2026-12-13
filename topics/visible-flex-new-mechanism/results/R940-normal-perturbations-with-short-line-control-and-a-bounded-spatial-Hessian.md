# Normal perturbations with controlled Hessian and uniformly short averages of their metric error

**Proved.** Consider a $C^2$-continuous motion of embedded closed surfaces contained in a fixed spatial ball with reach at least $R>0$. The following bounds depend on this ball, $R$ and the listed spatial fields, but require **no common modulus of the second derivatives**. Use finitely many smooth compactly supported spatial amplitudes $b_i$ with linear phases $\phi_i$ and continuous scalar time weights $c_i(t)$ of absolute value at most one. Put
$$
             Q_t(z)=\sum_i c_i(t)^2 b_i(z)^2\,d\phi_i^2 .
$$
In the mirror case take full transported orbits with identical weights, having pairwise disjoint compact supports within each orbit. Assume the surface has these mirrors.

Given $\rho\in(0,1)$ and $\epsilon>0$, there exist constants $L,C$ such that for every sufficiently small $h>0$ there is a spatial displacement $D_t$ smooth in space, continuous in time in $C^2$, supported in the union of the amplitude supports, with
$$
 \|D_t\|_\infty\le C\sqrt\rho\,h^2,\quad
 \|D_t'\|_\infty\le C\sqrt\rho\,h,\quad
 \|D_t''\|_\infty\le C\sqrt\rho .                                      \tag{1}
$$
The constant $C$ in (1) can be chosen independently of $\rho,\epsilon$ for the fixed list. The displacement is equivariant in the mirror case. On tangent vectors $w$ of the surface at $z$,
$$
 h^{-2}\left(|(I+D_t'(z))w|^2-|w|^2\right)
              =\rho Q_t(z)(w,w)+B_t(z)(w,w)+E_t(z)(w,w),                \tag{2}
$$
where $|B_t|\le\epsilon$ on the surface. The symmetric ambient matrix field $E_t$ is continuous in time, vanishes off the union of the active supports and satisfies
$$
      \|E_t\|_\infty+h\,\operatorname{Lip}(E_t)\le C_1,\qquad
 \sup_{z,|u|=1}\left|\frac1{Lh}\int_0^{Lh} E_t(z+s u)\,ds\right|
                                                      \le\epsilon .    \tag{3}
$$
Constants and the sufficient upper bound on $h$ are independent of the time modulus and of material derivatives. When all weights vanish at a time, all three fields in (2) vanish. The short lines in (3) are in ambient space. There is no fine material coordinate lattice to control.

## Normal extension and random scalar field

Extend the outward unit normal to the tube of width $R/2$ by nearest-point projection and multiply by a smooth cutoff in signed distance equal to one on the tube of width $R/4$, vanishing near the outer boundary. Call this extension $N$. It is globally Lipschitz with a bound depending only on $R$. Indeed the normal coordinates have tangential differential $I+s\,dN$ on a parallel surface with $|s|<R/2$, whose inverse has norm at most two since the absolute curvatures are at most $1/R$. The distance derivative has norm one. The extension by zero thus has bounded derivative, and it varies continuously with the motion, by uniqueness and compactness of nearest points on the smaller tube. Use the same cutoff for all poses. Put $P=I-N\otimes N$. Mollifying $N$ by a smooth radial kernel at radius $h$ gives
$$
       |N_h-N|\le C h,\qquad |DN_h|\le C,\qquad |D^2N_h|\le C/h .
$$

Fix a sufficiently large constant $D\ge1$. On cubes of scale $Dh$ take smooth translated cutoffs $\chi_k$ with $\sum_k\chi_k^2=1$, bounded overlap, supports in balls of radius $C Dh$ around lattice sites, and derivatives of orders one and two bounded by $C/(Dh)$ and $C/(Dh)^2$. Normalize lattice translates of a positive-on-the-unit-cube compact bump by the square root of their sum of squares. Only finitely many matter in the fixed ball.

For one random label use the scalar
$$
 f=\sqrt{2\rho}\,h^2\sum_{i,k}
      c_i b_i\,\chi_k\cos(\phi_i/h+\theta_{ik}) ,
$$
with independent phases uniform on the four multiples of $\pi/2$ modulo $2\pi$. In the mirror case transport the entire summand including its cutoff to its orbit, with the same random variable. There is no self-overlap in any orbit. Later on each time cell use the combination of two independent labels $f=a f_0+b f_1$ with $a,b\ge0$, $a^2+b^2=1$. On consecutive cells take the shared vertex label as the common endpoint, using a continuous quarter circle of weights between consecutive labels.

Take $D_t=fN_h$. The norm bounds (1) are immediate. Choose another invariant smooth distance cutoff $\xi$ equal to one on the surface, supported where $N$ is unit, with bounded spatial gradient (class $C^1$ suffices). Define on all space
$$
        G=h^{-2}\xi P\bigl(D_t'+D_t'{}^t+D_t'{}^t D_t'\bigr)P .        \tag{4}
$$
The field is uniformly bounded. For the linear terms use $PN_h=P(N_h-N)=O(h)$ on the cutoff support, $df=O(\sqrt\rho\,h)$ and $f=O(\sqrt\rho\,h^2)$. Its Lipschitz bound is $C_1/h$. For example differentiating $P N_h\otimes df$ costs $O(h)$ before division by $h^2$, and differentiating $fDN_h$ also costs $O(h)$. The product of the two first derivatives in (4) has the same property. The bounds also hold separately for the linear, square and bilinear parts of (4) when expanded in the two label weights.

## Mean and centered remainder

At each surface point the expectation of the linear terms is zero. Up to a uniform $O(\rho h)$ tensor on tangents the expected quadratic term is the expectation of $h^{-2}df^2$, using $|N_h|^2=1+O(h)$. Independence, the two elementary second moments of the four phases and $\sum_k\chi_k^2=1$ give exactly
$$
       \mathbb E[h^{-2}df^2]
         =\rho Q_t+\rho h^2\sum_{i,k}c_i^2\,d(b_i\chi_k)^2 .
$$
In this formula use the transported cutoffs for transported copies. The cross expectation of distinct copies in the same orbit is zero pointwise by their disjoint supports. Combining two labels does not change the expectation. The last term has norm at most $C\rho(h^2+D^{-2})$. First fix $D$ large and then take $h$ small so the combined error is at most $\epsilon$. This gives $B_t$ on the surface.

Use the [short-line selection lemma](./R940-short-line-cancellation-on-a-whole-movie-at-one-fixed-ratio-of-scales.md) for every component of the centered linear and quadratic parts of (4) for one label, and for every component of the bilinear term for two labels. These are the basic fields **before** introducing the time interpolation factors $a,b$. At fixed $h$ the coefficients, including $c_i(t)$, are uniformly continuous in time for the given motion. Local dependence is only through cutoff supports within distance $C Dh$ of a mirror transform of the test point. All bounds just proved are independent of the fineness of the time partition. Choose the tolerance of that lemma smaller by a fixed factor to cover the finite sum and the matrix norm. It allows selection of all the vertex labels at once. After interpolation, $E_t=G-\mathbb E G$ now satisfies (3). In (2) only its restriction to tangent vectors is used, since (4) projects on both sides. Orthogonal symmetries are exact under the cutoff, smoothing and transport rules.

This realizes short-line cancellation with a bounded Hessian. The passage from (3) to a strict pointwise metric improvement still needs a further spatial displacement, especially for tensors with nonzero off-diagonal parts.
