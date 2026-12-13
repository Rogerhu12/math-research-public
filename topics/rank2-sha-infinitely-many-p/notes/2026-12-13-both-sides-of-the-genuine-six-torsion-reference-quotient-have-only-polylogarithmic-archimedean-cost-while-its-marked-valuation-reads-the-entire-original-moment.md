# Both sides of the genuine six-torsion reference quotient have only polylogarithmic archimedean cost while its marked valuation reads the entire original moment

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$ and a fixed rational normalization $G_0=kG$ of the original source. Set $\delta=2\sqrt{-3}$ and use the [single rational six-torsion reference](2026-12-13-all-base-field-torsion-divisor-logarithmic-derivatives-vanish-at-the-old-origin-while-one-rational-six-torsion-trace-is-a-unit-reference-at-every-ordinary-prime.md)
$$
 h(X)=\frac{x^3+900}{x^3-1800}.
$$
At the marked connected line of a large split $p$, let $S$ generate its first kernel and $\theta$ be its tautological tame character. Put
$$
  A_p=f\,\frac{\sum_{a\ne0}\theta(a)\partial h([a]S)}
                    {\sum_{a\ne0}\theta(a)\partial G_0([a]S)} .
$$
This nonzero element of $\mathbf Q(\mu_{p-1})$ has marked valuation precisely $-m$, the negative of the original positive-weight unit-moment valuation. There are absolute constants such that at every complex embedding
$$
        (\log p)^{-11}\ll |A_p|\ll(\log p)^{11}.                      \tag{1}
$$
The same bounds therefore hold for its reciprocal. These are bounds on all archimedean absolute values; external prime denominators are not estimated by (1).

For the rational mother sequence
$$
                   V_n=f\,\frac{\partial^{n-1}h(O)}
                                     {\partial^{n-1}G_0(O)},\qquad
                         n\equiv1\bmod6,\quad n\ge7 ,
$$
one has
$$
                  |V_n|\asymp (|\delta|/90)^n .                        \tag{2}
$$
At all large ordinary primes with $p-1\mid n-1$ its exact valuation is $-v_{\mathfrak p}(\partial^{n-1}G(O))$. At $n=(p-2)p^{b-1}+2$ it converges in the marked completion to $A_p$ as $b\to\infty$.

## A primitive single orbit at norm twelve

The six poles of $h$ are $\pm U-V$ with $U=(0,15)$ and $V$ nonzero two-torsion. The third-root CM unit fixes $U$, so its annihilator is $(\sqrt{-3})$, while each nonzero $V$ has annihilator $(2)$ because $2$ is inert. Thus the poles are precisely the primitive points of $E[\delta]$. The residue units group $(\mathcal O_K/\delta)^\times$ has order six and the reduction of $\mu_6$ maps isomorphically onto it: its order-three part is detected modulo two and its sign modulo $\sqrt{-3}$. Hence the six poles form a single free orbit of the six units. Since $h$ is unit-invariant, its residues at those six points transform by $u$. In the expression with translates $E_1^*(X+\Omega b/\delta)$, the coefficient row is therefore a nonzero constant times the multiplicative character $\alpha_0(b)$ whose value on a six-unit is that unit. The sum of residues is zero. The resulting elliptic function differs from $h$ by a constant only. This character is primitive at both old factors. For $G_0$ the identical description uses the original primitive $t$ at $f$ and its nonzero old normalization.

Consequently for each of these sources, denoted by $H$ with modulus $d=\delta$ or $f$, the positive derivative at $O$ of order $j\equiv0\bmod6$ is a nonzero fixed scalar times
$$
        j!(d/\Omega)^{j+1}\sum_{b\ne0}
                         \frac{\alpha_d(b)}{b^{j+1}},
$$
where the residue character is zero off the old units. The ideal Euler product after division by six is absolutely convergent, with magnitude bounded above and below uniformly in $j\ge6$. This follows from the norm exponent $(j+1)/2$ and $|\alpha_d|\le1$. It proves (2). The local statements follow from the global unit in the six-torsion reference theorem and the same connected Gauss-sum cancellation as in the [exact-denominator formula](2026-12-13-a-rational-sequence-with-exponential-real-decay-reads-the-exact-original-denominator-at-every-sufficiently-large-ordinary-prime-without-an-opposite-unit-assumption.md).

## A uniform estimate at the edge of absolute convergence

Use a generator of the connected ideal $\rho$ above $p$. At a compatible complex embedding, for any primitive $\chi$ matching the unit weight, the finite resolvent of $\partial H$ is a fixed nonzero old scale times
$$
           (d\rho)^2\,\xi_{d,\chi}\,L^{(d\rho)}(1,\lambda_{d,\chi}),
                   \qquad |\xi_{d,\chi}|=1,                          \tag{3}
$$
with the fixed period included in the old scale. Indeed the two CRT coordinates on numerator $b$ are its residues modulo $d$ and $\rho$, and the lattice kernel of the derivative is $b^{-2}$. The unitary ideal character away from $d\rho$ takes $(b)$ to $\alpha_d(b)\chi(b\bmod\rho)(|b|/b)^2$. Unit matching makes it independent of the generator. The common constant subtraction in the old Weierstrass derivative disappears when summing the nontrivial old row; radial continuation yields (3). Every complex embedding of the fixed marked reading either preserves both old and study orientations or conjugates both simultaneously. Replacing primitive torsion generators contributes only a unit phase. Thus it suffices to bound these two imprimitive $L$-values, whose scale in (3) is a fixed factor times $p$ in either source.

Here is an elementary bound uniform in the character. For $\lambda=\lambda_{d,\chi}$ or its square, use the same old and new depleted ideal series. Its partial sums on ideals of norm $\le X$ are
$$
                        O(p+\sqrt{pX}) .                              \tag{4}
$$
To see this, unfold to the planar lattice with the CRT residue weight and a nonzero angular factor of fixed integer frequency $2$ or $4$. In each residue class of the lattice $d\rho\mathcal O_K$ the angular integral over the centered disc is zero. With mesh $\asymp\sqrt p$, the disc boundary meets $O(1+\sqrt{X/p})$ fundamental cells. Away from the origin the angular gradient is $O(1/|z|)$; comparing cell values to their averages and summing over annuli gives another $O(1+\sqrt{X/p})$ in the class. The boundedly many cells near the origin cause no problem. There are $O(p)$ residue classes. This establishes (4) even for the squared character when its finite part is imprimitive.

Splitting at $X=p^2$, partial summation using (4) bounds the tails and their derivatives uniformly for $1\le s\le2$. The initial terms after taking absolute values give $O(\log p)$ for the series and $O((\log p)^2)$ for its derivative, by counting ideals in discs or the simple pole of $\zeta_K$. For $s=1+\varepsilon>1$, positivity of $3+4\cos u+\cos(2u)$ in the Euler products gives
$$
 1\le \zeta_K^{(d\rho)}(s)^3 |L^{(d\rho)}(s,\lambda)|^4
                                   |L^{(d\rho)}(s,\lambda^2)| .
$$
The incomplete zeta is $O(\varepsilon^{-1})$ and the last $L$-value is $O(\log p)$. Taking $\varepsilon=(\log p)^{-12}$ gives a lower bound $\gg(\log p)^{-37/4}$ for the middle $L$-value before its fourth power. Its change down to $s=1$ is $O((\log p)^{-10})$ by the derivative estimate. It follows in particular that every individual factor in (3) has $L$-part between fixed multiples of $(\log p)^{-10}$ and $\log p$. Division gives (1), with all constants uniform in the marked embeddings. This estimates the conjugates of the actual algebraic denominator reading but does not bound its marked denominator by a constant number of $p$-digits.
