# A noncongruent motion of the entire marked rolled collar at one exact fixed metric

Start with the R419 rolled Euclidean annulus $1\le r\le r_0=51/50$. The four R427 material height functions are attached along its unit normal. There is a one-parameter family of these **whole annuli** for which every marked and unmarked point has its exact initial first form, the entry circle remains everywhere noncharacteristic, and two distinguishable marked centers change their spatial distance. The fixed metric on the marked disks is defined by their actual initial normal graphs. This changes the planar-mark prescription; all other unmarked collar points retain exactly the Euclidean polar metric. Outside the collar this definition can be glued to the unchanged R395 or fitted e72 complete target, since the mark functions vanish identically near each radial seam. An isometric closing surface over the remaining waist is still required.

## Passing once through a protected material sector

Write $T=\cos\ell\,e_\theta(\xi)+\sin\ell\,e_z$, $w=(\cos^2\ell+\ell'^2)^{1/2}$ and $k=(2\pi)^{-1}\int w$. Let $u'=w/k$, $\gamma_u=r_0 T$, $N=T_\xi/w$, $B=T\times N$, $e=(-N+\lambda B)/k$, $n=e\times T$, $\lambda=\sqrt{k^2-1}$. In the material polar plane and in space use the same ruling coordinates
$$
q=r_0e_r(u)+v(e_r(u)-\beta e_\theta(u)),\qquad
X=\gamma(u)+v(e(u)-\beta T(u)),
$$
where $\beta=(e_u\cdot n)/(T_u\cdot n)$. Directly $T_u=-e+\lambda n$, $e_u=T+\lambda\beta n$. The derivative of $e-\beta T$ is therefore $\beta e+(1-\beta')T$, with the normal component canceled. Comparison in the two orthonormal frames gives the same first form at all radii throughout the developed collar.

Use the baseline $\ell_0=\sin(3\xi)/64$. Perturb it in $I=(1/5,41/50)$ and, with the opposite sign, in $I+\pi$. Then $T(\xi+\pi)=-T(\xi)$ and $w$ is $\pi$-periodic, so $\gamma$ closes exactly. Impose the one scalar equation $\int_I w=\int_I w_0$. Both the full $k$ and every material-label map outside the two intervals remain identical to the initial map. At the unperturbed finite annulus the material chart has a strictly positive discriminant and Jacobian; the R419/R427 regular compact annulus therefore persists for sufficiently small perturbations in the displayed smooth family. The normal curvature along the entry is exactly $\lambda/r_0$ and is independent of phase.

For the four mark disks, the baseline bound $|\beta|<4.1$ follows from the R419 $k,\lambda$ and $|(\cos^2\ell+2\ell'^2)\sin\ell-9\ell\cos\ell|<8.01/64$. The ruling formula gives $|v|<.016$ for $1.007\le r\le1.013$ and thus $|\arg(r_0+v-i v\beta)|<.066$. The maximum azimuthal width of a mark is less than .0031 and $|u-\xi|<.013$ follows by integrating $|w/k-1|<.002$. All four disks therefore lie on rulings at positive distance from the moving intervals. The foot-to-label map, $T,e,n$ and their material derivatives agree on the full protected neighborhoods for all small parameters. The spatial positions there differ only by one constant translation per neighborhood. Adding each original normal height with its original material argument preserves its entire initial marked first form exactly, even though the translations of different neighborhoods vary.

## A nonzero rigid-motion invariant

Let $D=e_\theta(\pi/3)$, the direction of the actual initial chord from the upper mark at 0 to the upper mark at $2\pi/3$. Baseline threefold symmetry makes the two heights equal and their horizontal radii positive and equal. With $d=\ell_0'$, define the analytic functions
$$
a=w_\ell-(d/w)',\qquad
b=D\cdot\big(wT_\ell+aT-(d/w)T_\xi\big).
$$
These are the first-variation densities of the spherical length and of $D\cdot\int_I wT$, by integration by parts for compactly supported variations. Take $\chi=[4z(1-z)]^6$ on $I$, zero outside, $z=(\xi-1/5)/(41/50-1/5)$. Write $\langle f,g\rangle=\int_I\chi fg$. We have $a(\pi/6)\ne0$, while $a(0)=0$ and $b(0)=3D\cdot e_r(0)/(64w(0))\ne0$. Analyticity of the unperturbed functions on the whole angular circle proves that $a,b$ are linearly independent on $I$. In particular $\langle a,a\rangle>0$.

Set $p=\chi[b-a\langle a,b\rangle/\langle a,a\rangle]$, $q=\chi a$ and $\ell=\ell_0+t p+s(t)q$ on $I$ with the stated antipodal extension. The implicit-function theorem gives a unique small $s(t)$ preserving length, with $s(0)=s'(0)=0$. The perturbed chord includes exactly one moving interval. Its length derivative is
$$
\frac{r_0}{k}\left(\langle b,b\rangle-\frac{\langle a,b\rangle^2}{\langle a,a\rangle}\right)>0 .
$$
For all sufficiently small $t>0$ this chord changes. Its endpoints are identified by their two distinct material-center Hölder exponents, which persist under translation and distinguish them in the unlabelled embedded image. The latter conclusion extends to any closed continuation whose remaining seams retain at least Lipschitz second derivatives and do not introduce matching singular centers. This gives a strict noncongruence witness. The macroscopic material displacement and the complete normal tube still depend on the continuation.

## Actual finite-parameter check

`3f95_strong_waist_moving_rolled_cuff_equal_length.cjs` at `fd9bb11e16bee4e1a62c41285e21d9b8da9dc5ef` evaluates both constrained variations, solves the genuine scalar compensating root and compares the integrated world positions. An independent re-evaluation at 1024 and 2048 Simpson intervals agreed on the four chord changes to $1.87\,10^{-21}$ or better. The numerical first derivative is $2.11688438\,10^{-5}$. At $t=.005$ the compensating coefficient is $-8.3606366750\,10^{-6}$ and the measured chord change is $1.0872939065\,10^{-7}$. The measured bare collar has ruling discriminant above .24669, ruling Jacobian above .35348 and absolute principal curvature below 1.604 at the sampled angles and radial extremes. The strict small-parameter conclusions use the analytic argument above. These sampled finite-parameter figures give no all-domain geometry or 5% motion bound for an entire waist. The compact cutoff has finite smoothness, so a global analytic Cauchy theorem across all its faces would need additional hypotheses.
