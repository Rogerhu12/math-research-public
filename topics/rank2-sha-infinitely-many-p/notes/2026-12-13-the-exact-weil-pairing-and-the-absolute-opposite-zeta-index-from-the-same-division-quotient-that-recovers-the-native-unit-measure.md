# The exact Weil pairing and the absolute opposite zeta index from the same division quotient that recovers the native unit measure

On the original curve let $\alpha=\pi^b$ and $B=\Psi_\alpha/\Psi_{\bar\alpha}$ as in the [opposite pole construction](2026-12-13-the-original-four-digit-layer-on-pure-opposite-division-poles-with-no-old-calibration-and-an-exact-reciprocal-identity.md). For $T\in E[\bar\alpha]$ put $F_T(X)=B(X+T)/B(X)$. If $S\in E[\alpha]$, the mixed quotient is the perfect isogeny pairing
$$
       \frac{B(X+S+T)B(X)}{B(X+S)B(X+T)}
                        =e_{[\alpha]}(S,-\alpha T).                    \tag{1}
$$
The convention in (1) defines the isogeny pairing by translation of the rational trivialization of the pulled-back degree-zero divisor. In particular (1) is independent of $X$. At a nonzero old point $P$ and along the ray $\pi\equiv1\bmod2\cdot90^2$, all factors are defined and $B(P)=1$. The complete mixed matrix at $P$ is thus the actual Fourier matrix times the two true one-sided value arrays.

At the marked prime keep the integral ordinary coordinate $\iota$ with $z=\Omega_p\log(1+u)$. Choose a primitive $p^b$th root $\zeta$, put $S_b=\iota(\zeta-1)$ and define $k_T\bmod p^b$ by
$$
                    e_{[\alpha]}(S_b,-\alpha T)=\zeta^{k_T}.
$$
Then for every nonzero $T\in E[\bar\alpha]$ one has the absolute integral congruence
$$
                      \boxed{\ \Omega_p\,\alpha E_1^*([\alpha]T)
                                       \equiv k_T\pmod{p^b}\ }.         \tag{2}
$$
This gives the actual labelled discrete logarithm at every depth using the same division quotient that realizes the original ordinary jets. The coordinate choice and the chosen root occur on both sides of (2).

## The mixed divisor and the integral character

The divisor of $B$ is $E[\alpha]-E[\bar\alpha]$ with the common origin canceled. Translation by $T$ preserves the second divisor. Consequently
$$
               \operatorname{div}F_T=[\alpha]^*([-\alpha T]-[O]).
$$
The ratio $F_T(X+S)/F_T(X)$ is constant for $S\in\ker[\alpha]$. These constants form a character in $S$. Under descent by the quotient isogeny the character is the one attached to the degree-zero divisor $[-\alpha T]-[O]$ in the kernel of the dual isogeny. For completeness it is trivial only when that divisor is principal: if $F_T$ is translation invariant it descends to a function on the quotient with exactly the stated divisor, forcing $\alpha T=O$. Since $[\alpha]$ acts invertibly on $E[\bar\alpha]$, this gives $T=O$. Multiplicativity in $T$ follows also by writing $F_{T+T'}(X)=F_T(X+T')F_{T'}(X)$. Both groups have order $p^b$, proving perfectness and (1).

Take $P$ a fixed primitive old point of conductor ninety. Each of $B(X+P+T)$ and $B(X+P)$ is a unit on the marked residue disk at $O$: their horizontal zeros and poles cannot meet the nonzero old prime-to-$p$ component in the reduction, and the two division polynomials have generic vertical valuation zero. Thus
$$
             \frac{F_T(P+\iota(u))}{F_T(P)}\in\mathcal O[[u]]^\times .
$$
Its values at $\zeta^j-1$ are $(\zeta^j)^{k_T}$ by (1). Monic distinguished division therefore gives the exact integral transform congruence
$$
      F_T(P+\iota(u))/F_T(P)\equiv(1+u)^{k_T}
                            \pmod{(1+u)^{p^b}-1},                      \tag{3}
$$
where any nonnegative representative can be used. The difference of the first derivatives at zero is divisible by $p^b$. Its left derivative is $\Omega_p\partial\log F_T(P)$.

Write $A=\partial\log B$. By the two-isogeny logarithmic derivative formula,
$$
 A(X+T)-A(X)
   =\alpha\big(E_1^*([\alpha]X+[\alpha]T)-E_1^*([\alpha]X)\big).
$$
At $X=P$ the completed-zeta addition formula makes this $\alpha E_1^*([\alpha]T)$ plus $\alpha$ times an integral chord term. Indeed the old nonzero label and the nonzero pure étale label are integral and have distinct $x$-coordinates on reduction, so the chord has unit denominator. The marked valuation of $\alpha$ is $b$ and $\Omega_p$ is a unit, proving (2). This argument uses no unspecified unramified scaling of the discrete logarithm. In particular its reductions at primitive $T$ are units.

At $b=1$ the same difference has constant reduction as a rational function. The special-fiber divisor of $F_T$ is $p([-T]-[O])$, and its logarithmic derivative is regular in characteristic $p$, hence constant in the invariant differential. Its constant is congruent to $\Omega_p^{-1}k_T$ as above. Equivalently the nonzero constants satisfy $c^{p-1}=a_p\bmod p$ by $\partial^{p-1}(\partial\log f)=a_p\partial\log f-(\partial\log f)^p$.

## The original weighted tensor

On the indicated ray all old labels are fixed by $\alpha$ and $\bar\alpha$. With the genuine residues at $-P$ the exact identity of rational functions is
$$
 \begin{split}
 U_\alpha(X)&=\sum_P r_P\,\partial\log B(X+P)\\
             &=\alpha G([\alpha]X)-\bar\alpha G([\bar\alpha]X).
 \end{split}                                                          \tag{4}
$$
On the full mixed layer this separates as $\alpha G([\alpha]T)-\bar\alpha G([\bar\alpha]S)$ for $X=S+T$. The analogous identity for the $j$th invariant derivative has coefficients $\alpha^{j+1},\bar\alpha^{j+1}$ and $G$ replaced by $\partial^jG$. In the formal multiplicative coordinate the first term in (4) is supported on $p^b\mathbf Z_p$ as an Amice measure. The second is scaling by the marked unit $\bar\alpha$. Thus
$$
             M_{U_\alpha}(\ell)
                 =-\bar\alpha\langle\bar\alpha\rangle^\ell M_G(\ell)
                              \qquad(\ell\in\mathbf Z_p) .
$$
This identifies the entire unit branch with the old weighted division-logarithm row. At the level of the linearized multiplicative group, the common mixed-pairing factor of (1) disappears after taking the old tensor because $\sum r_P=0$. The automatic pairing nonvanishing for one label does not give nonvanishing of the native central derivative.
