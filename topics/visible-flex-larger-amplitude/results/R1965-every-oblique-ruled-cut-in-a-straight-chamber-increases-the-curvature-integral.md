# R1965 Every oblique ruled cut in a straight chamber increases the curvature integral

The uncut corner of a rectangular horizontal slice with affine side profiles admits a simple exact test. The profiles may have unequal slopes, either side may open outward, the horizontal cut can have any fixed obliquity and its width is a function. This is the straight part of each octant used in the counterturn filling. We give a curvature identity, an area constraint, and measurements of how far one family of these cuts gets in the intermediate inclinations.

## One functional of the opening slope

Let $X=X_0-pz$, $Y=Y_0-qz$ be positive on $[0,b]$. Consider the core faces $x=X(z),y=Y(z)$ meeting along a corner. Here p and q denote inward slopes. Clip by
$$
 \mu x+y\le\mu X+Y-W(z),\qquad \mu>0,
$$
with $0\le W<\min(\mu X,Y)$ and $W(0)=W(b)=0$. Assume a piecewise smooth $C^1$ profile, with its positive interval locally giving the whole cut, ordinary convex joins to the original faces and unchanged geometry beyond. It suffices to work on one positive interval. For applying the result to a unit parallel sphere use the same exterior reach and topology assumptions as in R1937. We do not claim these conditions from just the one-dimensional profile.

Write
$$
 a=\sqrt{1+p^2},\quad c=\sqrt{1+q^2},\quad h=\sqrt{1+\mu^2},
 \quad s=W',\quad P=\mu p+q+s,\quad D=\sqrt{h^2+P^2}.
$$
The two edge speed factors and new dihedral angles are
$$
\begin{split}
 U&=\sqrt{a^2+(q+s)^2},\qquad V=\sqrt{c^2+(p+s/\mu)^2},\\
 \cos\psi&=\frac{\mu+pP}{aD},\qquad
 \cos\chi=\frac{1+qP}{cD}.
\end{split}
$$
The angles lie in $(0,\pi)$. At zero slope increment, $\psi+\chi$ is the old exterior angle, since the new generator is then the positive combination of the two old generators. The area and integrated curvature increments on the core are
$$
 \Delta A_K=\frac1\mu\int W(D-\mu a-c)\,dz,\qquad
 \Delta H_K=\int [\Phi(s)-\Phi(0)-s\Phi'(0)]\,dz ,
$$
where
$$
 \Phi(s)=U\psi+V\chi-\frac h\mu\,s\arctan(P/h).
$$
Indeed the introduced face has normal $(\mu,1,P)/D$, area element $DW\,dz/\mu$ and curvature sum $h^2W''/D^3$. Integrate the latter against its area and integrate by parts. The two edge terms then give the formula since $\int s=0$.

The key identity is
$$
 \Phi''(s)=
 \frac{a^2}{U^3}(\psi-\sin\psi\cos\psi)+
 \frac{c^2}{\mu^2 V^3}(\chi-\sin\chi\cos\chi)>0 .
$$
For verification, $\sin\psi=U/(aD)$ and $\sin\chi=\mu V/(cD)$. Differentiating gives
$$
 \psi'=\frac{\mu(q+s)-p}{U D^2},\qquad
 \chi'=\frac{p+s/\mu-\mu q}{V D^2}.
$$
Consequently $U\psi'+V\chi'=h^2s/(\mu D^2)$ cancels the derivative falling on the arctangent. Differentiate once more and split the remaining $h^2/\mu$ as $\mu+1/\mu$. This proves the identity. In particular every nontrivial cut has $\Delta H_K>0$, and the same is true on the unit parallel sphere. A corner already at or above the target integrated curvature cannot be brought into simultaneous balance by such a cut.

More quantitatively, $\psi-\sin\psi\cos\psi\ge(2/3)\sin^3\psi$ by differentiation, also for obtuse angles. Since $D''(s)=h^2/D^3$ this yields
$$
 \Delta H_K\ \ge\
 \frac{2}{3h^2}\left(\frac1a+\frac{\mu}{c}\right)
 \int[D(s)-D(0)-sD'(0)]\,dz .
$$
Thus uneven slope has a definite cost even without a cone certificate. The area formula and $\int Ws=0$ independently give
$$
 -\Delta A_K\le\frac{\mu a+c-D(0)}{\mu}\int W\,dz .
$$

## The fixed-boundary comparison

For a replacement of the **entire** pair of faces by any oriented spanning piece with the same oriented boundary, the vector area is unchanged by Stokes' theorem. In particular for the interval of height b, writing $\bar X,\bar Y$ for averages,
$$
 -\Delta A_K\le b\left[
 a\bar Y+c\bar X-\sqrt{\bar Y^2+\bar X^2+(p\bar Y+q\bar X)^2}
 \right].
$$
Indeed the two original oriented area elements integrated across their widths are $(Y,0,pY)\,dz$ and $(0,X,qX)\,dz$. This latter area bound allows arbitrary smooth interior normals and subdivisions. The preceding strict curvature sign is proved only for the single oblique ruled cut. Neither bound budgets an overlap with a nonrectangular clipping sheet.

## Intermediate opening test

Run 48787468335, job 149991456787, sampled 15 inclination magnitudes from .05 to .66. The R1925 core formulas use ten trial long flats and several choices of short return angle. The script evaluates the baseline whole quantities with order-14 graph quadrature from R1937. It checks the lower plate ordering and some regularity inequalities, without certifying the entire altered core. In each retained chamber the new face slope $P/h$ is first constant, then the slope of a circular bend of radius at least 2.001, and finally constant. The spans follow by the same integrated-slope equation as R1945.

There are two starting heights. The first is the larger of the two straight onsets. The second moves that lower limit past the last sampled clipping interference on a 1201-point height grid. The first is a relaxed model when the original corner is already trimmed. In that case the computed increment relative to the full rectangle is not an actual surface correction. The second is still a numerical screen because interference between height samples has not been excluded. Both probe 4096 deterministic Sobol choices per retained port and starting height, with up to four leading fits per inclination and choice of lower limit, using at most 64 function evaluations apiece. The provisional targets are $204.93092$ and $114.20490$.

For selected inclinations the table gives the **areas** in the lowest reported combined residual fits. That residual uses the area error, three times the curvature-sum error and geometric penalties. These values do not minimize area alone.

| Inclination | After sampled interference | From straight onsets |
| ---: | ---: | ---: |
| .13 | 204.93092 | 204.93092 |
| .22 | 207.35825 | 205.27477 |
| .37 | 214.57148 | 209.50625 |
| .47 | 216.04017 | 212.21089 |
| .57 | 214.21631 | 212.54835 |
| .64 | 209.21839 | 209.21839 |

The near hit at .13 in the later chamber has long flat .064 and return setting .13. At .47 the later chamber fit uses a long flat .0065 and no extra short counterturn. Its baseline has area 217.57872 and curvature sum 113.64177. The proposed cut raises the sum to 114.45545 while reducing area only to 216.04017. No continuous choice of controls or phase-uniform obstruction follows from this table. It motivates changing the upstream long arm and the original clipping region.

Artifact 16524457745 contains `bridge_cut.json` with SHA256 `73553f4aea1ce748494f25fac1db4bbd9a989adbaa308f6eb8499bb39787c94a`. The [manifest](../notes/r1965-130.json) restores all three sources with the R1839 loader.
