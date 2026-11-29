# A true flat 17/100 cone outlet on the complete W585 two-arm mother

Keep the exact R341 family on $|s|\le .4$, both entire original arms and all their material labels throughout the same phase interval. The following extension of both actual rims has a positive-length developable outlet with $f'=17/100$, physical C² spatial traces and all-phase reach at least .115, including both boundary normal cones. It meets the R317 spatial budget. This slope permits intrinsic alignment with the increasing-cone portion of the M12 prefix. The two extrinsic cone immersions require their own physical matching.

## Fixed warp and increasing segment

At $a=.4$ let $f_0,v_0,c_0$ be the value and first two derivatives of the R341 quartic. Over $0\le y=s-a\le d=.006$ put
\[
 f=f_0+v_0y+c_0y^2/2+jy^3/6,\qquad j=(4-c_0)/d.
\]
At the right edge write $f_1,v_1$ for its first two jets of orders 0 and 1, and $\mu_*=\sqrt{4/f_1}$. Continue by $f=f_1\cosh(\mu_*t)+(v_1/\mu_*)\sinh(\mu_*t)$. Choose its duration $T$ so that at its exit $(f_c,v_c)$,
\[
 v_c+\mu_*^2 f_c\epsilon/2=17/100,\qquad\epsilon=10^{-8}.
\]
The left side is strictly increasing. Its unique root satisfies $.038795664343465<T<.038795664343467$. Throughout the cubic ramp $f''/f$ increases since $j f_0>4v_1$. The next portion has constant $\mu$. R328/R333's periodic Cauchy solution and frame reconstruction therefore continue from the true old traces. Let $m_0=.16$, $M_0=1/.63$ and $M=f/\sqrt{.63^2-f'^2}<1.659$. Here $\mu_*<2$. Both true Riemann variables satisfy $m_0\le w_\pm\le M$ and both principal curvatures have magnitude $<6.634$. The slightly longer duration $T=.040$ also gives an independently valid accelerating outlet at .446, with $1.004082624625713<f<1.004082624625715$ and $.1748350582589238<f'<.1748350582589240$.

Now set $A=\mu_*^2 f_c$. For $0\le y\le\epsilon$ use
\[
 f=f_c+v_c y+A(y^2/2-y^3/(6\epsilon)).
\]
Then $f''=A(1-y/\epsilon)$ decreases continuously to zero and $\mu=\sqrt{f''/f}$ decreases. Continue by the actual linear warp $f=f_e+.17\sigma$ on $0\le\sigma\le.000002$. All junctions preserve $f,f',f''$. Mirror the lower side. At the beginning of the flat coast $.444795674343465<s_e<.444795674343467$ and $1.00387497786001<f_e<1.00387497786003$.

## Decreasing-curvature Cauchy equation

Use the R328 inward-frame second form $(l,m,n)$, $q=1/n$, $b=m/n$ and $a_1=f'/f$. Then $l=(b^2-\mu^2q^2)/q$. On $\mu>0$ set $h_\pm=b\pm\mu q$, $D_\pm=\partial_s-(h_\mp/f)\partial_u$. Substitution in the original Codazzi equations gives
\[
 D_\pm h_\pm=d(h_\pm-h_\mp)-a_1 h_\mp(1+h_\pm^2),\qquad d=\mu'/(2\mu)\le0.
\]
The singular term is dissipative in the sup norm. From the $q$ equation,
\[
 D_\pm q=-q(h_\mp)_u/f+a_1q(1-h_+h_-).
\]
Consequently $B_\pm=q(h_\pm)_u$ obey
\[
 D_\pm B_\pm=d(B_\pm-B_\mp)+a_1[(1-3h_+h_-)B_\pm-(1+h_\pm^2)B_\mp].
\]
The dangerous product of the two angular derivatives cancels.

At the decreasing entrance $h_+=\mu_*w_+$, $h_-=-\mu_*w_-$. For the W585 inlet, $\max|r_u|\le\max|r_v|/.16$. Its three nonoverlapping quintic ramp contributions are bounded by $(1/.63-.16)1.875/.008$, $.0173(1.875)/.015$ and $.2744(1.875)/.030$. R328's increasing-segment derivative inequality gives
\[
 \sup |(w_++w_-)\partial_u w_\pm|
 \le 2M_0\max|r_u|\exp[(2+4\mu_*^2M^2)\log f_c]<8389.
\]
Thus initially $|B_\pm|<8387$. For $H=\max|h_\pm|$ the maximum estimates give $H'\le a_1 H(1+H^2)$ and $(\max|B|)'\le a_1(2+4H^2)\max|B|$. Since $a_1<.18$ on the decreasing interval of length $10^{-8}$, bootstrap gives $H<3.34$ and $\max|B|<10000$.

Both $b,q$ compare to the **same** incoming foot without dividing by $\mu$. With $D_0=\partial_s-(b/f)\partial_u$,
\[
 D_0q=-(B_++B_-)/(2f)+a_1 q(1-h_+h_-),\quad
 D_0b=-\mu(B_+-B_-)/(2f)-a_1 b(1+h_+h_-).
\]
Therefore $|q-q_{\rm in}|<.000101$, $|b-b_{\rm in}|<.000201$ along the same $D_0$ characteristic. These bounds self-close $.1598<q<1.67$. Both $h_{\pm,u}$ remain uniformly bounded. In every strictly interior subinterval R328's classical characteristic construction and continuation apply. Thus the solution reaches every $s<s_e$.

For the actual endpoint differentiate the $h$ equations twice angularly. Each retains the dissipative $d(h_{\pm,uu}-h_{\mp,uu})$ term. The remaining terms are bounded coefficients times the second angular derivatives plus bounded terms, by the preceding $h,h_u$ bounds. Thus $\sup|h_{\pm,uu}|$ remains finite independently of distance from $s_e$. Equivalently use R328's smooth approximants with uniform second-derivative bounds. Angular differentiation of the original $q$ equation gives
\[
 D_0 q_u=-q b_{uu}/f+a_1(1-b^2+3\mu^2q^2)q_u-2a_1 q b b_u .
\]
Hence $q_u$ remains bounded. The $D_0$ formulas yield bounds on the fixed-$u$ derivatives $b_s,q_s$. For $b_u=(h_{+,u}+h_{-,u})/2$, adding the differentiated $h$ equations cancels $d$ identically and leaves bounded quantities. Thus $b_u$ has a continuous uniform limit, with angular Lipschitz control from the second-derivative bounds. The estimates pass through R328's compactness argument to the actual initial C² radius. At $s_e$ there are real periodic $b,q$, with $b\in C^1$, $q$ Lipschitz and $q>.1598$. The periodic frame and position have the physical C² limiting traces from Gauss--Weingarten, with $l=b^2/q$ there.

## Curvature through the fall and the real ruled outlet

In its orthonormal frame the shape matrix is
\[
 q^{-1}\begin{pmatrix}b^2&b\\b&1\end{pmatrix}
 -\mu^2q\begin{pmatrix}1&0\\0&0\end{pmatrix}.
\]
At each entering characteristic foot $(1+b_{\rm in}^2)/q_{\rm in}\le6.25$. Indeed this is the convex quadratic-over-linear function $[1+\mu_*^2(x-y)^2/4]/[(x+y)/2]$ on the entire box $[.16,M]^2$ of $x=w_+,y=w_-$. Its four corner values suffice. Transporting the bound using the two $D_0$ estimates gives $(1+b^2)/q<6.258$ and $\mu^2q<6.635$. These control both signs through the falling interval.

Apply the R139 ruled formula to the actual outgoing periodic $X_0,e_1,e_2$, with $n_c=1/q,k=b$. Set $\rho_c=f_e/.17,\rho=\rho_c+\sigma$, $Q=\sqrt{\rho_c^2+(1+k^2)(\rho^2-\rho_c^2)}$, $w=(\rho^2-\rho_c^2)/(\rho_c+Q)$ and $D=f_e+w[.17(1+k^2)-k_t]$. Then $0\le w\le\sigma$, $|k_t|<62540$, and $D>.87$ on the stated entire coast. The circle map $u=t-\arctan[wk/(\rho_c+w)]/.17$ is a degree-one C¹ diffeomorphism. Its true position is $X_0(t)+w(e_1(t)-k(t)e_2(t))$. The C¹ regularity of $k$ suffices for the C² position. In the developed plane the straight ruling sends $(\rho_c,.17t)$ to $(\rho,.17u)$. The orthonormal meridional/angular frame at the latter point is the original frame rotated within its tangent plane by $.17(u-t)$: the directed ruling and oriented tangent plane determine that isometry. Equivalently differentiate the explicit ruling and its material coordinates. The frame expressions are C¹ since the inverse $t$ and true starting frames are C¹; thus the first position derivatives are C¹. The entering and exiting second forms agree at $\sigma=0$. From R139 the only nonzero curvature is
\[
 n(1+\widehat k^2)=(f_e/D)n_c(1+k^2)<7.149,
\]
using $Q^2+k^2\rho_c^2=(1+k^2)\rho^2$. No longer interval of crease-free flat propagation is presumed.

## Complete attached surface

The R341 short-chord proof uses the same actual horizontal offset $e<.020985$ and length norm $<1.098166$. Up to the end of the increasing segment the radius offset is $<.006481$, the vertical deficit $<.001811$ using the directed bounds at the longer $T=.040$. The falling and flat portions add less than $.0000021$ to either displacement (the meridians have unit speed, with positive vertical derivative). The new warp is $<1.005$. Thus for $\tau\le.2301$ the length is $<.35739<\pi/8.65$ by the R341 $B$ estimate and Minkowski inequality. All new points have height $>.39999$ and avoid all .115 open arm-side normal balls. The last two pieces change either orthonormal frame vector by $<.000016$ since their shape norms are $<7.149$. The support on the increasing part is $>.4479$ and the position norm is $<1.5$, so the outgoing support is $>.4478$. R341 handles the retained part and the R317 diameter budgets continue to hold. This proves all-phase embedding and reach at least .115 on the whole two-arm surface including both rims.

Scalar reproduction uses scripts/3f95_short_accelerated_bounds.py and scripts/3f95_short_coast_donor_bounds.py. The finite six-jet source is scripts/3f95_short_flat_coast_donor.py. The theorem above concerns the actual continuous Cauchy field and developed coast.

## Exact intrinsic alignment with the original M12 metric

The original model's `ExactMetric` reads `vu` via the exact rational represented by its binary64 value. The actual source note `2026-11-09-db6f-root-flat17-common-cut-m12-critical-r01.json` (blob d77e047fccc5da5c34b6c3ac005af37dd1c222e3) stores vu=.17, ramp=.4, delta=.07254443456654512. Thus the native increasing cone's exact slope is
\[
 v_N=6124895493223875/36028797018963968,
 \qquad v_N-17/100=44/(100\cdot36028797018963968).
\]
The theorem also gives a distinct exact input with precisely $v_N$: use this number on the right of the monotone root equation and in the ensuing linear coast. The checker encloses both roots; all derivative, curvature, radius and reach inequalities above hold uniformly on their tiny bracket. In the R139 formulas replace the cone slope .17 everywhere by $v_N$ for this input. It is the dyadic version that yields literal identity with the original cone metric.

For instance take physical native arclength $s_N=33/100$. The old increasing leg has $T_u=\delta/[v_N(1-\mathrm{ramp})]$, ramp length $R_{\rm ramp}=T_u\,\mathrm{ramp}$, and $R_{\rm ramp}<.33<T_u-R_{\rm ramp}$ by direct substitution of the stored binary rationals. Thus $f_N=1+v_N(s_N-R_{\rm ramp}/2)$ there. Apply the positive similarity $\lambda=f_e/f_N(.33)$ to its entire physical surface and set the new arclength displacement from that ring to $\sigma=\lambda(s-s_N)$. Its exact metric on a neighborhood is $d\sigma^2+[f_e+v_N\sigma]^2du^2$, the same as the real W585 coast. This fixes the intrinsic length and slope matching without fitting a metric. The true position, tangent frames and ruling traces of the two immersions still require an extrinsic connector.
