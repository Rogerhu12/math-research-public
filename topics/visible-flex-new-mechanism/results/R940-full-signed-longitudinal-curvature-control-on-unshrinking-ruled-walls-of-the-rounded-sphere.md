# Signed longitudinal curvature control on fixed-width ruled walls

**Proved.** Both moving walls of the [single-bridge rounded sphere](R940-one-live-middle-bridge-and-all-hard-chords-on-a-rounded-U-with-an-active-low-curvature-tail.md) can carry one strictly negative metric on the complete active intervals at transverse arclengths
$$
                           -.095\le v\le .095 .
$$
The width and the metric can be fixed before choosing the number and spacing of independently controlled material stations. The additional freedom is the **signed longitudinal curvature**, including changes of sign through zero. It complements the [mixed-curvature construction](R940-full-mixed-curvature-windows-on-both-complete-moving-walls-of-a-single-thick-closed-sphere.md) whose strip width could depend on the data. The two constructions prescribe different first forms.

More precisely there is a constant $\mu>0$ and a common material part with the following properties.

* On both arms use $I_o=[1.21,10.7919-1.21]$, $I_i=[1.21,6.7557-1.21]$ for the active outer and inner intervals in the material parallel arclength $x$. Each of these four rectangles has
$$
       g=(1+\mu^2v^2)dx^2+dv^2,\qquad
       K=-\mu^2/(1+\mu^2v^2)^2.
$$
The $v$-lines are actual straight segments. The $x$-curve at $v=0$ is a geodesic. The rectangles alone have common area greater than $4.82$.
* Select any finite set of distinct labels $x$ on the four centerlines. For any compact subinterval of
$$
                           -1+\mu^2<p<1-\mu^2                         \tag{1}
$$
there is one continuous family realizing all the specified signed normal curvatures $p$ independently at these labels for every setting of the arm clocks. Every other individual label can also sweep the same subinterval. At a controlled label one sets the full second form along the whole straight segment, by the explicit formula below. The interval (1) is sharp for these ruled placements with strict unit curvature margin.
* More generally, arbitrary sufficiently small changes of the entire continuous function $p$ on the active intervals can be made simultaneously, with no derivative loss in the size condition. The changes extend through a short additional collar. Smooth data permit smooth realizations. The size here may depend on the fixed preparation.
* The exact material part still contains the complete terminal caps and nonrigid middle annulus and has four complementary disks. There are genuine closed placements with constant material area form, volume and integrated signed mean curvature satisfying
$$
   D_0<9.98,\qquad\inf\operatorname{reach}>1,\qquad
           \delta_{\rm mat}>3.023,\qquad\delta_{\rm E}>1.08 .
$$
For any prescribed $\epsilon>0$ one can choose the fixed preparation so that the final hard labels obey $|X_t(i)-X_t(j)|\le(1+\epsilon)d_{G_0}(i,j)$ uniformly. The common metric on the four complementary disks remains open.

The entire construction below applies for arbitrarily small positive $\mu$ after the preparation of the end controls. It gives actual families at fixed $\mu$. Increasing a frequency used to prescribe finite values of $p$ does not shrink the exact rectangles.

## 1. The ruled metric and the local price

Use one of the four longitudinal intervals, with constant vertical transverse direction $D_*$ on the original wall. Write $C$ for the new centerline and $T,D,N$ for its orthonormal frame, with initial $N$ pointing toward the planar center of curvature. Integrate
$$
 C'=T,\qquad T'=pN,\qquad D'=\beta N,\qquad N'=-pT-\beta D.           \tag{2}
$$
Here $\beta(x)$ is fixed across all placements once chosen, and $p(x)$ can vary. Set
$$
                 X(x,v)=C(x)+v D(x),\qquad J=\sqrt{1+v^2\beta^2}.
$$
Then $X_x=T+v\beta N$, $X_v=D$, the metric is $J^2dx^2+dv^2$ and the unit normal can be chosen as $(N-v\beta T)/J$. In the unit $x,v$ directions the second form is
$$
       S=\begin{pmatrix}p/J+v\beta'/J^3&\beta/J^2\\
                         \beta/J^2&0\end{pmatrix}.                    \tag{3}
$$
These formulas hold even at zeros of $p$. On a region of constant $\beta=\mu$ both $I_2\pm S$ are positive definite precisely when $|p|/J<1-\mu^2/J^4$. The most restrictive value is at $v=0$, giving (1). Most importantly, even the Cartesian second derivatives require only $p$ itself, since
$$
      X_{xx}=pN+v(\beta'N-\beta pT-\beta^2 D),\quad
                X_{xv}=\beta N,\quad X_{vv}=0 .                      \tag{4}
$$
The same constant-torsion ruled metric appears locally in the [periodic ruled band](R939-a-periodic-ruled-band-has-large-unmarked-diameter-motion-and-an-obstruction-to-every-thick-closed-completion.md). We will close the **actual end poses** relative to the thick rounded sphere while keeping $\beta$ fixed.

Use the two short constant low-curvature leads of Section 1 of the [mixed-curvature result](R940-full-mixed-curvature-windows-on-both-complete-moving-walls-of-a-single-thick-closed-sphere.md), before its changes of the wall. Choose them and the small reference smoothings with strict room in all the geometric bounds and the hard-chord test there. The working interval $J_x$ extends on each side of $I_o$ or $I_i$ into fixed windows of constant planar curvature, exactly the same through all clocks up to rigid motion. The reference parallel curvature $p_*(x,q)$ is between $.038$ and $.9625$ throughout $J_x$, where $q$ denotes the two arm clocks. The old vertical chart extends through $|v|\le .098$ by choosing the smoothing of the section to shorten its straight portion by less than $.001$. This part of each arm is away from the central bridge, terminal joins and interior integral controls. Throughout the proof the old area registration can be performed after the new insertions. Thus we work in the original geometric labels on the extra vertical neighborhood.

## 2. A stationary segment where changing only $p$ controls all six pose coordinates

The planar reference alone would give just a three-dimensional pose derivative from $p$. The following preparation takes place strictly inside the first constant low lead of $J_x$, leaving extra open room on either side. Write $p_0$ for its constant nonzero curvature. All choices in this preparation can be repeated in the same material coordinates at every clock.

First use $p=p_0$ and two short pulses $\beta=\lambda(b_1+b_2)$ with separated supports, leaving three open subintervals before, between and after the pulses. The three constant values of $D$ there are linearly independent for all sufficiently small $\lambda\ne0$. Indeed their consecutive differences have first-order coefficients
$$
                    \int b_1 N_*\,dx,\qquad \int b_2 N_*\,dx .
$$
Choose narrow bumps of integral one at points with nonparallel old normals $N_*$. These integrals are independent in the horizontal plane and the original $D_*$ is vertical. The determinant has nonzero coefficient at order $\lambda^2$. Reserve a further disjoint open segment after all three windows to restore the old endpoint pose.

On this further segment the derivative with respect to changes in $p,\beta$ has rank six at the planar reference. For completeness, an infinitesimal point change in either coefficient of (2) produces at the exit a rigid rotation about the line through $C(x)$ in direction $D(x)$ or $T(x)$ respectively, up to sign. This follows by changing the frame at the insertion point and propagating the rest of (2), which is equivariant under a rigid placement. A smooth variation gives the integral of these infinitesimal rigid motions by variation of constants. Three points on the reference circular arc give three independent rotations about the parallel $D_*$ lines, spanning vertical angular velocity and horizontal translations. The three tangent lines have independent planar line coordinates because three distinct tangents to a circle cannot be concurrent or all parallel. They give both horizontal angular velocities and vertical translation. Smooth narrow bumps retain full rank. The implicit function theorem therefore restores the old outgoing position and frame with changes of order $O(\lambda)$ in these six controls. The resulting prepared segment agrees with the original curve and frame before and after it. Its three earlier windows are unchanged.

Fix a sufficiently small nonzero $\lambda$ now, and **freeze the prepared $\beta$**. The derivative with respect to $p$ alone on the three windows is onto the six-dimensional space of rigid velocities. In a window with constant $D_j$ we have a circular arc of curvature $p_0$ perpendicular to $D_j$. Three distinct points of this arc are noncollinear. Their infinitesimal rotations about the respective lines parallel to $D_j$ span the translations in $D_j^\perp$ and give angular projection along $D_j$. Two of the three distinct planes of translations already span all translations. The angular projections span all rotations by linear independence of the three $D_j$. Thus six of the nine point controls have independent images. Choose six fixed narrow smooth bumps of $p$ at the corresponding points. This rank calculation includes the moment arms of the rotation axes. It is valid however short the chosen fixed windows are. The inverse bound can become large for small $\lambda$ or short arcs, and we fix both before any later smallness choices.

## 3. Installing a constant $\beta$ and preserving both ends

Beyond the prepared segment choose a smooth cutoff equal to one on an open neighborhood of the whole active interval $I$ with compact support before the far endpoint of $J_x$. Add $\mu$ times this cutoff to the frozen $\beta$ and fix the resulting function. The two supports are disjoint. Choose $\mu>0$ sufficiently small after the six-bump inverse bound in Section 2. We may also require $\mu<.02$.

Use the reference $p_*$ on the active interval and the prepared entries on the short control segment. For every clock, inserting the additional $\beta$ makes an $O(\mu)$ error in the exit pose, uniformly by (2). The six $p$ controls from Section 2 can compensate it exactly. One can equivalently solve for the required incoming pose of the downstream segment by integrating backwards from the prescribed end. The derivative for the six controls is then that of the same fixed prepared segment up to a rigid motion. This avoids any requirement on the later lever arms. The solution depends smoothly on the clocks. It restores the original position and full frame on an open terminal interval since the coefficients there are unchanged. Denote the resulting curvature by $p_b(x,q)$, still equal to $p_*(x,q)$ on a neighborhood of $I$.

The same inverse immediately allows any sufficiently small $C^0$ changes of $p_b$ over the entire active interval. Extend a continuous change by its endpoint values followed by fixed cutoffs inside the slightly larger neighborhood. For smooth data, use a smooth extension with at most twice the supremum size, for example by continuing in short endpoint charts and cutting off before the bound is exceeded. For smooth data on a compact parameter set one may choose those charts and cutoffs uniformly for a common positive size bound. The map from the coefficients in sup norm to the required incoming pose is continuous and smooth by the integral equations for (2). It has no dependence on spatial derivative norms. Use the same six controls with fixed $\beta$.

For this first installation the new ruled chart can be made as close as desired to the original in $C^2$ on $|v|\le .098$. This follows from (4) by first decreasing $\lambda$ with fixed smooth pulse shapes, then choosing $\mu$ small after $\lambda$, then taking the optional changes of $p_b$ sufficiently small. Use a transverse cutoff equal to one through $|v|\le .097$, zero before $.098$, to replace the original chart. The two longitudinal ends already agree exactly. Thus all strict normal and geometric margins persist. The exact metric on $|v|\le .097$ is now fixed regardless of $p$. It agrees with the former wall metric on both end collars. In particular this fixes the metric of a connected exact region extending around the caps and across the middle, with $\beta=\mu$ through all of $I_o,I_i$.

## 4. The signed window on the complete width

Use the fixed baseline $p_b$ from Section 3 without its optional changes. Take
$$
                           .99<L<1-\mu^2
$$
large enough to contain the desired compact subinterval in $[-L,L]$. Work on the neighborhood where $\beta=\mu$ and $p_b=p_*$. Use a smooth nonnegative partition with sum one on $I$, sum at most one elsewhere and support strictly inside that neighborhood. Put a summand $\chi_j$ equal to one at each selected label of the finite set with the other summands zero there, and add another summand for the rest. There is no lower bound needed on the spacing of the selected labels.

Choose a smooth $2\pi$-periodic function $H$ of mean zero with $H(0)=1$ and $-.01\le H\le1$. For instance start with a nonnegative bump through 1 of mean below $.009$, subtract its mean and renormalize. For each summand allow parameters $r_j\in[-L,L]$, $0\le a_j\le1$ and $\phi_j$ on the circle. Change the curvature first to
$$
        p_n=p_b+\sum_j \chi_j a_j (r_j-p_b)H(nx+\phi_j).             \tag{5}
$$
On the support, each separate change interpolates between $p_b$ and $r_j$ where $H\ge0$. At negative values of $H$ it stays within $.02$ of $p_b$ and hence strictly inside $[-.99,.99]$. The sum is a convex combination of these possibilities and $p_b$. Thus $|p_n|\le L$ there. At any prescribed point $x_j$ we may use $a_j=1$, $\phi_j=-nx_j$ to give exactly $p_n(x_j)=r_j$, independently for all selected points. At an arbitrary other point $x$ use a common $r_j$, $a_j=1$ and $\phi_j=-nx$ to attain that value. Formula (3) gives the resulting second form over the entire straight segment at that label.

The primitives of $p_n-p_b$ are uniformly $O(1/n)$ by integration by parts for the zero-mean function, with constants depending on the fixed partition. The position and frames of the changed segment are $O(1/n)$ from the baseline uniformly over the controls. To see this, integrate the changes of coefficients against the current frame by parts, whose derivative is bounded independently of $n$ by (2). The remaining integral inequality for the change of frame gives the bound on the whole interval. Restore the exit exactly by the same six controls in the prepared segment, changing them by $O(1/n)$. Choose $n$ sufficiently large just once for the full control family. None of these corrections changes (5) on $I$.

Now replace the baseline chart of Section 3 by the controlled chart through $|v|\le .0955$, using a fixed smooth cutoff to return to the baseline before $.0965$. All of this operation takes place in the **fixed-width** interval of genuine rulings in the baseline. Both charts have the same metric there. By (2) and (4) the first jets differ by $O(1/n)$ uniformly, including the position changes of the end controls. On the full changed part with $\beta=\mu$, (3) and $|p_n|\le L$ bound both principal curvatures strictly within the unit interval with uniform margin for fixed $L$. Elsewhere the changes of $p$ are zero or $O(1/n)$. In the transition, terms obtained by differentiating the cutoff cost $O(1/n)$ in the second derivatives. The two normals differ by $O(1/n)$ and second derivatives are uniformly bounded. Thus the transition second form is a convex combination up to $O(1/n)$ in the common metric. The strict curvature bounds hold on the entire closed family. This argument leaves the material width $.19$ untouched even as $L$ approaches the algebraic bound, with $n$ chosen after $L$. The area lower bound follows already from
$$
      2\cdot .19\,[(10.7919-2.42)+(6.7557-2.42)]>4.82 .
$$

## 5. Closing the physical and integral checks

All controls are disjoint across the four passages. Sections 2 and 3 make the baseline as close as desired in $C^2$ to the original smooth carrier, and Section 4 approaches this fixed baseline uniformly in $C^1$ with a fixed strict curvature bound for the chosen $L$. For the latter step use the local graph and off-diagonal comparison of Section 5 of the [mixed-curvature proof](R940-full-mixed-curvature-windows-on-both-complete-moving-walls-of-a-single-thick-closed-sphere.md). In more detail, a shortest local arc of length $s$ has normal displacement at most $\lambda s^2/2$ for a uniform $\lambda<1$, and chord at least $s(1-O(s^2))$. This gives the rolling inequalities at some radius greater than one for sufficiently short arcs. Graph sizes are uniform by closeness in first jets to the fixed compact reference family. At fixed separation the strict normal inequalities and injectivity persist from the baseline by compactness. This proves the true normal condition, including pairs on different arms and on opposite sides of a transition. The terminal and middle witnesses and their neighborhoods are unchanged. The strict displacement and initial diameter margins hold.

In each stage retain the exact region consisting of the walls through $|v|\le .095$, their continuation to the old complete terminal caps and the nonrigid middle annulus. Its area form is fixed in the parameters. Use the same three interior normal bumps per free disk as in the single-bridge construction to restore areas of the four disks, volume and integrated mean curvature. They can be fixed away from the modified charts. Their independent response matrices have rows given, up to nonzero factors and order, by $(1,2H_{\rm mean},K)$ at the selected bump centers, with two equal nonzero transverse curvatures but different longitudinal curvatures, and a different transverse curvature and zero longitudinal curvature at the top. Use the integrals of the local changes on each arm and each side of the equator for the two closed quantities. Adding them gives the corresponding full closed change.

Here the last replacement uses a fixed area so we justify smallness of the mean integral change. On fixed material charts the density of integrated mean curvature is linear in the second derivatives of the immersion with smooth coefficients in its first derivatives away from singular differentials. Replace these coefficients by the smooth baseline ones. This costs $O(1/n)$ by the first-jet bound and the uniform second-derivative bound. For the remaining integral of differences of second derivatives, integrate by parts once against the fixed smooth coefficients. The first derivatives of the difference are uniformly $O(1/n)$, including on the boundaries when a chart is split at the equator. Thus this last integral is also $O(1/n)$. The same compact charts and coefficient bounds work through all clocks. Area and volume already converge by first jets. For the first installation and the optional small $C^0$ changes of $p$ the integral errors tend to zero directly by (4). The implicit function theorem now gives small controls on the unchanged interior bumps in each stage. We may choose each error small after fixing its required margins.

There is a minor regularity detail for the optional merely continuous curvatures. Equations (2) and (4) give $C^2$ immersions with continuous dependence in that norm. In an affected transverse cutoff rectangle the area density $f(x,v)$ is $C^1$ in $x$ with arbitrarily many $v$ derivatives of the same regularity, by the explicit affine chart and smooth cutoff. Smooth this density by a relative coordinate change before applying ordinary area registration. Take the smooth baseline density $f_0$ there. The difference vanishes near all four edges because the ruled metric is fixed up to the lower edge of the cutoff, and both longitudinal ends are restored. Use as new density
$$
   f_1(x,v)=f_0(x,v)+\chi(x)\int [f(s,v)-f_0(s,v)]\,ds ,
$$
with a smooth unit-integral bump supported in the interior of the longitudinal interval. This is smooth in the spatial variables and positive for sufficiently small changes. It has the same total as $f$ on each horizontal slice. Equating the two cumulative integrals in $x$ from the left endpoint defines a $C^2$ change with $v$ fixed, identical near each boundary, pulling $f$ back to $f_1$. Indeed integration gains the one needed $x$ derivative. The density is already smooth elsewhere. This also proves continuous dependence for such perturbations.

Finally use relative area registration on each of the four disks, with the collars and all designated hard material fixed. Their areas have been restored and the discrepancy has compact support in their interiors. This preserves the geometric and metric assertions. For the hard-chord comparison reserve part of the chosen $\epsilon$ for each of the two wall insertions. Before the final area reparametrization, uniformly small first-jet changes bound every change in a chord vector by a small multiple of the former initial intrinsic distance, by integration along an initial minimizing path. The initial distance itself varies by a uniformly small relative factor. These comparisons apply to the fixed compact baseline also in Section 4, and the area reparametrizations fix the tested labels. Taking the choices in order proves the claimed comparison.

Taking all additional amplitudes zero includes the baseline arm motion. The finite point controls can be included in smooth paths of the same family. The fixed-width controlled material, complete caps and central bridge all have one common first form. The argument supplies no isometric extension across the four remaining disks.
