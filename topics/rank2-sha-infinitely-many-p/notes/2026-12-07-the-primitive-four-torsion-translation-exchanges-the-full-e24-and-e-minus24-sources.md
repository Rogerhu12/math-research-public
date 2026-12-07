# An order-four translation exchanging the full $E_{24}$ and $E_{-24}$ sources

On $E_1:y^2=x^3+1$ use the generator $\Omega$ and the native conductor $72$ of the [original calculation](2026-12-07-the-native-six-torsion-lame-sum-for-e24.md). Write $\mathcal O=\mathbb Z[\omega]$, $\delta=\sqrt{-3}$,
$$
 w(b)=\mu(b)(\delta/(b))_3\,(-8/Nb),\qquad
 \chi(b)=(-4/Nb),\qquad w'(b)=\chi(b)w(b).
$$
The quadratic symbols are Kronecker symbols on the odd norm of $b$. The primitive character $w'$ belongs to $E_{-24}$: the latter is the quadratic twist by $-1$ of $E_{24}$, so their CM characters on $(b)$ differ by $\chi(b)$. Its dyadic quadratic norm factor is now $(8/Nb)$, still primitive at $8$, and its ternary character is unchanged. Use the complete unnormalized rows
$$
 G_d^\pm(P)=\sum_{b\bmod72}^{*}w_d(b)^{\pm1}
 E_1^*(P+\Omega b/72),\qquad w_{24}=w,\quad w_{-24}=w'.
$$
Let $Q_a=\Omega a/4$ with $a\in(\mathcal O/4)^\times$, and use the geometric translation sum
$$
 S_a H(P)=\sum_{\nu\in\mu_6} H(P+\nu Q_a).
$$
There are two primitive orbits. Their $X=x^3$ values are $-10\pm6\sqrt3$: the condition that $[2]P$ be nonzero two-torsion gives
$$
 X(X-8)^3+64(X+1)^3=(X^2+20X-8)^2=0.
$$
These two roots label the orbits without choosing which lift has positive square-root sign. Our signs use $a\bmod4$, so $\chi(1)=1$.

## Complete marked translation

The following is an identity of the two original elliptic functions, for each sign separately:
$$
 S_aG_{24}^\pm=2\chi(a)G_{-24}^\pm,\qquad
 S_aG_{-24}^\pm=2\chi(a)G_{24}^\pm.                                \tag{1}
$$
In each term reindex the entire primitive row by $b\mapsto b+18\nu a$. This is a permutation of the unit support. The change is zero modulo $9$ and $2\delta$, so neither the ternary factor nor the unit representative changes. The sign of the resulting shift is immaterial in the complete $\nu$-orbit. If $t=a/b\bmod4$, the dyadic multiplier summed over the orbit is
$$
 K_\epsilon(t)=\sum_{\nu\in\mu_6}\epsilon\!\left(N(1-2\nu t)\right),
 \qquad \epsilon=(-8/\cdot)\ \text{or}\ (8/\cdot).
$$
The twelve units modulo $4$ have the two representatives $1,\delta$ modulo $\mu_6$, with norm characters $\chi=1,-1$. At $t=1$ the six norms are $1,9,7,7,3,3$, giving $2$ for both choices of $\epsilon$. The sum over **all** twelve units $t$ vanishes: choose any $h$ with odd residue trace in $\mathbb F_4$. Translation $t\mapsto t+2h$ preserves the units and multiplies $\epsilon(N(1-2t))$ by $\epsilon(1+4\operatorname{Tr}(h))=-1$ modulo $8$. Each coset has size six, so $K_\epsilon(\delta)=-2$. Hence $K_\epsilon(t)=2\chi(t)=2\chi(a)\chi(b)$. The multiplier has order two and is the same for both inverse-character conventions. This proves both directions of (1), including the constants of the completed zeta functions.

For any positive integer $n\equiv \pm1\bmod6$, using the matching row sign, define the original translated coefficient
$$
 B_{n,d}^\pm(Q)=[z^{n-1}]G_d^\pm(Q+P(z)),\quad dz=dx/(2y).
$$
Its value is unchanged on $Q\mapsto\nu Q$. In fact $G_d^\pm(\nu P)=\nu^{\pm1-1}G_d^\pm(P)$, by reindexing $b$, so the coefficient acquires the factor $\nu^{\pm1-n}$. Consequently (1) yields the individual-point identities
$$
 B_{n,24}^\pm(Q_a)=\frac{\chi(a)}3 B_{n,-24}^\pm(O),\qquad
 B_{n,-24}^\pm(Q_a)=\frac{\chi(a)}3 B_{n,24}^\pm(O).                \tag{2}
$$
The same factor holds at finite depth for any nontrivial multiplicative torsion projection of the original logarithm whose restriction to $\mu_6$ is its indicated weight $\pm1$. To see this, take logarithmic primitives in (1). A constant of integration disappears in the nontrivial projection, and replacing $Q_a$ by $\nu Q_a$ gives compensating factors from the logarithm and from changing the unit index of the projected division points. Thus the six terms in the projected identity are equal. This calculation uses the full translated sum with its old character and the indicated projection.

## A unit at every sufficiently large inert prime

The rank-zero input at $O$ can be verified directly. The two curves $E_{-24},E_{648}$ are the rational three-isogeny class $15552\mathrm{x}$ of [Cremona's complete conductor table](https://raw.githubusercontent.com/JohnCremona/ecdata/master/allcurves/allcurves.10000-19999), with Mordell–Weil rank zero. Here is also a short independent central-value verification. Set $N=15552$, $t=\exp(-2\pi/\sqrt{N})$, and let $a_n$ be the normalized modular coefficients of $E_{-24}$. For good primes use
$$
 a_\ell=-\sum_{x\in\mathbb F_\ell}\left(\frac{x^3-24}{\ell}\right),
$$
and $a_2=a_3=0$ at the two additive primes. Extend by multiplicativity and the good Euler recurrence. Put $t_0=9508648/10^7$, $t_1=9508650/10^7$. The bounds $3.1415926<\pi<3.1415927$, $1.7320508<\sqrt3<1.7320509$, and the degree-five and degree-six alternating Taylor bounds for $\exp(-\pi/(36\sqrt3))$ give $t_0<t<t_1$. For $M=700$, the following are integer enclosures of the two truncated Horner sums, scaled by $10^{12}$:

| sum | lower endpoint | upper endpoint |
|---|---:|---:|
| $\sum_{n=1}^M a_nt^n$ | 6333837332278 | 6333866074199 |
| $\sum_{n=1}^M a_nt^n/n$ | 1429979060956 | 1429980488170 |

To reproduce them, initialize both endpoints to zero, work down from $n=M$ to $1$, add the floor and ceiling of $10^{12}a_n$ or $10^{12}a_n/n$, then multiply the interval by $[t_0,t_1]$ and round outward to integers. Deligne's bound gives $|a_n|\le d(n)\sqrt n\le2n$. The unscaled first tail is at most $2t_1^{M+1}((M+1)-Mt_1)/(1-t_1)^2<10^{-9}$, and the second is at most $2t_1^{M+1}/(1-t_1)<10^{-12}$. Nonvanishing of the newform at $i/\sqrt N$ gives Fricke eigenvalue $-1$ at this fixed point and functional-equation sign $+1$. Thus $L(E_{-24},1)=2\sum a_nt^n/n>0$. By the CM lattice expansion the fixed native $G_{-24}^+(O)$ is a nonzero algebraic multiple of this central value divided by its period.

For sufficiently large inert $p$, Cartier gives $C(G_{-24}^-\eta)=G_{-24}^+\eta$ from the very same integral logarithmic units, with the external coefficients raised to $1/p$. In the native parameter at $O$, $\eta=dz$ has an integral uniformizer agreeing with $z$ through degree $p$. The constant coefficient of the Cartier form therefore gives $B^-_{p,-24}(O)\equiv G_{-24}^+(O)^p\bmod p$. It now follows from (2) that
$$
 [z^{p-1}]G_{24}^-(Q_a+P(z))\equiv
          \frac{\chi(a)}3 G_{-24}^+(O)^p\ne0\bmod p                  \tag{3}
$$
for every primitive $Q_a$ and every sufficiently large inert $p$. For comparison, the [single-unit coupling](2026-12-07-the-complete-rational-e24-coupling-on-all-inert-primes.md) records the true local coordinates at the original centre on all sufficiently large inert primes. This includes the primes $p\equiv5\bmod12$, where arithmetic Frobenius interchanges the two $X$ values, and the primes $p\equiv11\bmod12$, where it fixes both. The distinction follows from $(3/p)$.

The total primitive order-four translation vanishes identically since the two operators in (1) occur with opposite sign. In particular the new cross-prime unit (3) occurs at the fixed order-four marks, whereas the rank-two Selmer test uses the coefficient at $O$. The old finite Galois algebra is abelian and preserves its two distinct character idempotents: $\chi$ is nontrivial on the dyadic old quotient (choose $b\equiv\delta\bmod4,\ b\equiv1\bmod9$). The translation in (1) exchanges those old characters on elliptic functions. Its extension to an integral operator carrying an arbitrary $p$-power root of the original *value* in the full global unit lattice to a corresponding root of the translated value is not supplied by (1).