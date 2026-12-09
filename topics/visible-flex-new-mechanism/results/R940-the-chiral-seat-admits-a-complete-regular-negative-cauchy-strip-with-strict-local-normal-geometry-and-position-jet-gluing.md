# A complete negative Cauchy strip on the actual chiral waist

Let $\Gamma(u)$ be the full periodic arclength curve used by the [restored physical cap](R940-the-restored-chiral-cap-has-a-physical-nonharmonic-waist-trace-with-a-common-leading-intrinsic-curvature.md). Its length is $2\pi$. Its curvature is $C^2$ across the knots. At the chiral bump endpoints this follows since the angular perturbation vanishes to fourth order. At the two curvature transitions the value and its first two derivatives agree with the constant continuation. The exact flat cylinder extends to height $h=1/40$. Write $\rho=71/250$, let $e$ be the positive vertical axis, and use the outward plane normal $N_0$.

From the earlier complete 2,048-interval cylinder check, the full initial circumference satisfies
$$
\kappa\ge1/4,\qquad 1-\rho\kappa>0.11013385,\qquad
N_0\cdot\Gamma-\rho>0.21062788,\qquad
(1.42)^2-(|\Gamma|^2+h^2)>0.1768093.
$$
These inequalities concern the actual curve. All eight subsequent free position changes have zero waist trace and preserve them.

Choose $\lambda>0$. In the area-depth coordinate $z$ set $J^2=1+\lambda^2z^4/6$, $d=\lambda z$, $d\ell/dz=1/J$. The immersion starts at $\Gamma+he$ with unit axial tangent $e$ and prescribed tangent $\Gamma'$. Its intrinsic metric is exactly $d\ell^2+J^2du^2$. Use the [whole-waist development theorem](R940-a-curvature-mass-coordinate-develops-the-entire-nonconstant-waist-through-an-explicit-negative-area-law-shoulder.md), since $J_\ell=\lambda^2z^3/3<1/4$ in the range
$$
0\le z\le z_*=\tfrac1{10}\min(1,1/\lambda).
$$
The theorem handles the characteristic birth at the flat waist and closes the full angular frame and position. The resulting metric has $K=-\lambda^2z^2$ at every angle. The value of $\lambda$ can preserve the leading curvature trace already installed. If $a>0$ is the exact initial axial speed in the old $y=\cos t$ coordinate and $c$ is its selected fourth-order coefficient, take $\lambda=\sqrt{12c}/a^2$.

On this strip $d\le1/10$, $J_\ell\le1/3000$ and $M=J/\sqrt{(1/4)^2-J_\ell^2}<4.001$. The principal-curvature envelope from the same theorem gives $\kappa_+\le\kappa_{\max}<3.134$ and $|\kappa_-|\le d^2M<0.04001$. For explicit position and support bounds, write $U,V,N$ for the unit orbit tangent, inward meridian tangent and outward world normal. The signed second-form convention is immaterial in the estimates below. The mixed coefficient satisfies $|m|\le d$, the meridian coefficient satisfies $|n|\le Md^2$, and the frame equations give $|V_z|\le Md^2/J$ and $|N_z|\le(d+Md^2)/J$. Hence
$$
|N-N_0|\le z(d/2+4.001d^2/3)<0.00634,\qquad
|X-\Gamma-(h+\ell)e|\le4.001d^2z^2/12<0.000034 .
$$
Since $\ell\le z$, the exact initial squared-radius bound gives $|\Gamma+(h+\ell)e|^2<1.42^2-0.1768093+2hz+z^2$. Thus $2|X|<2.726$ and $N\cdot X-\rho>0.2019$ everywhere. The two local focal inequalities, the diameter test and positive inner support hold on the entire open strip. To deduce reach for the closed sphere the complementary caps and their joins also need those tests.

The cap can retain every previously attained physical point outside a smaller collar. Use coordinates $(u,y)$ separately at the upper and lower waist, set $z=ay$ near either seam, and let $Y(u,y)$ be the developed strip in these coordinates. At $y=0$ the position, axial first derivative, both pure second derivatives and mixed derivative agree with the old physical cap $F$. For the pure transverse derivative this uses $J_z(0)=0$, $n(0)=0$, the initial reference height $h+ay+O(y^5)$ and the fourth-order horizontal start. Both fields are $C^2$. For $D=Y-F$ the compact boundary and these common jets imply, uniformly on $0\le y\le2b$,
$$
\|D\|_\infty=o(b^2),\quad \|\nabla D\|_\infty=o(b),\quad
\|\nabla^2D\|_\infty=o(1).
$$
Indeed, apply the fundamental theorem of calculus on each transverse segment to the zeroth and first derivatives, using the uniform modulus of continuity of the second derivatives. Set $F_b=F+\chi(y/b)D$ where $\chi=1$ on $[0,1]$, $\chi=0$ on $[2,\infty)$, and $\chi$ is smooth with bounded derivatives. The product rule proves $\|F_b-F\|_{C^2}=o(1)$. The actual core contains the entire periodic circle at each depth $0\le y\le b$, with the exact single metric written above. Its metric glues to the original cylinder at $y=0$ in the given smooth material coordinate. For sufficiently small $b$ the previously used three coordinate shears are literally the identity in this core (their joint support ends at $t=\pi/2-0.007$). If the original full closed material field has strict point, focal and inner support reserves, those inequalities pass to all sufficiently small such surgeries. A finite sample of the original field does not supply this last hypothesis.

This resolves the full radial metric on an open collar of the actual two true circular seats. It leaves the entire complementary disk and its global material clock to be solved. To transplant an independently obtained positive-curvature cap of different shape while keeping the exact metric one needs a common terminal circle in space, the material correspondence, first and second derivatives in a common chart, and compatible intrinsic metrics across the seam. A cutoff joining two unrelated caps can preserve immersion while changing the metric in the transition region.
## Two resolutions on the complete repaired physical sphere

Run 48423399787, job 148730443141, used the same width and physical Cauchy inputs at both resolutions. The starting closed-cap member was SHA-256 `6d9910df141057e85d79ef06040f691229072abae6cba8e027fd9e455515a562` from run 48418788960. The angular and radial Cauchy resolutions were 1024 by 96 and 2048 by 160. At each resolution the source integrates the two curvature variables and moving frame on the whole physical material circle. It stores the value and two transverse derivatives of the displacement from the literal waist plus axial meridian. Periodic angular derivatives at the shared nodes and a tensor-product quintic Hermite interpolant then define a single position whose derivatives enter every metric and curvature price. The stored nodes are the reproducible mathematical interpolation data. True waist and reference functions are evaluated separately from the interpolated displacement.

The speed $a=0.6162833402638956$, $\lambda=0.6$, and $z_{\max}=0.09244250103958435$ are the numerical Cauchy parameters. Against the same exact strip form $d\ell^2+J^2du^2$, the maximum sampled full relative Gram error on the independent whole-strip sample decreased from $1.248946\,10^{-5}$ to $2.603021\,10^{-7}$. The fine angular second-derivative frame discrepancy was $0.00380207$. The largest difference between the grids in the six physical derivatives occurred in the second angular derivative and was $0.01305747$. The samples price the Hermite position and do not give a directed full-strip error estimate.

Three physical joins preserved the actual preceding exterior position. The selected field uses the entire developed strip on $0\le y\le0.075$, joins on $0.075\le y\le0.15$, and retains the preceding exterior beyond it. On its independent physical grid the scaled maximum curvature was $0.97460095$, support reserve $>0.01761673$, and centered diameter $<2.83651458$. On the original three-material-layer chart the complete Gram maximum was $0.15302562$, at $(t,u)\simeq(0.37494,3.18052)$, away from the new strip. The Cauchy array and complete exterior fields are together in artifact 16341584666, 16,370,505 bytes, ZIP SHA-256 `8360e39240698a6d8f74b62042b533383ab281107828f7ec45b82568ca49f1f8`. [Actual two-grid development and joined position](../scripts/r940_develop_a_whole_negative_periodic_cauchy_strip_on_the_repaired_nonharmonic_chiral_cap.py).

Separate jobs in the same run resumed only undeclared rectangles of the earlier corrected 171-position. They strictly closed 2,314,932 further rectangles after isolating a nonfinite waist-primitive error radius and enclosing the positive curvature reciprocal before taking its powers. The earlier 148,603 positive leaves persist. There remain 16,525,498 unresolved addresses in that older body. These interval certificates and the current new physical sphere have distinct world inputs.


### Material chart protected on the complete previous shoulder

Run `48424737499`, job `148735171050`, artifact `16342599702` with SHA-256 `01f6418e025f0705d502a34d7ce5c09fb70c66a26bb7511baf8014c7592d23f7` took three accepted registration steps on the position member `63ec1ad346fa6e698728ba3aca266441604c005b64d1c3ec1f2403fa9928c8a3`. The [whole-disk material source](../scripts/r940_protect_the_entire_developed_chiral_shoulder_in_a_global_material_clock_and_reduce_both_metric_eigenvalues.py) first conjugates the three older layers into the complementary disk and fixes the entire developed collar. It then selects three further layers with strict positive-Jacobian certificates from the exact knot coefficients. On the independent $127\times271$ grid the ordinary relative Gram peak falls from $.1624579435$ to $.1531689008$, with final spectrum $[.8643779655,1.1531689008]$ and RMS $.061670113$. This is the prior short-shoulder world; the long, modified waist and its complementary cap require their own material prices.
