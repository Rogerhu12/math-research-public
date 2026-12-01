# R938. Two true equal-metric collars on the moving oval seams of the closed sphere

**Proved.** On both seams of the [closed, changing oval sphere](R938-two-nonconvex-caps-and-two-true-material-markings-of-the-thick-changing-oval.md), a single positive meridian width works for the entire shape path: the exact fixed initial metric extends isometrically off the flat belt into a region of strictly positive Gaussian curvature. The extension moves in three dimensions, is single-valued at the complete material period, and matches the initial material two-jet at both joins. It can be incorporated into a closed $C^2$ family retaining the strict whole-diameter amplitude and reach inequalities, with both nonconvex cap cores undergoing actual changes of shape. Exact isometry on the deeper caps and transition regions remains open.

## Fixed material, true seam data and a convergent continuation

Use the first marking of the preceding construction. Its belt has arclength coordinate $u\in\mathbb R/(2\pi\mathbb Z)$ and upper/lower boundary $(\gamma_s(u),\pm h)$. Fix the inward material variable $v\ge0$ from either seam toward its cap. The actual *initial* fillet metric and its Gauss determinant are
$$
 g=dv^2+f(v)^2du^2,\qquad f=1-d(v),\qquad E(v)=-f(v)f''(v).
$$
Here $d'=\sin\beta$, with $\beta,\epsilon,R$ prescribed in the preceding result. In $0<v<\epsilon$ the first ramp for $\beta'$ is polynomial; extend that same formula analytically across zero solely to solve the one-sided Cauchy problem. At zero $f=1$, $f'=f''=0$. For $0<v<\epsilon$, $-f''/f=\beta'\cos\beta/f>0$.

Let $n_s$ denote the horizontal outward normal along $\gamma_s$. Its arclength derivative is $(n_s)_u=k_s(\gamma_s)_u$, where
$$
 k_s(u)=1/\rho_s(\phi_s(u))>0.
$$
The boundary data $\gamma_s,n_s,k_s$ are jointly real analytic in $(u,s)$ locally on the lifted cylinder, and periodic in $u$ (the normal angle gains $2\pi$). Indeed the support function of the nondegenerate ellipse is real analytic, its angular curvature density is positive and so is that of every interpolated oval. The analytic inverse function theorem applies to its arclength primitive. In particular $k$ has a strictly positive minimum on $S^1\times[0,1]$. These statements include neighborhoods of the two path endpoints by a small continuation in $s$.

Specify the initial inward unit normal $\nu=-n_s$, the transverse derivative $F_v=\pm e_z$, and the complete second form in the order $(u,v)$ by $L=k_s$, $M=0$, $N=0$ at $v=0$. These are the actual derivatives of the straight belt. The Gauss equation eliminates $N=(E+M^2)/L$. With the only nonzero Christoffels $\Gamma^u_{uv}=f'/f$ and $\Gamma^v_{uu}=-ff'$, the two remaining equations are
$$
 L_v=M_u+(f'/f)L+ff'N,\qquad
 M_v=N_u-(f'/f)M. \tag{1}
$$
In particular $N_u=2M M_u/L-(E+M^2)L_u/L^2$. Thus (1) is in solved, analytic, first-order quasilinear form wherever $fL\ne0$. Apply Cauchy–Kovalevskaya with $v$ as evolution variable and $(u,s)$ as the other variables (the coefficient of $\partial_s$ is zero). This gives an analytic solution near every initial point. Choose local product neighborhoods and smaller base rectangles covering the compact seam parameter set, and take the minimum positive width. On overlaps the analytic solutions agree by uniqueness on the initial slice and analytic continuation on the rectangular overlaps. The same uniqueness identifies the period translates. Shrink the common width once so that $fL>0$ throughout. This constructs the second form for both caps at every shape time on one width $w>0$, without an assumption of elliptic Cauchy stability for nonanalytic data. A reference for the exact quasilinear statement is Bruce K. Driver, *PDE Lecture Notes, Math 237A–B*, §4.2, Theorem 4.10, p. 56. [UC San Diego notes](https://www.math.ucsd.edu/~bdriver/231-02-03/Lecture_Notes/pde4.pdf)

For clarity about period and positioning, integrate the Gauss–Weingarten system in $v$ starting from the actual periodic frame $(\gamma'_s,\pm e_z,-n_s)$ and the prescribed seam position. For $U=F_u,V=F_v$ its $v$ equations are
$$
 U_v=(f'/f)U+M\nu,\qquad V_v=N\nu,\qquad
 \nu_v=-M U/f^2-NV,\qquad F_v=V .
$$
The initial frame has the prescribed metric. These linear frame equations preserve $U\cdot U=f^2$, $V\cdot V=1$, and all required orthogonality. The complementary $u$ equations are $U_u=-ff'V+L\nu$, $V_u=(f'/f)U+M\nu$, $\nu_u=-L U/f^2-MV$. They hold initially and continue: subtract their right sides from the actual $u$ derivatives; the flatness of the two frame matrices is exactly (1) and $LN-M^2=-ff''$, so the differences satisfy a homogeneous linear $v$ system with zero initial values. Then $(F_u-U)_v=V_u-U_v=0$ gives the asserted material derivative. Every initial vector and every ODE coefficient is periodic, so the end at $u+2\pi$ is the same spatial point with the same full frame. Both cap solutions are genuine immersions, and their two-jets match the belt, since at $v=0$ both mixed and transverse second derivatives vanish. At $s=0$ the old rotational fillets realize the same analytic data and therefore are these very solutions.

## The first physical correction

On the first ramp let $B_4=5/(2R\epsilon^3)$. Then $\beta=B_4v^4+O(v^5)$, $d=B_4v^5/5+O(v^6)$ and $E=4B_4v^3+O(v^4)$. Equations (1) give $M=O(v^4)$, $L=k_s+O(v^5)$ and
$$
 N=4B_4\rho_s(\phi_s(u))v^3+O(v^4).
$$
For example these orders follow by successively equating the coefficients of $v^0,v^1,v^2,v^3$ in (1), using $M(0)=0$ and $f'/f=O(v^4)$. The coefficient of $v^4$ in $M$ is $B_4\partial_u(\rho_s(\phi_s(u)))$. Integration of $F_{vv}=N\nu$ now gives
$$
 F_s(u,v)=(\gamma_s(u),\pm h)\ \pm v e_z
 -\tfrac15 B_4\,\rho_s(\phi_s(u))\,v^5 n_s(u)+O(v^6).
$$
All remainders here are local analytic expansions, uniform in the compact seam/time set after reducing the width. The old circular-filleted position had coefficient $-B_4 n_s/5$. The new normal displacement varies with the actual curvature radius of this moving noncircular seam. This is a physical change even when the circle labels have already been assigned their optimal arclength. The two positive-curvature collars keep the complete original metric, not merely this first Taylor coefficient.

## Completing the trial while keeping the whole tube and changing both negative-curvature disks

As the comparison closed family use the old outer-normal marking, but on its two cap cores replace the common vertical shear height $\eta f_{\rm bump}$ by $(1+s)\eta f_{\rm bump}$, leaving its support unchanged. At $s=0$ the true initial closed immersion is preserved exactly. At $s>0$ each material core is physically changed: the distance between its material center and any point on its radius-$q$ boundary is $\sqrt{q^2+(1+s)^2\eta^2}$. In fact its congruence as an unmarked patch also changes, since the flat shoulder around the patch fixes its plane and the maximum absolute height above that plane changes. The two endpoint belt witnesses are unaffected. The previous global chord proof applies with twice the derivative budgets $a_0,B_0$. In particular
$$
 (1-2a_0)^2/[(1+2a_0)/R+2B_0]>9/40 .
$$
This is uniform in $s$. Both cores still contain negative Gaussian curvature. Their new inner metrics need correction.

In each fillet replace the comparison position $Y_s$ by $Y_s+\chi(v/\tau)(F_s-Y_s)$, where $\chi$ is smooth, equal to one up through $1$ and zero from $2$ onwards, and $2\tau<w$. The expansion, or just the equality of all seam two-jets together with uniform bounded third derivatives on this one-sided strip, gives a uniform $C^2$ difference tending to zero as $\tau\downarrow0$. For example $\partial_v^j\chi(v/\tau)=O(\tau^{-j})$ while the difference with $b$ transverse and $a$ tangential derivatives is $O(v^{3-a-b})$ for $a+b\le2$. The initial closed immersion is identical for every $\tau$.

Here is the thickness argument under this change, including its local part. For a compact $C^2$ family of embeddings with the strict uniform chord-normal bound at radius $R_*>9/40$, all sufficiently $C^2$-close families still satisfy the bound at $9/40$. Off a neighborhood of the material diagonal this follows from positive chord length, compactness and the strict margin in the normal-chord ratio. Near the diagonal, pass to a chart, expand in a material increment $v$, and take unit increment directions after normalizing. The ratio $2\operatorname{dist}(Y(q)-Y(p),T_pY)/|Y(q)-Y(p)|^2$ has subsequential limits $|II_p(v,v)|/g_p(v,v)\le1/R_*$. The Taylor remainder is uniform for convergent $C^2$ families and compact shape time; uniform rank bounds keep the denominator comparable to the squared chart increment. Thus neither a local excess of the smaller-radius ratio nor loss of local injectivity is possible. Compactness of separated material pairs excludes other intersections. The two-contact nearest-point argument gives reach at least $9/40$. Since the untouched initial diameter satisfies $D<9/4$, this is strictly above $0.1D$. The material antipodal pair and the terminal horizontal chord proving both amplitude bounds lie in the untouched belt. Consequently one fixed sufficiently small $\tau>0$ yields all the asserted geometric properties as well as exact fixed $g$ on the full belt and two adjacent nonflat collars.

This uses the Cauchy theorem only on the actual outer analytic ramp. Its guaranteed width is not numerically quantified. Neither the cutoff region nor the remaining caps inherit this isometry, and the argument gives no solution extending the exact metric through them.
