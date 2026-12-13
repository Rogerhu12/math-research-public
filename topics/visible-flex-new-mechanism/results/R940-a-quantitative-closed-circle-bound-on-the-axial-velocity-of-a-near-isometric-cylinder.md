# A closed-circle estimate for axial velocity on a nearly isometric thin cylinder

**Proved.** Let $X(s,\theta)$ parameterize a cylinder on a closed $C^2$ embedded surface of reach at least $R=.9988$. Use period $2\pi$ in $\theta$, and suppose the differential has speeds between $1/k$ and $k$ on the unit vectors of
$$
             ds^2+B^2d\theta^2,\qquad
       0<B\le1.011,\qquad k=1.000001001.
$$
Assume that at every station, endpoints of each angular arc of parameter length $a=2.5$ have intrinsic distance on the whole surface at least $Ba/k$. Then at every station
$$
     \|X_s-\overline{X_s}\|_{L^2(d\theta/2\pi)} < .196 .                  \tag{1}
$$
The bar is circle average. Thus most of the squared speed of any such cylinder must be carried by its moving center. The bound uses neither preservation of axial circles as spatial circles nor a bound on derivatives of the metric error. The constant $k$ covers comparison between **two** poses with the same one-ppm tensor since $\sqrt{1.000001/.999999}<k$.

## Almost parallel tangents on short arcs

Fix a station and write $T=X_\theta/B$. On each interval of length $a$, take a parallel orthonormal frame of the surface along the arc. Let $T_0$ be the parallel field with constant components equal to the averages of the components of $T$ there. Write $\langle\cdot\rangle$ for interval average. We claim that
$$
                  V=\langle|T-T_0|^2\rangle <.00317^2 .                 \tag{2}
$$
Take a tangent field $U$ zero at the initial endpoint and with covariant derivative $B(T_0-T)$ in $\theta$. It also vanishes at the terminal endpoint. In parallel coordinates,
$$
  \|U\|_\infty\le Ba\sqrt V,\qquad
  \langle |U|^2\rangle\le (Ba/\pi)^2 V
$$
by integration and the Dirichlet inequality, the latter also following by odd reflection and Fourier series.

For $0<\lambda\le1$ with $\|\lambda U\|_\infty\le .05$ project $X+\lambda U$ by nearest point to the surface. At a tangent displacement of length $q\le.05$ the distance from the surface is at most $q^2/(2(R-.05))$. Indeed signed distance vanishes with its first tangential derivative and its Hessian norm is at most $1/(R-.05)$ there by the normal tube formula. At distance $d$ the projection has differential norm at most $(1-d/R)^{-1}$ by the same formula. The tangential derivative before projection is $B[(1-\lambda)T+\lambda T_0]$ with norm at most $Bk$. Its normal part has norm at most $Bk q/R$, since the ambient derivative of the tangent field differs from its covariant derivative by the second fundamental form. The projected squared speed divided by $B^2$ is therefore at most
$$
    |(1-\lambda)T+\lambda T_0|^2+2.2 k^2 q^2/R^2 .
$$
Indeed $(1+q^2/R^2)(1-q^2/(2R(R-.05)))^{-2}\le1+2.2 q^2/R^2$ for this range, by multiplication. The intrinsic endpoint assumption and Cauchy give a lower bound $k^{-2}$ on the averaged normalized squared speed. Thus
$$
 k^2-k^{-2}\ge [2\lambda-A\lambda^2] V,\qquad
 A=1+2.2(kBa/(\pi R))^2<2.45 .
$$
First use $\lambda=.002$, which is allowed since $V\le k^2$. This gives $V<.00102$. Hence $\lambda=.4$ is allowed too. It gives $V<(k^2-k^{-2})/.4<.00317^2$, as claimed.

## The two parallel fields share a curvature bound

Choose the unit normal $N$ so that $L=N\times T$ is close to $X_s$. In fact
$$
              |X_s-L|<.00001 .
$$
The normalized two-column Gram differs from identity in operator norm by at most $k^2-1$. Its off-diagonal entry gives an absolute component along $T/|T|$ of at most $k(k^2-1)$. The positive perpendicular component differs from $|T|$ by at most $k-k^{-1}$ since the altitude of either column from the other is also in $[k^{-1},k]$. The choice is consistent by immersion. On the interval put $L_0=N\times T_0$. Both $L_0,T_0$ are parallel. Their **ambient** derivatives in $\theta$ satisfy
$$
 |T_0'|^2+|L_0'|^2=|T_0|^2 |N'|^2\le B^2 k^4/R^2 ,
$$
by resolving the tangent vector $N'$ against this orthogonal pair of equal norms. The formula holds also for zero average.

Average over all initial angles and over $0\le t\le a$ within each interval with probability density $\omega(t)/a$, where $\omega=6t(a-t)/a^2$. Denote the resulting root mean squares of $T_0',L_0'$ by $p,q$. We have $p^2+q^2\le B^2k^4/R^2$. For any periodic vector field $F$ with square integrable first derivative, integration by parts on each interval gives
$$
 \left|\int T\cdot F'\,\frac{d\theta}{2\pi}\right|
    \le p\|F\|_2+.00317\big(1.2\|F'\|_2^2+(12/a^2)\|F\|_2^2\big)^{1/2}.    \tag{3}
$$
In detail write $\theta=\theta_0+t$ and average the integral of $T\cdot(\omega F)'$ with the **unweighted** product probability in $(\theta_0,t)$. The term with $\omega'$ integrates to zero and the remaining average is the left integral before absolute values. Replacing $T$ by the interval-dependent $T_0$ costs at most the second term by (2), since the unweighted means of $\omega^2,(\omega')^2,\omega\omega'$ are $1.2,12/a^2,0$. The endpoint terms vanish and the remaining derivative term is bounded by weighted Cauchy. The same argument applies to $L,L_0,q$ by $|L-L_0|=|T-T_0|$.

Take $F=(X-\bar X)/B$ in (3). It has $F'=T$ and $\|F\|_2\le\|T\|_2\le k$ by the period-$2\pi$ mean-zero inequality. Thus $p\ge k^{-1}-.00317\sqrt{3.12}>.9943$. For $L$ take the periodic mean-zero primitive of $L-\bar L$. Its norm is at most $\|L-\bar L\|_2$, so
$$
 \|X_s-\overline{X_s}\|_2
   \le \sqrt{(Bk^2/R)^2-.9943^2}+.00317\sqrt{3.12}+.00001 < .196 .
$$
If the radicand is negative the hypotheses were impossible already. This proves (1).
