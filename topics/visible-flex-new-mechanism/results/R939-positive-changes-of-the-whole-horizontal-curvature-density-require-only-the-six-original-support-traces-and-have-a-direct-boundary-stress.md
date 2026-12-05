# Positive curvature-density changes of every horizontal section and their physical energy derivative

Consider a real height section with positive radius of curvature $\rho=h+h_{\varphi\varphi}$ in its horizontal normal angle $\varphi$. Assume $h$ is $\pi$-periodic, so horizontal half-turn symmetry holds. Separate vertical mirrors are unnecessary. Let $K(s)=|\sin s|/4$ and take all integrals over a full period $[0,2\pi]$ with ordinary angular measure. In distributions $(1+\partial_s^2)K=(\delta_0+\delta_\pi)/2$. Consequently, convolution with $K$ is the unique inverse of $1+\partial_\varphi^2$ on $\pi$-periodic distributions. The discarded translations have first angular frequency.

Given a real $\pi$-periodic angular function $f$ of class $C^2$, define
$$
 V_f(z,\theta)=\int K(\theta-\varphi) f(\varphi)\rho(z,\varphi)\,d\varphi.
$$
For a finite set of such functions and smooth compact height functions $b_j$, set
$$
 h_{\rm new}=h+\sum_j b_j(z)V_{f_j},\qquad
 \rho_{\rm new}=\rho\,\left(1+\sum_j b_j(z)f_j(\varphi)\right). \tag{1}
$$
If the factor in parentheses has a positive lower bound, every new physical horizontal section is strictly convex. Since $K$ is nonnegative and $\rho_{\rm new}>0$, $h_{\rm new}>0$ on the whole circle. Where all the height functions vanish on an open neighborhood, the true donor is preserved with all available traces. Centered sine modes allow changes of shape with no vertical reflection axes. A sufficient global positivity test for spline coefficients $b_j(z)=\sum_k B_k(z)c_{kj}$ in one nonnegative partition is $\max_k\sum_j |c_{kj}|\|f_j\|_\infty<1$.

## Six physical traces using height derivatives only through order two

Two angular integrations by parts give
$$
 V_f=f(\theta)h(z,\theta)+\int h(z,\varphi)
 \big[-2K'(\theta-\varphi) f'(\varphi)+K(\theta-\varphi)f''(\varphi)\big]\,d\varphi, \tag{2}
$$
$$
 \partial_\theta V_f=f(\theta)h_\varphi(z,\theta)-f'(\theta)h(z,\theta)
 +\int h(z,\varphi)
 \big[2K(\theta-\varphi)f'(\varphi)+K'(\theta-\varphi)f''(\varphi)\big]\,d\varphi. \tag{3}
$$
Formula (3) follows from $K''=(\delta_0+\delta_\pi)/2-K$. Both identities use periodic boundary terms and the same physical height. The principal value convention is unnecessary; $K'$ has bounded, piecewise smooth representatives. Formula (2) with $h_z$ and $h_{zz}$ gives the two pure height derivatives. Formula (3) with $h_z,h_{z\varphi}$ gives the mixed derivative. Together with (1) these recover the six complete traces $(h,h_z,h_{zz},h_\varphi,h_{z\varphi},\rho)$ by products with $b_j$ and its first two derivatives. In particular no assumed pointwise value for $\rho_{zz}$ is used. The identities continue to hold for $C^2$ support by mollification on compact subintervals. A coarse Fourier truncation or quadrature is a numerical realization, and its resulting error must be measured before using (1) as a certificate for that realization.

The same argument includes a compact constant mode and other harmonic modes. If preserving the horizontal perimeter is desired, replace $f$ by $f-m_f(z)$, where $m_f=\int f\rho/\int\rho$. Here $\int f\rho=\int(f+f'')h$ and $\int\rho=\int h$, so even the first two derivatives of this scalar correction use only the original height derivatives. This prescription gives exact preservation of every horizontal perimeter. It also applies after multiplying by a varying $b_j$.

## Registered shape derivative and direct boundary energies

Let $X_h=R e_\beta$ at fixed physical height $z$ and position angle $\beta$, and let $\varphi$ be the corresponding original normal angle. The support relation is $\beta=\varphi+\arctan(h_\varphi/h)$ and $R^2=h^2+h_\varphi^2$. For a support variation $V$ the true derivative at the *same* $(z,\beta)$ is $\delta R=RV/h$. If labels $x^i$ are fixed and $z,\beta$ are functions of the labels, then
$$
 \varphi_i={R^2\beta_i-(h h_{z\varphi}-h_\varphi h_z)z_i\over h\rho},\qquad
 s={V\over h},\quad
 s_i={(V_z-s h_z)z_i+(V_\varphi-s h_\varphi)\varphi_i\over h}.
$$
In Cartesian horizontal coordinates $\delta X_h=sX_h$ and $\delta X_{i,h}=sX_{i,h}+s_iX_h$. Compose with a genuine horizontal map $M(z)$ and any fixed increasing vertical coordinate. Then $\delta Y_{i,h}=M\,\delta X_{i,h}+M' z_i\,\delta X_h$, and the vertical variation is zero. These formulas apply to the five real height-dependent caps and bridges with their actual attached hard angular labels.

For a scalar harmonic potential with fixed boundary trace, the first variation of its Dirichlet energy is the contraction of the true metric variation with
$$
 \sqrt{\det I}\left(\tfrac12|\nabla p|_I^2 I^{-1}
          -(I^{-1}dp)(I^{-1}dp)^T\right).
$$
The optimized divergence-free dual uses the negative of the same expression with the stream covector $d\psi+c\,du$. Its constant period $c$ is part of the optimizing flux. Equations (1)–(3) thus give actual horizontal shapes for the normal and shear stresses of two independently posed annuli. Reparameterizing their interiors has no effect on the exact Dirichlet forms for the same fixed two boundary labels. A comparison of massless energies by itself supplies no area-density match. Finite geometry, both principal curvatures and the original pointwise tensor must be read on each resulting physical surface.
