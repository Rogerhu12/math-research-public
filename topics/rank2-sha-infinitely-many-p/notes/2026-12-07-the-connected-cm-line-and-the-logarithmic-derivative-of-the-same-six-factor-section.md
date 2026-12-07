# The connected CM line and the logarithmic derivative of the same six-factor section

Fix a split good $p>35$ and the study place $\pi$, with $p=\pi b$, $\kappa=\pi/b$ and $\log_p p=0$. Let $S$ be the R295 original section, $A(T)$ its true Amice transform, $\Omega$ its ordinary period, and $\beta$ the corresponding formal isomorphism. Put $A^\circ=A-b^{-1}A\circ[\kappa]$ for the transform on $\mathbf Z_p^\times$, $[a](T)=(1+T)^a-1$, and $d=\log_p(1+p)$.

At the study place the [conditional-mean formula](2026-12-07-nonvanishing-of-the-original-conditional-mean-logarithmic-trace-at-every-division-level.md) sums on the étale line $E[b^n]$ and has error in $p^{2n}\mathcal O$. There is a second formula on the connected line $E[\pi^n]$. It uses the same global values $M(Q)$ of the normalized six-factor section and $Z(Q)$ of its invariant logarithmic derivative. Define, for $a=1$ or $b^{-1}$,
$$
 H_j(a)=\sum_{Q\in E[\pi^j]\ {\rm of\ exact\ order}\ p^j}
                 M([a]Q)\log_p Z(Q).
$$
Division by $b$ here acts on the connected kernel, where $b$ is invertible. Then
$$
 dJ_S +\sum_{j=1}^n H_j(1)-b^{-1}\sum_{j=1}^{n-1}H_j(b^{-1})
                       \ \in p^n\mathcal O.                                      \tag{1}
$$
The second sum runs only to $n-1$. No individual convergence of either partial sum is assumed. The congruence applies directly to their displayed difference.

## Removing the cyclotomic logarithm on the actual unit measure

For $P_\zeta=\beta(\zeta-1)$ the [Diamond calculation](2026-12-07-a-fourier-inverse-at-the-dyadic-mark-and-cyclotomic-logarithms-for-the-original-derivative.md) gives
$$
 dJ_S\equiv\sum_{\zeta\in\mu_{p^n}\setminus\{1\}}
       A^\circ(\zeta-1)\log_p(1-\zeta)\pmod{p^n}.
$$
We used evenness to remove the inversion in that formula. On the connected formal disk let $\mathcal Z(T)$ denote the invariant logarithmic derivative of $S$ evaluated at $\beta(T)$ and set $V(T)=\Omega T\mathcal Z(T)/6$. Since $A(T)=T^6$ times an integral unit and $\mathcal Z=\Omega^{-1}(1+T) A'/A$, one has $V\in1+T\mathcal O[[T]]$. By the connected sigma division identity the value $\mathcal Z(\zeta-1)$ at every nontrivial root is exactly $Z(P_\zeta)$.

Write $\phi$ for arithmetic Frobenius on $\mathcal O=\widehat{\mathbf Z_p^{\,\rm nr}}$. The series
$$
 B_V=\log V-p^{-1}(\phi\log V)\circ[p]
$$
is integral. Indeed $V^p/((\phi V)\circ[p])\in1+pT\mathcal O[[T]]$ by reduction, and the logarithm of this quotient belongs to $pT\mathcal O[[T]]$. On every fiber $\zeta^p=\xi$ the sum of $A^\circ(\zeta-1)$ is exactly zero since its measure is unit-supported. Hence
$$
 \sum_{\zeta\in\mu_{p^n}} A^\circ(\zeta-1)\log V(\zeta-1)
 =\sum_{\zeta\in\mu_{p^n}} (A^\circ B_V)(\zeta-1)\in p^n\mathcal O .
$$
The last sum is $p^n$ times the zero-cylinder mass of a bounded integral measure. Likewise the sum of $A^\circ$ on these roots is zero. Since $A^\circ(0)=0$, the identity
$\log_p(1-\zeta)=\log V(\zeta-1)-\log_p Z(P_\zeta)-\log_p(\Omega/6)$ on the nontrivial roots proves
$$
 dJ_S+\sum_{\zeta\ne1,\ \zeta^{p^n}=1} A^\circ(\zeta-1)\log_p Z(P_\zeta)
                          \in p^n\mathcal O.                                    \tag{2}
$$
The boundedness in this calculation is needed only after the displayed Frobenius difference.

## The norm and the shifted argument in (1)

For an integral unit series write $\mathcal N V$ for its Coleman norm, with
$$
  (\mathcal N V)([p](T))=\prod_{\eta^p=1}V(\eta(1+T)-1).
$$
For clarity $\mathcal O[[T]]$ is finite free of rank $p$ over $\mathcal O[[T']]$ via $T'=[p](T)$ by the monic distinguished equation $(1+T)^p-(1+T')=0$. The determinant of multiplication by $V$ is this norm. Reduction gives the purely inseparable extension $T'=T^p$, in which the norm of $\bar V$ is $\bar V(T)^p$. Thus $\mathcal N V\equiv\phi V\bmod p$ as series in $T'$ and
$$
 E(T')=\log((\mathcal N V)/(\phi V))(T')\in p\mathcal O[[T']].
$$
For $\xi\ne1$ the product of $\zeta-1$ over $\zeta^p=\xi$ is $\xi-1$ because $p$ is odd. Consequently
$$
 \sum_{\zeta^p=\xi}\log_p Z(P_\zeta)=
     \log_p((\phi\mathcal Z)(\xi-1))+E(\xi-1)+c ,
 \qquad c=p\log_p(6/\Omega)-\log_p(6/\phi\Omega).
$$
Multiply by $M(P_{\xi^{b^{-2}}})$. Its weight is the value of the integral series $A\circ[b^{-2}]$. Over $\xi\in\mu_{p^{n-1}}$ the contribution of $E$ belongs to $p^n\mathcal O$ by boundedness. The sum of the weights is zero: $b^{-2}$ permutes these roots and the original core's zero-cylinder mass is $b^{-(n-1)}A(0)=0$. At $\xi=1$ the weight is itself zero, so neither an undefined logarithm nor a missing constant enters. The same conventions also cover $n=1$.

Finally $\phi\beta=\beta\circ[b^{-1}]$ and $\mathcal Z$ is obtained from the algebraic invariant logarithmic derivative of the original section. Equivalently use $\mathcal Z=\Omega^{-1}(1+T)A'/A$ and $\phi\Omega=\Omega/b$. Thus $(\phi\mathcal Z)(\xi-1)=Z(P_{\xi^{b^{-1}}})$. Reindex $\xi\mapsto\xi^{b^{-1}}$ to see that the surviving lower-level term is $M([b^{-1}]Q)\log_p Z(Q)$. Expanding $A^\circ$ in (2), then breaking the nonzero kernels into primitive levels, now gives (1).

The working place is fixed throughout (1). For $a=1$ its individual connected trace is the logarithmic evaluation of the global tensor for the conjugate CM prime, multiplied by $\pi^j$. Thus (1) and the conditional-mean formula compare genuine traces on the two CM lines at the same logarithmic place. To conclude that $J_S$ is nonzero still requires a valuation below the corresponding error.
