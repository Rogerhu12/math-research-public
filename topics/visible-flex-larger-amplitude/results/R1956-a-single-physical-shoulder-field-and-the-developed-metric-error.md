# A scalar shoulder field with both Codazzi equations exact and a bound on the developed metric

**Status.** Proved for the marked Fermi shoulder of R1940 and its smooth nearby realizations. The computed global collars still have a transverse metric error.

Choose the actual initial marked shoulder once. The waist-normal coordinates are $(s,\theta)$, $0\le s\le L(\theta)$, with $g=ds^2+J^2d\theta^2$ and $J>0$. The same length, Jacobi factor and cap landing labels are used at every phase. All angular derivatives below hold $s$ fixed. Work on smooth pieces with their matching traces, or on the smooth version in R1952. All formulas extend to the cap graph from its inner side. They apply separately to both physical shoulders.

Write $k,m,b$ for the entries of the proposed shape operator in the orthonormal frame $\partial_s,J^{-1}\partial_\theta$. Supply the actual waist values of $m,b$ from the prescribed moving waist frame. Given just $k(s,\theta)$, integrate

$$
(J^2m)_s=J k_\theta,\qquad (Jb)_s=m_\theta+J_s k.
$$

Indeed $\nabla_s(J^{-1}\partial_\theta)=0$, $\nabla_{J^{-1}\partial_\theta}\partial_s=(J_s/J)J^{-1}\partial_\theta$. These give exactly the two Codazzi equations. The quadratures are sequential and use only $J>0$, including across a change of sign of $K=-J_{ss}/J$. Subtracting the fixed initial fields gives exactly the same *linear* integrals for their differences. At normalized latitude $u=s/L$, put $e=L'/L$. The angular derivative becomes $\partial_\theta|_u-ue\partial_u$. Integration by parts gives the first increment as $L\int_0^u Jk_\theta|_v\,dv-L'uJk+L'\int_0^u(J+vJ_v)k\,dv$. The second increment is $L\int_0^u m_\theta|_v\,dv-L'um+L'\int_0^u m\,dv+\int_0^u J_v k\,dv$.

Develop $F_s=T$, $T_s=kN$, $V_s=mN$ and $N_s=-kT-mV$ from the actual periodic waist position and orthonormal frame. At each ray the frame stays orthonormal. The developed positions are periodic whenever the input is. Let $\alpha=T_\theta\cdot V$, $\beta=T_\theta\cdot N$, $\gamma=V_\theta\cdot N$. Set $p=\alpha-J_s,v=\beta-Jm,w=\gamma-Jb$ and $d=J(kb-m^2-K)$. Commuting the two material derivatives and using the quadratures gives

$$
(p,v,w)_s=(mv-kw-d,-mp,kp).
$$

In particular the norm of this three-vector grows by at most $\int|d|ds$. Write $F_\theta-JV=aT+b_*V+cN$. Direct differentiation gives $(a,b_*,c)_s=(kc,p+mc,v-ka-mb_*)$. This second homogeneous system is again skew-symmetric. Consequently, with $E=(a,b_*,c)$ and $P=(p,v,w)$,

$$
|E(s)|\le |E(0)|+s|P(0)|+\int_0^s(s-r)|d(r)|\,dr .
$$

This bound has no curvature-dependent exponential. In the *initial orthonormal coframe* the developed columns are $T$ and $V+(aT+b_*V+cN)/J$. Thus the longitudinal Gram is exactly one, the mixed Gram is $a/J$, and the transverse Gram is $1+2b_*/J+|E|^2/J^2$. All three entries in operator norm differ from the identity by at most $2|E|/J+|E|^2/J^2$. At fixed $u$ the additional term $uL'T$ cancels in this same coframe. In particular, on this fixed metric and full phase range, vanishing initial errors and uniformly vanishing integrated Gauss residual suffice for uniform convergence of the actual metric. Matching the prescribed terminal position, frame and full shape form at the landing labels remains a separate requirement. Bounds on the realized curvature, all global normal balls and the closed seams are also needed before a new candidate inherits the target tube.

## Original full physical budgets

Each input is the literal workflow at the cited commit, path `.github/workflows/larger-6b811939-osc-frozen-metric.yml`. Both calculations restore the frozen R1920 bank. The two material-operator fits in run 48824796007 (commit `e3b7297539b5c27fc8fc491d1b72319d16713d9e`, sections 0/1, 12/14 steps) jointly varied their initial free shoulder. Independent maximum errors for the landing angle and the three entries were respectively $(.004777,.002609,.004773,.202865)$ and $(.005015,.002677,.004811,.191706)$, rounded upward. Independent sampled absolute principal curvatures exceeded $3.04$ in both. Omitted ZIP SHA256 in section order are `cc80ac6dbf3b5d65f8dffa6cc34c0033aaedcddb1878f6364d8d65187d4ca097` and `bca363aeb433489782c9bbdc3a9e6c0a5a01faaa1442e38aaf457eee090bb85a`.

The common-length frame shoot in run 48827374507 (commit `72780e4cbafcc47e540d7750cdd86358a3ca9386`, sections 0/1) used the original frozen initial surface. It varied $k,m$ separately, with $8/10$ Legendre controls per field, $9/13$ time nodes, $65/81$ rays and $10/13$ steps. Independent interleaved checks gave maximum position residuals $.003484/.012353$, frame residuals $.004449/.012823$ and $|F_\theta\cdot N|$ up to $.426586/.395044$. The third quantity exposes the incompatibility between neighboring rays left by endpoint fitting. The sampled curvature-constrained chord tests had minimum slack above $.00793/.00801$ in the tested directions. These are finite diagnostics. Omitted ZIP SHA256 are `6e5e5ad2167c5498d3529c56395e764b893e68dc788252784a96af015ea0ed44` and `a98aae66127da5db344413a4cf31468a000c8c2ab373b60e6eb05827edc71936`.
