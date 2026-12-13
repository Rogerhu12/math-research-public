# One moving chord recovers the exact Miller radical and fixed coordinate derivatives recover arbitrarily many simultaneous conductor digits

On $A:y^2=x^3+225$ put $\omega=dx/(2y)$ and let $D$ be its dual invariant derivation. Fix an odd $N=p^b$ and a nontrivial character $\chi$ of $A[N]$. We use the simple-pole section $s=s_\chi$, normalized to have principal part $1/z$ at $O$ for $dz=\omega$, and its label $S\in A[N]\setminus\{O\}$. Write
$$
 R_f(Z)=\sum_{h\in A[N]}\chi(h)f(Z+h),\qquad
 B_T(Z)=\frac{y(Z)+y(T)}{x(Z)-x(T)} .
$$
The full division fiber has a degree-two rational test for its exact simple-pole section. For every $T\in A[N]$ with $\chi(T)\ne1$,
$$
                        R_{B_T}(Z)=(\chi(T)-1)s(Z).                       \tag{1}
$$
The two coefficients $x(T),y(T)$ of this moving chord have bounded absolute logarithmic heights depending only on $A$. Moreover, a different test using just the first $m$ fixed coordinate derivatives recovers the ratio of these sections to $mb$ digits at both study places, for every $m\ge1$.

## Exact extraction

The chord has principal parts $-1/z$ at $O$ and $1/(z-z_T)$ at $T$. For the second assertion use $Dx(T)=2y(T)\ne0$, since $T$ is nonzero of odd order. The apparent pole at $-T$ is removable. The only terms contributing a pole to $R_{B_T}$ at $O$ are indexed by $0,T$ and their coefficients add to $\chi(T)-1$. Translation gives all other principal parts, and the difference in (1) is a holomorphic function transforming by the nontrivial character $\chi^{-1}$. This proves (1). The bound on the coordinate heights follows from the bounded difference between $h(x(P))/2$ and the canonical height and from $y^2=x^3+225$. Taking $\chi(T)$ of the full order $d$ of $\chi$ gives $v_p(\chi(T)-1)=1/\varphi(d)$ with $v_p(p)=1$.

For $[N]Q=Y$ and an old torsion translation $U$, put $W=Y+[N]U$, $W_0=[N]U$. Whenever $W,W_0$ avoid $O,S$, (1) gives
$$
 \frac{R_{B_T}(Q+U)}{R_{B_T}(U)}
    =\beta:=\frac{s(Q+U)}{s(U)},\qquad
 \beta^N=\frac{M_S(W)}{M_S(W_0)},                                      \tag{2}
$$
where $\operatorname{div}M_S=N([S]-[O])$. The simple-pole section and its divisor are constructed in the [two-coordinate Fourier comparison](2026-12-13-a-degree-two-correction-to-the-genuine-fourier-radical-and-two-conductor-lengths-of-simultaneous-miller-precision.md). The second pole of the chord permits the exact identity. If $f$ has poles only at $O$, the residue of $f\omega$ there is zero by the residue theorem. At $O$ the differential $R_f\omega$ then has zero residue too. Hence no constant linear combination of such one-pole resolvents equals $s$ as a rational function.

## Approximation with fixed coordinate functions

Let $c=c_S$ be the completed zeta constant in the two-coordinate comparison. Thus $Ds/(Ns)=B_S([N]Z)-c$ and $R_x=-Ds$. Define rational functions on the base curve by
$$
 P_0=1,\qquad P_{m+1}=DP_m+B_S P_m .
$$
By the chain rule $(D_Z/N+c)^m s=P_m([N]Z)s$. The first terms are
$$
 P_1=B_S,\qquad P_2=2x+x(S).
$$
The second follows by inserting $Dx=2y,Dy=3x^2$ in $DB_S+B_S^2$. With
$$
 {\cal R}_m=\sum_{j=1}^m {m\choose j}(Nc)^{m-j}R_{D^{j-1}x}
$$
the binomial theorem gives the exact formula
$$
               {\cal R}_m(Z)=N^m\big(c^m-P_m([N]Z)\big)s(Z).             \tag{3}
$$
In particular $\mathcal R_2=2(NcR_x+R_y)$. At all good primes different from $p$ the coefficient $Nc$ is integral, and at the study places it is a unit when $\chi$ is primitive on both lines.

Take both restrictions of $\chi$ primitive and use the fixed ray and old translation for the [full ordinary division fiber](2026-12-13-the-exact-valuations-of-every-two-sided-fourier-coefficient-of-the-full-original-ordinary-division-fiber.md). For either study place and any extension one has $v_p(c)=-b$. The reductions of $W,W_0$ have an old prime component and avoid $O,\pm S$. The chord is integral on their residue neighborhoods, where the invariant derivation preserves integral regular functions on the smooth model. It follows by induction that $P_m(W),P_m(W_0)$ are integral for every $m$, without a restriction on $m$. The same proof applies to any other numerator giving these reductions. Dividing (3) at the two arguments proves
$$
 \frac{{\cal R}_m(Q+U)}{{\cal R}_m(U)}\,\beta^{-1}\in 1+p^{mb}{\cal O},
 \qquad
 \left(\frac{{\cal R}_m(Q+U)}{{\cal R}_m(U)}\right)^N
       \frac{M_S(W_0)}{M_S(W)}\in 1+p^{(m+1)b}{\cal O}.
$$
The last step uses the binomial estimate for the $p$-th power on $1+p^k{\cal O}$ for integer $k\ge1$, iterated $b$ times. Both statements hold above $\pi,\bar\pi$. They recover a radical on the actual fiber regardless of whether its translation character on the Galois group of that fiber is nontrivial.
