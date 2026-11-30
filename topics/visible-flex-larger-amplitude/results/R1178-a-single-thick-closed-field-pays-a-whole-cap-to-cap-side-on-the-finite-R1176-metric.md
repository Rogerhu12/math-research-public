# R1178. A single thick closed field pays a whole cap-to-cap side on the finite R1176 metric

This motion gives an isometry on a complete two-dimensional side extending from one moving cap rim to the other, on both entire caps, and on their genuine open overlaps. The *same closed field* has reach greater than $.93$, initial diameter less than $9.17$, a fixed open grip of diameter greater than $2$, terminal held distance greater than $2.01$, and positive distance modulo the full Euclidean group. The selected side is the complete straight transverse segment of the noncircular section at its negative $Y$ extreme, including the entire finite three-lobe waist. The former cap poses are released by computing the upper translation from the surface integration. The opposite material side still has relative Gram error greater than $.60$ at a specific mark.

## 1. Fixed data and the axial curve

Use the entire closed material level $S$ of R1176,
$$
 G(X)+J(Y)+M((|z|-2.90)_+)+p(z)=.98.
$$
Here $G=L((|X|-1.04)_+)$, $J=L((|Y|-.08)_+)$, $L''=Q(s/.01)$ for $s>0$, $L=L'=0$ at zero, $M(s)=L(s)-L(s-1)$, and $p$ is the fixed signed-curvature integral over the three lobes of widths $4(.25),4(.90),4(.25)$. Each of the four cells in one lobe has second derivative $\pm.15 Q(v/.01) Q((h-v)/.01)$ with successive signs $+,-,-,+$. Thus $\max p=.12015$, $\max|p'|=.1335$, $\max|p''|=.15$. Write $H=3.94$, and define
$$
 f(z)=.08+L^{-1}(.98-M((|z|-2.90)_+)-p(z)),\qquad |z|\le H .
$$
The two extreme curves on this interval have $Y=\pm f(z)$. For the entire transverse material region $|X|<1.04$ they are translated by $Xe_x$, with reference metric $dX^2+(1+f'^2)dz^2$. On the bending support $|z|\le2.88$ let $f_c=.08+L^{-1}(.98)$, so $1.48<f_c<1.49$ and
$$
 f_c-p(z)/1.31\le f(z)\le f_c,\qquad |f'|\le .1335/1.31 .
$$
These follow from $(J')^2\ge 2J-e^2$ on this support. The full metric is the one induced by the fixed inclusion of $S$, with nonzero mixed entries on general angular charts. The negative-curvature reserve $\int(-K)_+dA>1.83$ is fixed, as established on full horizontal normal circles in R1176.

Let $\Theta=.83t^2$, $k=\Theta\chi/5.70$ and $\phi(z)=\int_{-\infty}^z k$, with the even R1176 cutoff equal to one for $|z|\le2.82$, zero from $2.88$ onward, and two quintic transitions of width $.06$. In the vertical plane set $U=(\sin\phi,\cos\phi)$ and $E=(\cos\phi,-\sin\phi)$. Define a new axis by
$$
 \gamma(z)=ze_z\quad (z\le-2.88),\qquad
 \gamma'(z)=(1-f(z)k(z))U(z),\qquad
 B_t(X,Y,z)=X e_x+\gamma(z)+Y E(z).                                        \tag{1}
$$
Only the product $fk$ is used outside the interval defining $f$, and it is identically zero there. The upper axial direction is $U_\Theta$ while its translation is the actual integral (1). In particular no new rigid end translation is imposed after computing that integral. The material spatial columns are $e_x,E,A_YU$, where $A_Y=1-(f(z)+Y)k$. For the entire solid defined by $S$ we have $f(z)+Y\ge0$ wherever $k\ne0$, so $A_Y\le1$; it is positive everywhere and strictly smaller than one on an open volume at $t>0$. All normal-section estimates below use the actual derivative of (1), including the variable $f$.

On the lower-$Y$ side the derivative of (1) at $(X,-f(z),z)$ is $U-f'E$. Its exact length is $\sqrt{1+f'^2}$ and its dot product with the transverse derivative $e_x$ is zero. This is an exact *whole* side for the carrier. A rigid image of an end graph would still have a planar rim. The following modification moves both complete cap graphs nonrigidly and preserves the whole-side metric on this very field.

## 2. Full nonrigid cap data and the unrestricted true translation at the upper end

Let $\lambda=1+\eta t^2$ with a single sufficiently small fixed positive $\eta$. Use the increasing horizontal functions
$$
 x_\lambda'=\sqrt{1+(1-\lambda^2)G'^2},\qquad
 y_\lambda'=\sqrt{1+(1-\lambda^{-2})J'^2},\qquad
 x_\lambda(0)=y_\lambda(0)=0,
$$
on an interval containing the body. Form a provisional position
$$
 P_\lambda=x_\lambda(X)e_x+\gamma(z)+y_\lambda(Y)E(z)
       -m(z)[(\lambda-1)G(X)+(\lambda^{-1}-1)J(Y)]U(z),                    \tag{2}
$$
where $m(z)=2Q((z+1)/2)-1$. For each $|z|\le H$ let $p_\lambda(z)$ be its value at $(0,-f(z),z)$ and put $v(z)=\sqrt{1+f'^2}$. Choose $j(z)=Q((|z|-3.62)/.20)$. Define a desired physical unit-speed direction in the vertical plane by
$$
 b_\lambda(z)=\phi(z)-\arctan f'(z)
   +j(z)\{\arctan[-\lambda y_\lambda'(f)f']+\arctan f'\},
 \qquad V_\lambda(z)=v(z)U_{b_\lambda(z)}.                                 \tag{3}
$$
The actual scalar radial coordinate is still the original $z$, so the speed of this vector is $v$, not one. With the notation $U_\theta=(\sin\theta,\cos\theta)$ its normalized version is a physical unit vector. Introduce the single *world translation depending on height*
$$
 T_\lambda(z)=\int_{-H}^z [V_\lambda(s)-p_\lambda'(s)]\,ds,\qquad
 F_t=P_\lambda+T_\lambda(z).                                                 \tag{4}
$$
Below $-H$ continue the translation by zero. Above $H$ continue it by its actual constant endpoint value. No large terms are being absorbed into a small-error argument: at $\lambda=1$, $p_\lambda'=U-f'E=V_\lambda$ on the full interval, so $T_1=0$ identically. All integrands and their first two material derivatives are bounded uniformly in $\lambda$ near one, in phase, and in the finite waist data.

On the actual cap overlap $3.91\le|z|\le H$ the end graph in its rigid frame has axial coordinate $\sigma(4.385-\lambda^{-1}J(f))$ and transverse coordinate $y_\lambda(-f)$ on the marked $X=0$ line. The axial derivative is $\lambda^{-1}$ since $J(f)=4.385-|z|$. The transverse derivative is $-y_\lambda'(f) f'$. Their squared norm is $1+f'^2$ because $|J'(f)f'|=1$. Their true direction is exactly that of (3). Hence $V_\lambda=p_\lambda'$ and (4) is constant throughout both overlaps, including their endpoints. In fact the lower constant is zero and the upper constant is the computed integral through the whole side. The two cap frames thus have the original directions and one genuinely floating relative translation. The full two caps in these actual frames have the common graph functions
$$
 (x_\lambda(X),y_\lambda(Y),\sigma[4.385-\lambda G(X)-\lambda^{-1}J(Y)]) .
$$
All three true entries on the two disks $G+J\le.475$ remain $(1+G'^2,G'J',1+J'^2)$. On each rim the two opposite axial pairs have different heights by $.475(\lambda-\lambda^{-1})$, with independent horizontal line directions, giving nonplanarity for every $t>0$. The lower central grip stays pointwise fixed. Integration in (4) gives lower-$Y$ positions equal to $Xe_x+p_\lambda(-H)+\int_{-H}^z V_\lambda(s)ds$ for *all* $|X|\le1.04$. This proves all three entries of the original metric on the whole strip. On the two overlap rectangles the positions literally equal those of the determined cap map, hence the first and second jets from either side agree. The formula remains single valued through the physical azimuth period along the rest of the sphere. At zero $\phi=0,\lambda=1$, $T=0$, and (4) is the reference inclusion; joint regularity proves strong $C^2$ continuity there and throughout.

## 3. Both normal balls on the same complete field

We give the mixed-coordinate estimate because a change of the axial clock changes the $UU$ entry of the physical Hessian. First set $\lambda=1$. The frame in (1) defines a global inverse on $|Y|\le2.5$, using strict increase of the world vertical coordinate at fixed $Y$ and the derivative $\sec\phi>0$ of the world horizontal coordinate at fixed world height. The bounds $f\le1.49$ where $k\ne0$, $0\le k<.146$ suffice. In inverse coordinates the gradient of $Y$ is $E$ and its physical Hessian is $-(k/A_Y)U\otimes U$. In particular the two-step world-chord argument is valid without differentiating $f$ at this step. From initial level endpoints $|Y|\le1.49$, a world segment between two marks of length at most $1.90$ stays in $|Y|\le2.44$ by continuation from each end for distance at most $.95$. There $A_Y\ge1-(1.49+2.44).146>.426$ throughout the segment. Concavity and its second-derivative bound improve the top endpoint interpolation by at most $.146(1.90)^2/(8\cdot.426)<.155$. Thus on the whole chord $-1.49\le Y<1.65$, $A_Y>.541$ wherever $k\ne0$. In particular we may use the conservative denominator $.539$ below.

Write $\Psi_t=G+J+M+p$ in these world inverse coordinates. At every actual mark its gradient length is at least $.995$ by the unchanged cap bound, or by the horizontal bound $1.31$ in the waist. If $M$ has a nonzero derivative the bend is zero and the physical Hessian is the original diagonal Hessian of norm at most one. On the bend the nonzero entries in the orthonormal frame $e_x,E,U$ are
$$
 G'',\quad J'',\quad
 (\nabla^2\Psi_t)_{EU}=p'k/A_Y^2,\quad
 (\nabla^2\Psi_t)_{UU}=
 \frac{p''}{A_Y^2}+
 \frac{p'[f'k+(f+Y)k']}{A_Y^3}
 -\frac{kJ'}{A_Y}.                                                          \tag{5}
$$
At fixed $Y$, $(A_Y)_z=-f'k-(f+Y)k'$. This accounts for the new term in (5); $p'k'$ still vanishes identically by the disjoint supports. Since $|J'|\le1.57$ along these segments, the absolute mixed entry is less than $.068$. The absolute last entry is bounded by
$$
 .15/.539^2+\frac{.1335(.1335/1.31)(.146)}{.539^3}
        +.146(1.57)/.539<.958 .
$$
The $2$ by $2$ entrywise majorant therefore has norm at most $.979+\sqrt{.021^2+.068^2}<1.052$. The same norm bound holds on the entire short chord, including one meeting different parts of the defining function. The defining values at its two endpoints coincide. Taylor integration gives
$$
 2|(Q-P)\cdot N(P)|\le (1.052/.995)|Q-P|^2 .
$$
For longer chords the normal-ball test at radius $.942$ follows immediately from $|Q-P|>1.90$. As $.942<.995/1.052$, the full signed product at $\lambda=1$ is regular and injective through radius $.942$. This proof uses the new variable clock throughout.

Uniform small $\eta$ gives $C^2$ closeness of (4) to (1) over all of $S$ and all $t$. The added term in (4) is $O(\eta t^2)$ also in the two material derivatives, by its identically zero integrand at $\lambda=1$ and bounded parameter derivatives on the compact interval. Both extensions are constant on genuine graph collars. The signed products, using the actual new normals, are consequently $C^1$ close. Restrict to the inner compact interval $[-.935,.935]$. A finite chart cover supplies a uniform lower derivative bound and a uniform lower chord bound for nearby pairs; the compact complement of such pairs at equal time has strictly positive baseline separation. These prove regularity and injectivity of the perturbed signed product throughout the interval. Uniqueness of nearest projection gives
$$
 \operatorname{reach}(F_t(S))\ge.935>.1D_0
$$
for all phases simultaneously, with the fixed finite $p$. This is a whole-closed-field statement, including the two ends, all curved shoulders and the interpolation in (2)–(4).

## 4. Marked paths, macroscopic support, and the outstanding strain

Compare (1) first to the constant neutral offset $1.51$ used in R1176. Their difference is an axial translation varying with the mark, with derivative $(1.51-f)kU$, initially zero on the lower end. On the bending support $0\le1.51-f\le.03+p/1.31$. The integral of $p$ on one lobe equals $2h\max p$; reflection in its midpoint and the complementary displacement of the two halves of the rising excursion give this identity, or it follows by integrating the four equal-curvature cells explicitly. For detail the first-half slope on $[0,2h]$ is symmetric about $h$, so $p(s)+p(2h-s)=p(2h)$ there. Reflecting obtains the claimed area. Thus
$$
 \int (1.51-f)k\,dz
 \le .03\Theta+(.146/1.31)\,2[.90(.12015)+2(.25)(.009)]
 <.051
$$
at every phase. The old terminal support gap in direction $-E_\Theta$ for the whole unperturbed carrier exceeds $2.08$. The same marked initial upper flat point therefore has a support gap greater than $2.029$ to the entire new carrier. By taking $\eta$ small, after (4) the held distance remains greater than $2.01>.2D_0$. The fixed lower cap contains a rectangle of diameter greater than two. On the unperturbed solid the strictly smaller volume through $A_Y$ establishes positive quotient distance from the initial image including ambient reflections. Uniform endpoint closeness preserves this positivity for small $\eta$. Alternatively the upper and lower cap planes at the terminal phase meet an angle $.83$ whereas the initial open planar normals are coordinate directions, as in R1174.

For both arbitrary intercap labels the initial separation is a vector $d$ with $d_z\ge7.82$, $|d|<9.17$. On the straight segment between the two marks $|Y|\le1.07$ (at every cap point $J\le.475$ and $|Y|\le.08+.01+\sqrt{.95}<1.07$). In the bending region $f\ge f_c-.12015/1.31>1.38$. Thus $f+Y>.31$ on this entire ambient segment there. Its image under (1) has speed bounded by the original one, with squared loss $(1-A_Y^2)d_z^2\ge.31k d_z^2$. Integrating the speed difference along the original affine parameter gives
$$
 |d|-\mathrm{length}(B_t([P,Q]))\ge .31\Theta |d_z|/(2|d|)>.10t^2 .
$$
All additional cap displacement and the computed constant upper translation from (2)–(4) are $O(\eta t^2)$. Pick the same $\eta$ sufficiently small so the true chord is shorter than the original Euclidean one by at least $.09t^2$ at every positive phase. This proves the actual inequality for every original intercap material path with those endpoints. Paths entirely contained in either cap or the newly paid side preserve their marked lengths pointwise at all times.

For the provisional carrier on all marks one has the exact tensor identity
$$
 (B_t|_S)^*g_{\rm Euclidean}-g_*=(A_Y^2-1)\,dz\otimes dz .                  \tag{6}
$$
This follows from the orthogonal spatial columns. The radial factor vanishes on the paid side, and at $\lambda>1$ the correction (4) maintains exactness there and on the two actual caps. Other angles can acquire mixed and angular errors of order $O(\eta t^2)$ as well; (6) is a whole-field identity only for $\lambda=1$. At $z=0$, $Y=f(0)>1.39$ on the opposite marked side and $f'(0)=0$. At the terminal phase its original unit $z$ direction in the carrier has squared length $[1-2f(0)(.83/5.70)]^2<.36$. The same mark on the truly nonrigid-cap field still has relative strain greater than $.60$ for sufficiently small $\eta$. Thus the present field combines actual full-side isometry with the required thickness and with both complete moving caps. The opposite side, the two other straight sectors, and the full intervening curved sectors still require a simultaneous metric solution on this fixed closed sphere.
