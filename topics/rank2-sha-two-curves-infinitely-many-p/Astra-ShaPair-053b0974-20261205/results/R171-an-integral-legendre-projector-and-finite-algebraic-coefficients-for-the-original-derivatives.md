# A fixed integral Legendre projector and finite algebraic coefficients for the original derivatives

For the two sources retain the simultaneous split study ray of the fixed Gaussian cusp formula. In particular $p=1\bmod4$ and both primary Gaussian roots are $1\bmod 2\ell_i$ for $\ell_1=137,\ell_2=73$. Use the common fine curve $X=X_1(N_0)$, $N_0=4\cdot137\cdot73$, the original common section $h$ and the finite list $Z_\nu$ of the all-moments theorem. Use $\kappa=(2\sqrt2\,i)^{-1}$. All coefficient fields, cusp scalings, signs and old levels in the construction below are fixed before $p$.

## The Legendre cover and its original marks

Take the modular curve for $\Gamma_1(N_0)\cap\Gamma(2)$, over a fixed field containing the required level marks, with its finite map $\phi$ to $X$. This is a choice of full ordered 2-marking compatible with the 2-point already specified by $\Gamma_1(N_0)$. The degree is two: reduction of $\Gamma_1(N_0)$ modulo two has image the upper unipotent subgroup of order two. The map is étale on the smooth noncuspidal locus at the good primes. Put $\widetilde h=\phi^*h/2$ and pull back all $Z_\nu$ and the original tangents. The complete residues over an old point recover its original coefficient by this degree normalization. In particular every ordinary pole remains simple. At cusps use the effective widths on the cover. No isogeny or new old-character projection is applied to either source.

Write $x$ for the modular lambda function of the full ordered 2-marking. It is a regular function on the noncuspidal locus and has poles only at cusps. The argument uses no finiteness of the noncuspidal locus over $\mathbf A^1_x$. At each original ordinary pole and all its conjugate lifts, $j_0$ is a Gaussian CM algebraic integer and
$$
             256(1-x+x^2)^3-j_0 x^2(1-x)^2=0 .
$$
With $A_0=256$, every $z_i=A_0x_i$ is an algebraic integer, by the monic equation obtained after replacing $x$ by $z/A_0$ and clearing the leading coefficient. Let $T(Z)\in\mathbf Z[Z]$ be the monic squarefree product over the finite Galois closure of this set of values; include the six Legendre transforms if needed. The common marks lie above $z=A_0x$ with $T(z)=0$. For large allowed primes every curve with one of these labels has ordinary reduction. We exclude the finitely many collisions with the cusps and all the fixed bad reductions. One can include the six labels of $j=1728$ if the set is empty.

For all integers $m\ge0$ define integral polynomials and an integral scalar
$$
\begin{split}
 H_m(Z)&=\sum_{v=0}^m\binom mv^2 A_0^{m-v}Z^v,\\
 L_m&=\text{multiplication by }H_m\text{ on }\mathbf Z[Z]/T(Z),\\
 c_m&=\det L_m,\qquad u_m=\operatorname{adj}(L_m)\cdot1,\qquad
 C_m(Z)=H_m(Z)u_m(Z).
\end{split}                                                           \tag{1}
$$
Take the representatives $u_m$ of degree less than $\deg T$ in the power basis. Then $C_m\equiv c_m\bmod T$ over the integers. This pays a *common scalar at every individual mark in characteristic zero*. There is no need to divide the original summands by different Hasse values. The generating series for $H_m$ is
$$
 \sum_{m\ge0} H_m(Z)t^m=\bigl(1-2(A_0+Z)t+(A_0-Z)^2t^2\bigr)^{-1/2}.
$$
For instance, take the constant term in $v$ of $(1+v)^m(A_0+Z/v)^m$ and sum geometrically. Equivalently these polynomials obey the Legendre three-term recurrence with coefficients $(2m+1)(A_0+Z)$ and $-m(A_0-Z)^2$ for $(m+1)H_{m+1}$. The fixed original conductor enters the adjugate through a matrix of fixed size.

At $m=(p-1)/2$ the roots of $H_m(A_0x)$ in the open Legendre line are precisely the supersingular labels modulo $p$. Indeed the Hasse coefficient of the Weierstrass model is
$$
 [X^{p-1}]\{X(X-1)(X-x)\}^{(p-1)/2}
          =(-1)^m \sum_{v=0}^m\binom mv^2 x^v .
$$
For the coefficient test, write $dX/Y=Y^{-p}(X(X-1)(X-x))^{(p-1)/2}dX$; the only term retained by Cartier has degree $p-1$. Thus its vanishing is invariant under any twist or change of differential. The factor $A_0^m$ is a $p$-unit. Consequently $c_m$ is also a $p$-unit, since the reduction of $H_m$ is invertible modulo $T$ at these ordinary marks. For each supersingular disk $C_m(z)$ belongs to $(p,\tau)$ at the zero of the Hasse lift, where $\tau$ is a parameter centered at that zero.

## A finite algebraic array with the actual ordinary endpoints

For row $i$, put $\delta=\delta_i$, $\mathcal L^\vee=(2\bar\delta)^{-1}\mathbf Z[i]$. For each cusp let $c_\gamma$ be the finite Weil row of the original level $4\ell_i$ at the chosen scaling, now pulled back to the common cover. Explicitly the original row on $\mathcal L^\vee/\delta\mathbf Z[i]$ is $\frac14(\mu\bmod\delta\mid\ell_i)$ on integral classes and zero otherwise. Apply the finite matrices $T_{\mu\nu}=\mathbf1_{\mu=\nu}e(N\mu)$ and $S_{\mu\nu}=(-i)/(2\ell_i)e(-2\operatorname{Re}(\bar\mu\nu))$ along the scaling word. The slash expansions use the Tate differential and the common parameter $q^{1/N_0}$; the residue width $w_c$ is that of the cover cusp. For $2m\equiv0\bmod4$ the powers $z'^{\,2mj}$ and $\bar z'{}^{\,2mj}$ have the same finite transformation at all $j$. This follows by Poisson summation of a harmonic homogeneous polynomial: in the weight $1+2mj$ slash the factor for $S$ is independent of these degrees divisible by four. The even rows also make the two choices of sign in the Fourier kernel agree. In particular there is no cutoff-dependent finite character or lattice denominator.

For $n,k\ge1$ put
$$
 P_{n,k}(X)=X^k\sum_{r=1}^n (X-1)^r
               \sum_{v=1}^r\binom{-k}{r-v}\frac{(-1)^{v-1}}v .
$$
For any such $P$, or for $P(X)=X$, write
$$
 \Theta_{i,c}(m,P)=\sum_{0\ne z'\in\mathcal L^\vee}c_\gamma(z')
    \big(P(\bar z'{}^{\,2m})-P(z'^{\,2m})\big)q^{N z'} .
$$
Define the array of algebraic numbers
$$
 \mathcal B_{i,\nu}(m,n,k,l)=
    \sum_c w_c\,\operatorname{CT}
    \left(\widetilde h_c(Z_\nu)_c C_m(z_c)^l\,\Theta_{i,c}(m,P_{n,k})\right),
       \qquad z_c=A_0x_c.                                             \tag{2}
$$
Define $\mathcal B^1_{i,\nu}(m)$ by using $l=1$ and $P(X)=X$ in the same formula. The $\Theta$ notation here denotes a finite sum of harmonic-weight expansions, used in the fixed cusp frames; their sum is not asserted to have one weight in characteristic zero. The other factors in (2), apart from $\widetilde h$, are genuine functions of weight zero. Every constant term requires only finitely many lattice points.

For $a\ge1$ take the indices of the linear-pole approximation:
$$
 n=a+\lfloor\log_p(2a+2)\rfloor,\quad
 k=\left\lceil\frac{a+1+\lfloor\log_p n\rfloor}{p-1}\right\rceil,\quad
 N_a=n+k,\qquad l=N_a+a-1.
$$
Then, with $m=(p-1)/2$ and the given study embedding,
$$
 \mathcal B_{i,\nu}(m,n,k,l)
  \equiv -c_m^l\,(p-1)\log_p(1+p)\,M'_{d_i}(0)/\kappa\pmod {p^{a+1}}. \tag{3}
$$
At the first digit a single sequence already gives
$$
 \mathcal B^1_{i,\nu}(m)
  \equiv -c_m\,(p-1)\log_p(1+p)\,M'_{d_i}(0)/\kappa\pmod {p^2}.        \tag{4}
$$
In particular the vanishing of (2) to the displayed precision is equivalent to divisibility of the original derivative by $p^a$.

To prove the cusp comparison let $t_p=(p-1)\log_p(1+p)$. For a Gaussian unit at the chosen place, expansion of $X^{-k}\log X$ at $X=1$ gives $P_{n,k}(z'^{p-1})\equiv t_p\ell_p(z')\bmod p^{a+1}$, where $\ell_p=\log_p/\log_p(1+p)$. Indeed the coefficient at $(X-1)^r$ has valuation at least $-\lfloor\log_p r\rfloor$; the omitted terms have valuation at least $a+1$. At a nonunit the factor $X^k$ instead gives valuation at least $k(p-1)-\lfloor\log_p n\rfloor\ge a+1$. These estimates apply to the fractional lattice since its denominators are prime to $p$. Thus $\Theta_{i,c}(m,P_{n,k})\equiv t_p (D_i)_c\bmod p^{a+1}$. To verify specifically the ordinary endpoint, group each norm of $p$-valuation $e$ into strings $\pi^j\bar\pi^{e-j}z''$, $0\le j\le e$, with $p\nmid Nz''$. Both primary multipliers act trivially on the finite labels on this ray. For $e>0$ precisely the two unit-side endpoints survive, giving $t_p\ell_p(\bar z''/z'')$. For $e=0$ the same difference of logarithms follows immediately. This is the true stabilized tangent, not the full unweighted string. No level-one Eisenstein series or its logarithm has been inserted in the cusp expansion. For (4), $X-1$ on a unit gives the same logarithm modulo $p^2$ and on a nonunit it gives $-1\bmod p^2$. The numbers of the nonunit terms on the two sides agree with their finite coefficients, string by string. Their constants cancel, and replacing $X-1$ by $X$ does not change the difference. The point zero never contributes.

Now take the complete cusp residues of $\operatorname{KS}(\widetilde h\,Z_\nu C_m(z)^l R_{p,a})$, where $R_{p,a}$ is the genuine weight-one section representing the original tangent modulo $p^a$ with poles of order at most $N_a$ at the Hasse lifts. At an ordinary pole its scalar multiplier is exactly $c_m^l$. At every supersingular pole $(p,\tau)^{N_a+a-1}$ is zero in the integral length-$N_a$ jet ring modulo $p^a$. There are no other poles in the open curve. The residue theorem therefore gives (3), with the preceding congruence multiplied by the integral cusp factors. For (4) take the original simple-pole representative $N_i/A$ modulo $p$, for which one factor of $C_m$ suffices. This proof uses only the reduction of $H_m$ at supersingular labels, with no higher-precision replacement of the Hasse invariant by a hypergeometric truncation.

## Integrality and height

The values in (2) belong to a single fixed number field $F$. With constants depending only on the fixed sources and choices, they admit an integral multiple
$$
 \mathcal I_{i,\nu} =
  d_0\,\operatorname{lcm}(1,\ldots,n)\,D_0^{\,2m(n+k)}
       \mathcal B_{i,\nu}(m,n,k,l)\ \in\mathcal O_F,                    \tag{5}
$$
where $D_0,d_0$ are positive fixed integers. For (4) omit the least common multiple and use $D_0^{2m}$. At every embedding,
$$
 \log^+|\mathcal I_{i,\nu}|
  \ll (m+1)l+(k+n+1)\log(2+k+n)
           +m(n+k)\log(2+(m+1)l).                                    \tag{6}
$$
Indeed the fixed cusp series of $\widetilde h Z_\nu$ have a common denominator after shifting away their fixed cusp poles. Multiply first by the fixed level-one CM divisor denominator and a fixed power of $\Delta$ so the form is holomorphic; use bounded denominators at the fixed congruence level, then divide by these series, whose first nonzero coefficients are one. The six expansions of $z=A_0x$ are integral Laurent series at every cusp after harmless fixed roots of unity. This follows from the classical product $\lambda=16 q^{1/2}\prod_{j\ge1}((1+q^j)/(1+q^{j-1/2}))^8$ and the six transforms under permuting the 2-labels. At a pole the denominator from the leading coefficient of $\lambda$ is just 16, cleared by $A_0$. Fixed finite Weil coefficients have one common denominator. Take $D_0$ divisible by $2\ell_i$ for both curves to clear all lattice denominators in the largest power. The coefficients of $P_{n,k}$ have denominators dividing the indicated least common multiple; old lattice powers and the exponent $l$ add no varying odd denominator to (5).

For the archimedean bound, in coefficient norm $\|H_m\|_1\le(\sqrt{A_0}+1)^{2m}$. Substitute the fixed integral companion matrix of $T$: its powers give $\log^+\|L_m\|=O(m+1)$, and the fixed-size determinant and adjugate give the same bound on $|c_m|,\|u_m\|_1$. Fix a small circle in each cusp parameter avoiding interior poles, at every embedding. On it the supremum norm of the multiplier in (2) is $\exp(O((m+1)l))$. Its pole order in $q^{1/N_0}$ is $O(1+(m+1)l)$. Hence the positive Gaussian terms needed have $|z'|\ll\sqrt{1+(m+1)l}$, with at most polynomially many terms. The coefficients of $P_{n,k}$ after clearing their denominator have log size $O((k+n+1)\log(2+k+n))$ by the displayed binomial sum. Cauchy's coefficient bound on the fixed circles proves (6), including the fixed powers in (5). If $p\le n$ the least common multiple itself contributes $\lfloor\log_p n\rfloor$ to the valuation of (5); (3) concerns the unscaled array.

For the required choices $m=(p-1)/2$, $n+k=O(a)$, $l=O(a)$, the bound is $O(ap\log(2+ap))$. The moving logarithm column and the separate ordinary substitution have both been removed from the finite right-hand test. Different study primes still select different entries of this one fixed algebraic array. The congruences above do not give a nonzero integer of bounded height simultaneously divisible to these depths by all the selected primes.
