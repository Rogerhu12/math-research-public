# The Enneper material motion at shorter terminal times

Let $p=q e^{iu}$ and $F_t(p)=(p-e^{-4it}\overline{p}^3/3,\Re(e^{2it}p^2))$. This is the scale-one Enneper motion with its first horizontal harmonic held fixed. Optimizing over all translations and both components of the orthogonal group, eight rim labels suffice to certify the following material displacements. Each row uses one endpoint and the same eight material labels throughout that motion.

| Rim radius $q$ | Terminal $t$ | Directed lower bound on material displacement | Largest $D_0$ allowed by this lower bound |
|---|---:|---:|---:|
| 1.075 | .59 | 1.28588941 | 4.28629 |
| 1.075 | .60 | 1.30502991 | 4.35009 |
| 1.075 | .62 | 1.34291751 | 4.47639 |
| 1.10 | .59 | 1.34644850 | 4.48816 |
| 1.10 | .60 | 1.36645860 | 4.55486 |
| 1.10 | .62 | 1.40610508 | 4.68701 |

The diameter limits are rounded down. They apply when the full initial body obeys the chosen limit. In particular both smaller cap reference bodies clear the listed $.59$ displacement test at their measured initial diameters. [Whole initial cap data](R940-two-smaller-free-Enneper-caps-have-complete-thick-initial-reference-spheres-and-explicit-oblique-material-shortcuts.md)

### Weighted material orbits for each orthogonal component

Use the two four-point orbits beginning at $u=-t/2$ and $u=\pi/4-t/2$, each under addition of $\pi/2$. Each orbit has zero spatial barycenter at both times. For any unit total weights on these two orbits, constant on each orbit, put $k=\mathbb E\cos(4u+2t)\in[-1,1]$. With $a=q^3/3$ and $c=\cos 2t$, the sum of the two mean squared position norms is
$$A=2(q^2+a^2)+q^4+(q^4-4qa)ck.$$
The complex horizontal covariance equals $e^{-2it}((q^2+a^2)c-2qa k+i(q^2-a^2)\sin2t)$. Denote its modulus by $H$. The vertical covariance is $q^4(c+k)/2$. All mixed horizontal–vertical covariances vanish since horizontal vectors rotate by $\pi/2$ at each orbit step and the vertical coordinate changes sign. Translation can only increase the weighted mean square from its centered value.

Let $s=\det Q$ for an arbitrary spatial orthogonal transformation and $d=Q_{zz}$. The conformal part of its horizontal $2\times2$ block has norm $m=(1+sd)/2$. Indeed, the square of twice that norm is the squared Frobenius norm of this block plus twice its determinant, equal to $1+d^2+2sd$. For the weighted mean squared error one obtains
$$E^2\ \ge\ A-2mH-q^4d(c+k).$$
For fixed $s$ this is affine in $m\in[0,1]$. Write $V=s q^4(c+k)$. Thus the smaller of $A+V$ and $A-2H-V$ bounds $E^2$ below for that component. Each component may use a different $k$: the supremum error on the same eight marked points dominates either weighted mean. Maximizing the certified lower bound over $k=j/64$, $-64\le j\le64$, then taking the smaller result between the two orthogonal components, proves the displayed bounds. This accommodates tilted alignment planes as well as orientation reversal. [Directed calculation](../scripts/r940_bound_both_orthogonal_alignment_branches_and_price_all_Enneper_material_chords_on_complete_time_intervals.py)

### Every chord over an entire time interval

For any complex material coordinates $z,w$ in the disk, direct expansion gives
$$
|F_t(z)-F_t(w)|^2=|z-w|^2+\frac{|z^3-w^3|^2}{9}
+\frac{|z^2-w^2|^2}{2}-\frac16\Re\big(e^{4it}(z-w)^4\big).
$$
The coefficient uses $\tfrac12(z^2-w^2)^2-\tfrac23(z-w)(z^3-w^3)=-(z-w)^4/6$. For a given pair and terminal $T$, attain the farthest or closest chord at $0$, $T$ or a stationary phase of this one cosine in $[0,T]$. The expression covers unequal material radii and arbitrary azimuths. Comparing these maxima with actual initial path upper bounds tests the full time interval. The finite reference mesh and its numerical reach still determine the precision of those path upper bounds.

On the earlier unmodified free caps, repricing all 51,360 unordered pairs gives a worst excess of $.23315394$ at $q=1.075,T=.59$ and $.25981429$ at $q=1.10,T=.58$. These are the first price-clearing endpoints in the tested list for the respective measured diameters. This motivates the independently changed physical side flanks. The all-time chord maximum is analytic for each label pair, while the actual paths through those particular initial caps are numerical.

Run 47772973897 gives the directed mark bounds and the full pair matrices. For $q=1.075$ the job is 146473502492, archive 16039860050, SHA-256 `ec7e3726ac07294af369b03e4cd60f5a50093db33175e15c2c6c51c9f03d5ce2`. For $q=1.10$ the job is 146473503017, archive 16039760842, SHA-256 `b007d4f1bec5a56b36a2ce82e5b8e0f53573e46add189983dcb16aea4cc966d1`. [All-time material motion and route prices](https://github.com/Rogerhu12/math-research-public/actions/runs/47772973897)
