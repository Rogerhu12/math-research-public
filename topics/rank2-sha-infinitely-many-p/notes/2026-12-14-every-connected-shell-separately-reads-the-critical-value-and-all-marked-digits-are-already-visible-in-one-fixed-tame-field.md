# Every connected shell separately reads the critical value and all marked digits are already visible in one fixed tame field

Use the [original $x$-kernel](2026-12-13-the-nonzero-connected-kernel-alone-reads-the-original-critical-value-at-arbitrary-depth-and-the-entire-old-remainder-has-one-exponential-denominator.md) at every sufficiently large split study prime, without a ray restriction. Put $e=p-1$, $q=p^b$, $\alpha=\pi^b$, $x_p=\pi^p/t(\pi)$, and $L_p=\partial^eG(O)/e!$. At a genuine nonzero connected division point $T$ write
$$
 R_b(T)=e^{-1}\operatorname{Res}_T(\partial G)K_b\,dz,\qquad
                         L_T=\partial^eG(T)/e!.
$$
Let $S_{b,r}$ be the sum of $R_b(T)$ over the points of exact annihilator $(\pi^r)$ in the kernel. Then
$$
 \begin{aligned}
 S_{b,1}&\equiv(x_p-1)L_p+p^b e A_p\pmod{\pi^{b+1}},\\
 S_{b,r}&\equiv x_p^{\,r-1}(x_p-1)L_p\pmod{\pi^{b+1}}
                                     &&(2\le r\le b),                 \tag{1}\\
 A_p&=[z^{e-1}](\partial G)(z)\log(\sigma(z)\sqrt{x_E(z)}).
 \end{aligned}
$$
The flat coefficient defining $A_p$ is marked integral. For arbitrary $b$ the first-shell trace alone already recovers $L_p\bmod\pi^b$. Two successive first-shell readings satisfy
$$
          S_{b+1,1}-pS_{b,1}\equiv(1-p)(x_p-1)L_p\pmod{\pi^{b+2}}.   \tag{2}
$$
In particular $b=2$ in (2) gives the genuine four-digit usual-primary implication using two residues in one degree-$(p-1)$ tame field. The growing connected division fields from the full residue identity are unnecessary for this test.

On the principal ray of the [six-factor kernel](2026-12-14-a-connected-kernel-with-one-unit-logarithm-on-the-entire-first-layer-and-a-fixed-old-remainder-after-one-common-scaling.md) there is also a finite exact characteristic-zero recovery of $L_p$ using that same first field. It is given at the end.

## Integral jets and the different

Let $U$ be the completion of the maximal unramified extension. Via the ordinary formal trivialization the local field obtained by adjoining the $r$th connected layer to $U$ is $U(\mu_{p^r})$, totally ramified of degree $E_r=e p^{r-1}$. Its different has normalized valuation $r-1/e$, from the derivative of the cyclotomic polynomial. A primitive $T$ has integral formal parameter $t(T)$ of valuation $1/E_r$. Its $U$-trace is the full primitive shell sum since all entries are equivariant. If $v(y)\ge a$ there then
$$
                         v(\operatorname{Tr} y)\ge\lfloor a+r-1/e\rfloor .
$$
This follows from the defining trace dual of the valuation ring.

Write $B=\sigma_p\sqrt{x_E}$, $S(z)=\sigma(z)/z$. The integral equianharmonic sigma gives $B=1-15t^6+O(t^{12})$ in the ordinary parameter $t=-x_E/y_E$. All its positive coefficients are integral and it is a unit. At $T$, in the flat coordinate $u$ on $Y=Z-T$, the exact expression is
$$
 R_b(T)=e^{-1}[u^{e-1}](\partial G)(T+Y)\, B(T+Y)^{eq} S(\alpha u)^{-e}.
$$
All jets of $G(T+Y)$ and $B(T+Y)$ used here are integral: the invariant derivation preserves the integral formal functions, every factorial through $e$ is a unit, and $G$ is integral on this disk away from a fixed old set. The flat $S$ has integral coefficients through $e-1$ by the two short formal integrals in the original kernel calculation (its last possible nonzero degree in that range is $p-7$). Thus the last factor is $1\bmod\pi^{6b}$. The nonconstant coefficients through degree $e-1$ of $(B(T+Y)/B(T))^{eq}$ are divisible by $p^b$, by its truncated binomial expansion. It follows that
$$
                  R_b(T)=B(T)^{eq}L_T+p^b I_{b,T},\qquad I_{b,T}\text{ integral}.
$$
For $p$ sufficiently large $v(B(T)-1)=6/E_r$. In raising to the $p$th power, an initial valuation below $1/e$ is multiplied by $p$, and one above $1/e$ is increased by one. The successive valuations here stay strictly away from equality. Consequently
$$
                  v(B(T)^{eq}-1)=b-r+1+6/e .
$$
The trace bound gives valuation at least $b+1$ for the difference due to this constant multiplier. For $r\ge2$ it gives at least $b+r-1$ for the $p^b I_{b,T}$ term. Finally the old distribution law differentiated $e$ times gives $\sum_{\mathrm{prim}\ r} L_T=x_p^{r-1}(x_p-1)L_p$. This proves (1) for the deeper shells.

For $r=1$, reduce $I_{b,T}$ modulo the maximal ideal. The positive jet of $(B(T+Y)/B(T))^{eq}$ divided by $p^b$ reduces to $e\log(B(T+Y)/B(T))$: this is the ordinary finite logarithm and exponential calculation in a nilpotent jet of degree below $p$. Also $T$ specializes to $O$ and $B(T)\equiv1$, so the residue of $I_{b,T}$ is exactly that of $A_p$. Summing the $e$ conjugates gives $e A_p\bmod\pi$ in the unramified base. This proves the first line of (1), and applying it at both depths gives (2). Each $S_{b,1}$ is the trace of a *single* rational residue at any one chosen primitive $T\in E[\pi]$. Over the original completion this point likewise generates a totally ramified degree-$e$ field: its valuation forces degree at least $e$ and its orbit has at most $e$ elements.

## A finite exact inversion on the calibrated ray

For the six-factor kernel, or its [supplement with sharp total residue](2026-12-14-the-full-connected-residue-sum-has-exact-valuation-at-every-depth-on-one-positive-density-set-of-study-primes.md), let $C$ be the fixed common value of the numerator unit $V$ on the first shell. Write $S^*_{b,1}$ for its actual first-shell trace. There is a polynomial $P_p(A,B)$ over $K$ supported on $i+6j\le e-1$ such that
$$
 C^{-p^{b-1}} S^*_{b,1}=P_p(p^{b-1},\pi^{6b}),\qquad
                           P_p(0,0)=(\pi^p-1)L_p.                    \tag{3}
$$
Indeed the nonconstant jet of $(V(T+Y)/C)^{p^{b-1}}$ through $u^{e-1}$ is polynomial in $p^{b-1}$, with coefficient of $u^l$ of degree at most $l$. Its entries are algebraic by the positive logarithmic derivatives at $T$ calculated in the six-factor construction. The second multiplier $S(\pi^b u)^{-e}$ has only powers $u^{6j}$, each carrying $\pi^{6bj}$. These bounds multiply to the asserted Newton support. Equivariance and the full shell sum put every coefficient in $K$. Specializing both variables to zero leaves the trace of $L_T$.

Let $E_{\rm sh}$ send a sequence indexed by $b$ to its one-step shift. Apply
$$
 \prod_{\substack{i,j\ge0\\1\le i+6j\le e-1}}
       \frac{E_{\rm sh}-p^i\pi^{6j}}{1-p^i\pi^{6j}}
$$
to the left side of (3) and evaluate at $b=1$. This gives precisely $(\pi^p-1)L_p$. All the displayed denominators are marked units. The calculation uses finitely many exact algebraic first-shell readings at each $p$ and its largest field for the moving division point remains the first connected layer. The recovery itself yields no upper bound for $v_\pi(L_p)$.
