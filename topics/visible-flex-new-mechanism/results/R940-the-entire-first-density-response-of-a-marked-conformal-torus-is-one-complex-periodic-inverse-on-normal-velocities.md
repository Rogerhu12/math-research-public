# A physical normal velocity and the entire marked density on a torus

Let a smooth marked immersion $X$ have metric $G=\rho H$ in periodic coordinates $z$, where $H$ is constant positive definite with determinant one. Write $H=LL^T$ and use the flat orthonormal coordinates $y=L^Tz$, with the resulting period lattice. Set $B_{ij}=N\cdot X_{ij}$, $S=L^{-1}B L^{-T}/\rho$, and $b=S_{11}-S_{22}+2iS_{12}$. All integrals below use uniform coordinate measure unless a weight is displayed.

The physical velocity is $hN+DX[u]$. Represent the tangential coordinate velocity by $w=(L^Tu)_1+i(L^Tu)_2$. Its two traceless metric equations in these coordinates reduce to

$$
(\partial_{y_1}+i\partial_{y_2})w=bh .
$$

Indeed the normal contribution to the metric is $-2hB$. In the two traceless equations of its Lie derivative, the advected spatial density contributes only a scalar. The diagonal difference and twice the off-diagonal component give the real and imaginary parts above. A periodic solution exists exactly when $\int bh=0$. Choosing zero mean fixes both translations. On the $k$th nonzero Fourier frequency the inverse $M$ multiplies by $1/[2\pi i((L^{-1}k)_1+i(L^{-1}k)_2)]$. A further real condition $\int \rho h\operatorname{tr}S=0$ preserves total area to first order.

For any such $h$ the complete change of log density in the fixed conformal chart is

$$
Dh=\operatorname{div}_y w+\nabla_y\log\rho\cdot w-h\operatorname{tr}S,
\qquad w=M(bh),
$$

where the two real components of $w$ enter the dot product and divergence. Thus all spatial frequencies of this first variation can be computed with one complex FFT solve per physical normal load. In the real uniform inner product the adjoint is

$$
D^*p=\operatorname{Re}\big[\overline b\,M^*(p\nabla_y\log\rho-\nabla_y p)\big]-p\operatorname{tr}S .
$$

Project onto the orthogonal complement of $\operatorname{Re}b,\operatorname{Im}b,\rho\operatorname{tr}S$ when the area and marked conformal class must be retained. Linear dependence of those three rows is allowed. Rotating the flat frame so the real unit covector is $e_1$ gives the order-zero symbol $-2 S(e_2,e_2)$, with $e_2$ perpendicular to that covector. This identifies the loss of normal control in asymptotic directions. An exact nonlinear inverse across such directions requires additional estimates.

For an approximately conformal sampled field, the very same proposed $u,h$ have the exact material identity $\delta\log\sqrt{\det G}=\partial_i u^i+u^i\partial_i\log\sqrt{\det G}-h\operatorname{tr}(G^{-1}B)$. The corresponding full Cartesian variation is $\delta X_j=h_jN+hN_j+(\partial_j u^i)X_i+u^iX_{ij}$. The implementation checks its complete metric trace and reports the original chart anisotropy. Nonlinear period, area, spectral and geometric acceptance require the actual changed immersion.

An independent elementary control uses the circular torus of radii $\sqrt2,1$ with $\tan(\theta/2)=(\sqrt2+1)\tan(\pi z_2)$ and longitude $2\pi z_1$. Its flat representative is $H=I$. Set $q=2\pi(2z_1+3z_2)$ and $h=\cos(q)/(S_{11}-S_{22})$. The zero-mean solution is $w=(2-3i)\sin(q)/(26\pi)$. On 255 offset parameter sites, central differences at spacing $2\times10^{-6}$ of the physical velocity gave a maximum log-density discrepancy below $1.61\times10^{-9}$ and a maximum normalized traceless discrepancy below $1.00\times10^{-9}$. This control checks the signs independently of the moving physical family's numerical Hodge map.

On the same surface with the sheared marked lattice $y=(z_1+z_2,z_2)$, an independent $13\times15$ direct DFT check gave $\langle Dh,p\rangle=-34.83332093664089$ and $\langle h,D^*p\rangle=-34.833320936640824$. The three input modes were $(1,2),(2,-1),(2,2)$ and the adjoint load contained the first two with phase shifts. The relative discrepancy was $1.84\times10^{-15}$.
