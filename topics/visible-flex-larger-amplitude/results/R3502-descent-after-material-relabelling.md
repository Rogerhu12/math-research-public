# R3502. Descent survives polynomial changes of material labels

In R3470, in either chart, pull back the initial metric by **any** chart-preserving spatial diffeomorphism $T=(P,Q)$ piecewise polynomial in radius, real analytic in longitude on each open piece. Work on cells with real angle lifts, and require the union of such open cells to be dense. There is no degree restriction. At each positive native time there is still no constant relative eigenvalue on any open set.

Use the top rows of the initial immersion $X$. Its leading radial degrees $b$ on shoulder and disk are $25,47$. The degree-23 angular terms of the leading vector $B$ are $u\cos23q,v\sin23q$ horizontally with $uv(u^2-v^2)\ne0$. The shoulder vertical entry has nonzero harmonic 22. Disk $B$ contains just those two horizontal terms. Run 49160932959 contracts the last Chebyshev and Jacobi rows exactly as dyadics. Both higher groups vanish at zero. Modulo $1000000007$, before the common basis leading factors, the three shoulder entries are $359086549,928793043,788053417$ and the two disk ones $25381627,523138935$. Neither horizontal pair agrees up to sign. SHA-256 of the row report

    dad99862426d9472a1d5968ffab98923cc2b819361108c203145ad789724c983

 Thus $|B'|^2$ has nonzero harmonic 46. On the shoulder $|B\times B'|^2$ has nonzero harmonic 90, by squaring its frequency 45 coefficient (the frequency 46 cross product vanishes). On the disk it is a positive constant.

Write $Z=X(P,Q)$ and let $Y$ be the moving immersion. A constant eigenvalue $\lambda>0$ would imply
$$
 |\partial_rY\times\partial_qY|^2+\lambda^2|\partial_r Z\times\partial_q Z|^2
 =\lambda\sum_{i,j}(Y_{i,r}Z_{j,q}-Y_{i,q}Z_{j,r})^2.
$$
Continue the single-cell formula to all real $r$ at generic fixed $q$. Write $d=\deg P,e=\deg Q$ (zero for constant in $r$), $\delta=\deg\det DT$ and $a=59,119$ respectively. In square-root orders the first term has degree $2a-1$ or, for the disk with only one leading horizontal entry, $2a-2$ by R3470. For $d>0$ the second has order $(2b-1)d+\delta$ with squared leading factor a positive multiple of $|B\times B'|^2(Q)$. If $e=0$ choose generic $Q(q)$ using nonsingularity. For $e>0$ use subsequences $r\to+\infty$ with $Q$ equal to each prescribed angle modulo $2\pi$.

For $e\le1$ the right order is at most $a+bd+e-1$. For $d\le2$ this is below the first order and for $d\ge3$ below the second. Now suppose $e\ge2$ and write $A,C$ for the leading coefficients of $Y,Q$. The right square-root order is $a+bd+e-1$ unless $aAC'-eA'C=0$. This vector cannot vanish identically when $A\times A'\ne0$. In the exceptional disk case, if it vanishes, the next vertical row gives a nonzero vector by R3470's weighted Wronskian, so the order drops by exactly one. Indeed the derivatives passing through $P$ have order at most $a+bd-1$, and the leading part from $Q$ factors as the minors of $Y,Q$ times $X_q(P,Q)$. Thus the squared leading factor is a positive multiple of $|B'|^2(Q)$. If $d=0$ replace it by $|X_q(P,Q)|^2$ with nonconstant angular dependence for generic $P$ by the same leading coefficient test, and the second left order is then at most $e-1$. Here $P$ varies in $q$ by nonsingularity. In no case can the right factor equal the sum of the leading left factors of the same order, by their harmonics and positivity.

Apply R2942 to any positive peak below one localized to these frames. Keep the finite partition and symmetries of R3470. Spatially approximate the varying corrections **before** inverse relabelling, by composing the continuous-in-time variation with $T$ first. The R3470 approximation applies with $T$ continuous in spatial $C^2$ and uniformly invertible. This proves strict descent also after R3494. No cumulative decrease is claimed.
