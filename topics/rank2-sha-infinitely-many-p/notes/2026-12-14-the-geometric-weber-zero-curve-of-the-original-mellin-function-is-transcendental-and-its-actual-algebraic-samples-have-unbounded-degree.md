# The geometric Weber zero curve of the original Mellin function is transcendental and its actual algebraic samples have unbounded degree

For every sufficiently large ordinary marked $p$ the actual geometric Weber zero $s_p(X)\in X^2\mathbf Z_p[[X]]$ of [the original two-variable Mellin function](2026-12-14-an-integral-weber-zero-curve-over-the-marked-base-field-and-one-fixed-division-shell-on-the-actual-critical-zeros-converging-to-the-native-quadratic-coefficient.md) is transcendental over $\mathbf C_p(X)$. Both its algebraic values at $X_j=(1+p)^{(p-1)p^j}-1$ and the corresponding zero coordinates of the undepleted derivatives have degrees tending to infinity with $j$.

There is also a lower bound uniform in the study prime for the genuine undepleted samples. For $n_j=(p-1)p^j$ let $\tilde s_{n_j}$ be the unique original Weber root of $\partial^{n_j}G$ in the marked residue disk. Then
$$
 [\mathbf Q(\tilde s_{n_j}):\mathbf Q]\gg_G
       \frac{(j+1)\log p}{\log\bigl(2+(j+1)\log p\bigr)} .
 \tag{1}
$$
At $j=0$ this concerns precisely the one algebraic zero whose division norm [recovers the four-digit usual-primary test](2026-12-14-the-unique-weber-zero-of-the-genuine-critical-derivative-and-one-connected-norm-whose-first-unit-digit-recovers-the-original-central-test.md). In particular this specific zero leaves every bounded-degree collection as the study prime grows.

## Degree of a torsion-center zero

Fix the old field $F$ of the height theorem. If $Z$ is a nonzero derivative zero specializing to $O$ at the marked place, write $s=x(Z)^{-3}$ and $d=[F(Z):\mathbf Q]$. At that place the curve has good reduction and
$$
                         \lambda_\pi(Z)=v_\pi(s)\log p/6 .
$$
The total possible negative contribution to the height at other places is bounded by a constant depending only on $E$, by the canonical local height decomposition. The absolute weight of the marked place of $F(Z)$ is at least $1/d$. Combining this with the [individual degree bound on canonical height](2026-12-14-a-degree-bound-for-the-height-of-each-genuine-critical-zero-and-finiteness-through-all-weights-near-any-fixed-mordell-weil-span.md) gives
$$
               v_\pi(s)\log p\le 6d\,(\tfrac12\log d+O_{G,F}(1)).
 \tag{2}
$$
Since the map $x^{-3}$ has degree six, $d\le 6[F:\mathbf Q][\mathbf Q(s):\mathbf Q]$.

The original rank-two vanishing gives $v_\pi(s_p(X_j))\ge2(j+1)$, and the Euler comparison gives $v_\pi(\tilde s_{n_j}-s_p(X_j))\ge n_j$. Thus $v_\pi(\tilde s_{n_j})\ge2(j+1)$. These roots are nonzero for all sufficiently large $n_j$: at $O$ the six closest old poles have a common nonzero sum in the invariant derivative whenever $6\mid n_j$, with exponentially smaller contributions from the remaining poles. Explicitly the closest sites are the six unit multiples of $\Omega/90$, and six-unit invariance sends the residue at $P$ to $\epsilon r_P$ at $\epsilon P$. For $6\mid n_j$ their terms $r_P(-P)^{-n_j-1}$ add. This is the original pole normalization used in [the real angular window](2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md). Substitution into (2) proves (1).

## The algebraic values of the analytic zero curve

Now keep $p$ fixed. The Euler-depleted spatial source
$$
             H_p(Z)=G(Z)-(\bar\pi t(\pi))^{-1}G([\pi]Z)
$$
is a fixed rational function as $j$ varies. It has a simple torsion pole: take a preimage of an old pole under $[\pi]$ with order divisible by $p$. Such a lift is away from the original old support and the isogeny is étale in characteristic zero. Thus the individual degree-height estimate applies to every derivative of this fixed $H_p$ with a constant that may depend on $p$. Its distinguished zero for the derivative of order $n_j$ is exactly $s_p(X_j)$. That value is nonzero because the derivative at $O$ is $(1-\pi^{n_j}/(\bar\pi t(\pi)))\partial^{n_j}G(O)$, and $s_p(X_j)\to0$. Applying (2) to $H_p$ shows that the degrees of these values also tend to infinity, with a lower bound $\gg_{G,p}(j+1)/\log(j+2)$.

Suppose there were a polynomial relation over $\mathbf C_p$ between $X$ and $s_p(X)$. Its monomials give a finite list and a nonzero vector in the common kernel of the evaluation rows at $(X_j,s_p(X_j))$. All entries of those rows are algebraic. The row span has a finite basis, so extension of scalars preserves its rank. There is consequently a nonzero polynomial $P(X,Y)\in\overline{\mathbf Q}[X,Y]$ on the same monomials vanishing at every one of those pairs. Its coefficients generate one fixed number field. Outside finitely many exceptional $X_j$ its specialization is a nonzero polynomial in $Y$, and $X_j$ is rational. This bounds the absolute degrees of all corresponding $s_p(X_j)$ by a constant, contradicting the preceding estimate. This proves the transcendence claim. It leaves open the value of the first allowed coefficient $[X^2]s_p$ for infinitely many distinct primes.
