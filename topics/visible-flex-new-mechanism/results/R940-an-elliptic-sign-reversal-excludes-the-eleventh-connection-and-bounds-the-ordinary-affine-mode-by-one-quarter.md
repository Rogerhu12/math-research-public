# An elliptic sign reversal excludes the eleventh connection and bounds the ordinary affine mode by one quarter

**Proved.** The [large noncongruent isometric pair](R940-an-exact-large-isometric-noncongruent-pair-on-a-single-thick-sphere-motion.md) cannot be joined at its common metric by any continuous family of $C^2$ isometric immersions with those oriented end maps. Even a sequence of continuous embedded connections with strains tending uniformly to zero and a uniform positive two-sided reach is impossible. The conclusion applies to the displayed pair for all sufficiently small perturbations as in that construction. The obstruction is local in the material, although the connecting surfaces can change anywhere. It gives a qualitative gap for those fixed inputs. No finite numerical value of that gap is claimed.

There is a more general restriction. For an even regular mode $m\ge2$ of an analytic rotation sphere, the attainable registered separation of opposite affine poses under this sign condition is at most $D_{\rm initial}/m^2$, unless the largest displacement occurs at a special tangential displacement with $r\alpha'\ge m^2$. The precise alternatives are given below. For $m=2$ this forces a search outside the ordinary displacement maxima for a thirty percent motion.

## A necessary inequality on the saddle region

Use polar arclength $t$ and write
$$
  X=(r\cos\theta,r\sin\theta,z),\qquad r'=c=\cos\alpha,\qquad z'=-s=-\sin\alpha,
      \qquad k=\alpha',\qquad a=s/r .
$$
Assume $s,r>0$ away from the poles. Put $J=m^2-1$. Take a smooth infinitesimal isometry in the cylindrical orthonormal components
$$
         V=(u\cos m\theta,-(u/m)\sin m\theta,w\cos m\theta),
 \qquad
        u'=sf,\quad w'=cf,\quad rf=m^2 w-Juc/s .
$$
As usual $f'=Jku/(rs^2)$. Suppose $Y_\pm=X\pm eV$ have a chance of being joined at their exact common metric, with $e>0$. Then on the closure of $\{k<0\}$ away from the poles one must have
$$
                     \frac{eJ|u|}{r s^2}\le1+e^2 f^2 .                     \tag{1}
$$

Indeed at $\theta=0$ the reference shape is $\operatorname{diag}(k,a)$. Its angular first derivative is $A=Ju/(r^2 s)$ and its meridian first derivative is $N=-kA/a$. To see the angular formula, the variation of the normal in the $X_t$ direction is $-f$. Thus the angular covariant variation before dividing by $r^2$ is $-rcf+Jsu+m^2cw=Ju/s$. The meridian one is $-f'$. The mixed term is zero along this mirror. The reference-frame lower-index second forms at the two poses are exactly
$$
          B_\pm=
           \operatorname{diag}\big(k\zeta\mp e kA/(a\zeta),\
                                     a\zeta\pm eA/\zeta\big),
                        \qquad \zeta=\sqrt{1+e^2 f^2} .                    \tag{2}
$$
This follows directly by differentiating the two positions, or by the cross-product computation for (5) of the [eleventh path](R940-exact-opposite-metrics-with-a-true-full-tube-and-a-simultaneous-macroscopic-displacement-on-the-eleventh-sphere.md), valid for any infinitesimal isometry. If $k<0$ and $e|A|>a\zeta^2$, the two matrices in (2) are definite with opposite signs. This persists on an open patch. On a path with fixed metric, the Gauss equation keeps the determinant strictly positive there, which forbids a sign change. This proves (1) including the stated closure by continuity.

The same inequality holds for connections by a vanishing-strain sequence of thick embedded families, with fixed end maps or uniformly converging end maps and comparison metrics converging uniformly to the common smooth metric. Apply the connected-limit and positive-curvature sign conclusions of [the curvature-density theorem](R940-a-critical-curvature-density-point-locks-its-sign-through-every-exact-thick-sphere-motion.md). These apply without a common time modulus. After fixing translations the connected limit contains the two endpoint maps. Their definite signs must agree almost everywhere on positive curvature, contradicting the strict open patch. Here orientations are compared using the same material orientation. In the application both endpoints already lie on a path of embeddings. Independently replacing one by an improper rigid copy while keeping the other properly oriented cannot give a connecting path of embeddings, since the sign of oriented enclosed volume is then different at the ends.

## Evaluation at a marked point

At $t=.942$ on the eleventh sphere one has
$$
       k<-1.42,\qquad 0<r<.601,\qquad u>.7527453,\qquad |f|<.0021 .
$$
The last three inequalities are immediate from the interval output at the marked point in [run 49225020329](https://github.com/Rogerhu12/math-research-public/actions/runs/49225020329). For the first, substitute the given coefficients into $1+\sum_{j=1}^{24}2j p_j\cos(2jt)$. Using the midpoint of the given $p_1$ interval changes this by at most $6\cdot10^{-12}$. A direct rational check with the cosine sum through degree 180 gives a central value between $-1.4260$ and $-1.4259$. The tail costs less than $10^{-20}$ in the sum by $|2jt|<46$ and the alternating tail bound $46^{182}/182!$ times $\sum 2j|p_j|$.

For $e=.369$, $m=2$ the left side of (1) exceeds $3(.369)(.7527453)/.601>1.38$ even using only $s\le1$. The right side is below $1.000001$. This strict sign reversal survives every sufficiently small common perturbation $[b]_\times V$ of the two maps. Their opposite metrics remain exactly equal by the skew identity. Thus the obstruction applies both before and after breaking congruence.

## A registered amplitude bound independent of equatorial parity

Suppose now that $X$ is analytic, $m$ is even, and $V$ is nonzero and smooth on the whole sphere. Put $g=\sqrt{u^2+w^2}$. The maximum of $|V|$ on the sphere is $\max g$. The polar values of $g$ vanish by regularity of the mode. At any maximizing point of $g$ in meridian arclength one has
$$
            0=(g^2)'/2=f(su+cw).
$$
If $f=0$ there, then $u\ne0$ and $w=(J/m^2)uc/s$. This point belongs to the closure of $\{k<0\}$. Otherwise $k\ge0$ in a neighborhood, with only isolated zeros since $k$ is analytic and the reference closes. The sign of $su+cw$ is locally the sign of $u$. The identity $f'=Jku/(rs^2)$ would force $g$ to have a strict minimum. At this maximum (1) therefore gives $e|u|\le rs^2/J$.

The two poses with either sign each have diameter at least $2(r+e|u|)$ there. Use a value of $\cos m\theta=\pm1$ giving the larger horizontal radius and the antipodal azimuth $\theta+\pi$, which has the same cosine for even $m$. Identity registration thus gives
$$
 \frac{\delta_{\rm mat}}{D_{\rm initial}}
 \le \frac{eg}{r+e|u|}
 \le \frac{s\sqrt{s^2+(J/m^2)^2c^2}}{J+s^2}
 \le \frac1{m^2} .                                                         \tag{3}
$$
For the last step use $s/(J+s^2)\le1/(J+1)$ for $0\le s\le1$.

If $f\ne0$ at a maximum, then $su+cw=0$. Write $(u,w)=h(c,-s)$ there, so $|h|=g>0$. From the formula for $rf$,
$$
                 f=-\frac{m^2-c^2}{rs}h,\qquad
              (g^2)''/2=f(f+kh)\le0.
$$
Consequently $r k\ge (m^2-c^2)/s=J/s+s\ge m^2$. This alternative requires a large positive meridian curvature relative to the latitude radius. If $\max rk<m^2$ it is excluded, so (3) follows. If $\max rk\ge m^2$ but some maximum has $f=0$, (3) still follows. The result is a necessary test on opposite affine modes, with no assertion that the remaining tangential cases admit a connection.
