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

## The actual normal fields on the selected time-local physical torus

Run 48157506916, job 147800786925 used the physical torus from run 48147317165. All 15 time stations have rank three for the computed two period variations and total area variation. The full-coordinate FFT response and its adjoint agree to relative $2.304\times10^{-14}$ in the worst of the 15 tests. The affine-normalized registered metric deviates from its exact conformal model by at most $5.011\times10^{-5}$ on these grids. The largest relative discrete integrated area derivative of a tested, projected velocity is $4.580\times10^{-6}$; the nonlinear physical return is required for the following step.

The two low-strain velocity projections use all three normalized Gram rates and the observed material speed. After removing six ambient rigid velocities, the retained projections on the observed nonrigid speed are $0.80$ and $0.94$ at every tested time. Their full Gram-rate norms range from 0.04854319 to 5.23454643 and from 0.05912910 to 6.26719413, respectively. Integrating the velocity differences in the registered canonical material defines a proposed world displacement. Subtracting half its total displacement also frees the initial shape. The complete artifact stores 15 spatial fields at each of 15 times, each on $41\times47$ sites with all three Cartesian components, and the corresponding source six-jets. Artifact 16214531906 is 14,002,889 bytes with SHA-256 `3980a0473012b04a2919019b7ab4986673b62d54ee3fff323a4563944d3475f7`; the unique trigger is `e5043a8d04eb981b43a05634b88423e59fddb4c5`. Finite normal derivatives, including a small one at one time, do not establish an isometric path.

## Physical derivatives of the same fields at limiting contact pairs

Run 48158530741, job 147804424374, measured 2,107 focal, ordered contact and initial-diameter inequalities at 15 physical times. It used all 15 spatial fields per time. On a separate $65\times73$ world grid the maximum parent ratios for curvature, signed balls and initial diameter were 0.99835209, 0.99799542 and 0.99926814. The contact search included every sampled point pair close enough to exceed the chosen ratio 0.94. Repeated or nearly repeated focal directions received additional bisector tests.

The smallest measured singular value of the independent return response for the two marked periods and area was 0.02537089. Applying each actual affine return derivative left a residual below $3.51\times10^{-16}$. Centered differences of the active physical constraints agreed with their directional derivatives to $6.66\times10^{-9}$. The archive contains the full rows, signed motion and Fourier derivatives, and the measured affine return coefficients. Artifact 16214842408 is 314,037 bytes with SHA-256 `203f7d058c04ec854423dc557a03989a28e44d412105f7f1304417f10ddf188d`, trigger `0bbf50694ffdd7d4b3b1c91be1bb51350dcafded`.

## Complete space-time normal fields and one common freely changing density

Run 48160683025, job 147812037236, uses all $15\cdot41\cdot47=28{,}905$ scalar normal unknowns and 1,927 shared log-density values. Subtracting each weighted time mean eliminates the common values from the linear least-squares system. Each projected physical variation preserves the two marked periods, area, selected focal directions, signed contacts and the initial-diameter constraints to first order. The endpoint variations also preserve the two signed material witnesses. The cotangents were compared to independent physical variations at all 15 times. The largest discrepancy was $2.58\times10^{-14}$, with ranks from 34 to 38. The complete operator and adjoint agree to $1.60\times10^{-14}$.

Both weighted solves reached their prescribed iteration limits, respectively 95 and 145. At maximum predicted physical displacement 0.035 the linearized maximum log-density ranges are 0.80450707 and 0.81139799 from 0.86327947. The projected linear constraint residuals are below $2.99\times10^{-15}$. The nonlinear shape trial separately measures both period and area returns, all three actual Gram components, contact geometry and both signed endpoint motions.

The complete world-jet cotangents are in source `2ff73910484688accd1ada7e8487151021c22298`, solver trigger `0f4767392cb0789a0dbbb761bbdcbe03127f7045`. Artifact 16214919491 has 1,331,712 bytes and SHA-256 `2ee966a59cde4a1013da50e2c1708248d027e52493fb9d0d1e9b0a6760460e4d`. The independent nonlinear audit uses trigger `b3f4e7b45d754e88f110c3082f657def2e9b7b47`.

## Measured nonlinear shape changes from the full fields

Run 48168188393, job 147838674684, tested both saved fields against their actual nonlinear period and area return, 40 endpoint characters with a shared translation, every sampled potentially limiting signed chord and the complete registered metric. On this layout the unchanged state has tensor error 0.40869456, focal ratio 0.99849278, ordered-ball ratio 0.99833522 and terminal character cost 0.0014423606.

At the second field's 1/128 step the sampled tensor error was 0.40852431, focal ratio 0.99892085 and ball ratio 0.99894983. The signed motion lower bounds remained 0.30232103 and 0.46540590 times the working diameter bound. All three tracked endpoint amplitude gaps decreased to 0.03049371, 0.00447996 and 0.02070264. The full common-translation cost rose to 0.0014484420. The first field's 1/128 step also reduced the tensor error, to 0.40850193, and had focal and ball ratios below 1. Its third amplitude gap increased. At 1/32 both fields exceeded the focal ratio 1.003. Their full steps gave metric errors 0.38844105 and 0.39007704 with focal ratios 4.40158 and 3.60621. No tested fraction improved both the full tensor and the full endpoint character bank while preserving the sampled geometry. Artifact 16221353054 contains every trial, 1,065,283 bytes with SHA-256 `1a60ff5732b68d030c2536ccc3c31030f2da2b49bc69166cbc4a399e1f2f536a`.


### Transferring the real rejected sites into the joint differential

The two dense normal fields supply two additional physical columns at each of the fifteen times. Starting from the stored 2,107 rows, run `48170515069` evaluated those two columns on the actual reference surface. Twenty groups of focal and chord witnesses from the previously rejected nonlinear trials contributed another 432 inequalities. At intermediate times the smooth temporal weights split each differential between the two adjacent time controls. The original Rayleigh covector and signed chord use the same material arguments in the reference and trial surfaces. The maximum directional-check differences recorded for the two new columns and the transported rows were $3.50\,10^{-9}$ and $4.32\,10^{-7}$, respectively.

These are finite differential measurements. Their source is `4ab6f35472569731e70b08f3faa88b64ca559a40`, with the transported-ray evaluator `36048d10810094b31642356c5d7b6c37428d17a9`. The configuration commit is `c58e932cf0858b0b989f16f5d895b91d537577ae`. Job `147846915730` produced artifact `16221909918`, 441,045 bytes, SHA-256 `ea70d690e8dbe1b9a652aa4dab7741d021ef8a07a9ae77fdddc13d187331dfba`.

The next physical solve starts from the canonical material labels of this surface. It simultaneously varies the 255 world coefficients and 390 material coefficients. Each time-slice material map composes two scalar circle changes, with one output coordinate updated at a time. Its two factors have globally positive coordinate derivatives whenever the summed absolute Fourier derivative coefficients in each factor are less than one. Convex time interpolation of the coefficients preserves the bound on the entire time interval. The complete nonlinear price recomputes both marked endpoint configurations using the actual composite map. Input `be800e7a153ae6fe3ee94b135611e528b3564da0` also retains the actual shared translation of forty harmonic characters. The chart and world variables enter the same tensor inequalities.

### One physical and material step on the same corrected torus

Run `48172670693`, job `147854435748`, used 255 physical and 390 material variables, 1,927 pointwise shared target tensors, and 6,072 inequalities after spectral exchange. The sixth exchange still had 545 violating site/sign pairs in the unrestricted linear model, with largest residual $.09696$. The LP therefore supplied a trial direction. The nonlinear spectra below were recomputed directly. Both signed endpoint witnesses were recomputed on the actual composed material labels. Their improved parent values were $.30324916$ and $.46555060$ times $D_{\rm cap}=2.63586703818$. The strongest of the two finite-difference checks of the material differential at each of the three tested phases differed by at most $8.4\,10^{-10}$ in the stated relative normalization. The physical controls include the real initial shape.

On 52 times and 2,279 independent material sites, the one-sixteenth step reduced the unrestricted pointwise common-tensor upper bound from $.408305085$ to $.406249854$. The original lower bound on that same table was $.408301752$. On 6,525 physical sites the normalized focal maximum and ordered-ball statistic were $.999377801$ and $.998458730$. The sampled initial and terminal diameters were $2.63269447$ and $2.82689995$. The two signed witness bounds were $.30304562$ and $.46611432$ times $D_{\rm cap}$. Each of the three tracked intrinsic harmonic magnitude differences decreased. The nonlinear period and area return at its work points closed within $9.89\,10^{-12}$.

The forty-character endpoint objective uses a single translation for all forty complex characters. It changed from $.00144236062405$ to $.00144243349262$. This increase rejects the simultaneous one-sixteenth step under the full intrinsic test. One eighth already exceeded the focal budget, at $1.00076597$. The unit step reduced the endpoint character objective to $.00140909285$ while its focal statistic rose to $1.12080637$ and the smaller marked witness fell to $.29958137 D_{\rm cap}$. All eight tested configurations and their spatial tensors are retained in artifact `16223682081`, 1,693,625 bytes, SHA-256 `a05a17ba348fcc44b06776f0d54908c9e1dcb55b94cacdde7b042b7f50daf945`. The source and exact inputs are pinned in `be800e7a153ae6fe3ee94b135611e528b3564da0`.

The small loss on the one-sixteenth step gives a measured endpoint target for a physically different correction. Input `7a678b143c842d91fae7740312ddd8e8608c81ac` differentiates the endpoint modes after the actual nonlinear period and area return, varies two compactly supported endpoint shape fields, and prices the same material map and both endpoint witnesses. It restores the stored one-sixteenth coefficients and uses their original true positions; it does not repeat the 645-variable optimization.


### A compact endpoint correction passes the simultaneous finite tests

Run `48174647670` restored the one-sixteenth step above, then remeasured all 17 physical endpoint response columns at each end on the independent $77\times89$ harmonic grid. Each finite difference includes the nonlinear return of the two periods and the area. The two endpoint coefficients enter the whole surface with weights $(1-(t/.14)^2)_+^3$ and $(1-((1-t)/.14)^2)_+^3$. Thus every physical section strictly between the two supports remains the stored one-sixteenth section.

The selected new coefficient supremum was $4.457\,10^{-7}$. At 93 times, the carried common tensor on the original 2,279 sites had error $.406251919$. The new 1,147 independent sites gave a lower and upper interval $[.407513692,.407517029]$ for the best common tensor on that finite table. Both upper errors are below the original same-family 52-time lower witness $.408301752$. The forty endpoint characters, with their single shared translation, cost $.001442216389$ versus $.001442360624$ in the parent before the joint physical and material step. All three tracked magnitude differences decreased to $.03053787,.00430266,.02070668$. The two actual signed witnesses were $.30304553,.46611419$ times $D_{\rm cap}$. At 6,525 sampled physical sites the largest normalized focal and ordered-ball numbers were $.999373342,.998458868$. The sampled initial diameter was $.998797159D_{\rm cap}$. The work invariant return had residual below $9.89\,10^{-12}$. Independent harmonic quadrature gave entrywise ranges up to $3.79\,10^{-7}$ in the normalized period matrix and an absolute area range $2.20\,10^{-6}$.

This gives a new physical and material input that passes all these finite tests at once. The uniform geometry of the changed family, one smooth spatial target on its entire material domain, and an isometry refinement to $10^{-6}$ remain open. The source is `36858805d3dc79af1f72d4b60108f8be8bc03639`, configuration `7a678b143c842d91fae7740312ddd8e8608c81ac`, job `147861324325`, artifact `16224036867`, 181,996 bytes, SHA-256 `650e8a289f756362b989062d053d415079826c465d25620c2a8225e3ea232f4d`.
