# Restriction of both original tame unit symbols to every ordinary Igusa component

Use the marked functions $\Phi$ on the two fixed twists, with the notation of [the full Igusa divisor formula](2026-12-07-the-complete-igusa-logarithm-and-cartier-law-for-the-two-minus-seven-masses.md). Fix a good inert $p$ sufficiently large for the native contact calculation, $k=\mathbf F_{p^2}$ and $M=p^2-1$. Write $\omega(v)=[v]\in W(k)$ for Teichmüller lift, setting $[0]=0$ in additive sums of character values. We keep the two true local unit characters $\chi=\omega,\omega^p$ separate.

On the full tame-and-$p$ modular curve with a prime-to-$p$ auxiliary marking, let $\alpha:k\to E[p]$ be the universal Drinfeld level, using a fixed $\mathbf F_p$-basis of $k$. In additive notation for units tensored with $W(k)$, put
$$
 {\cal U}_{\chi}(\alpha)=\frac1M\sum_{v\in k^\times}\chi(v)^{-1}
                         \otimes\Phi(\alpha(v)).                            \tag{1}
$$
The formula is integral on the noncuspidal good model since the original tame support is disjoint from the entire $p$-group scheme. At the canonical CM point with $\alpha(v)=[v]Q$ given by the original CM action on its $p$-torsion, this is the actual unsmoothed projected unit. The $5$-smooth Kato norm differs by the integral unit of [the original conductor calculation](2026-12-07-two-reciprocal-complete-sources-on-the-quadratic-twists-by-plus-and-minus-506.md). Restriction of (1) here and below retains the original full conductor divisor.

## Ordinary components of the mixed-characteristic modular symbol

Choose an identification of the one-dimensional quotient of $k$ determining a component with $\mathbf F_p$. The resulting functional is $\ell(v)=\mathrm{Tr}_{k/\mathbf F_p}(bv)$ for a $b\in k^\times$. On the component the universal elliptic curve and marking are $E^{(p)}$ and $\mathrm{Fr}(T_v)$. Its full Drinfeld level is $\alpha(v)=[\ell(v)]P$ for the generator $P\in E^{(p)}[V]$. Replacing the identification rescales $b$ and $P$ inversely. This is the exotic Igusa description of the full-level special fiber, [Katz–Mazur, 13.7.6, as stated with the explicit isomorphism by Edixhoven–Parent, §2, Theorem 2.1](https://websites.math.leidenuniv.nl/edixhoven/publications/2021/xpnonsplit_model_documenta.pdf). Use the same $P,a,\eta,F$ normalization as in the full divisor formula.

For every component, reduction of coefficients and taking the absolute logarithmic derivative in (1) give
$$
 d\log{\cal U}_{\chi}\big|_{\ell}=\overline{\chi(b)}(F+F^p)\eta.           \tag{2}
$$
Indeed, for $k_0\in\mathbf F_p^\times$ the sum of the inverse character over $\ell(v)=k_0$, reduced to $k$, is $\overline{\chi(b)} k_0^{-1}$. For $\chi=\omega$ the remaining constant is $\sum_{\mathrm{Tr}(x)=1}x^{-1}=1$, by evaluating the logarithmic derivative of $Z^p+Z-1$ at $Z=0$. For $\omega^p$ raise this identity to the $p$-th power. The terms on the zero fiber are evaluations of $\Phi$ at $O$, which is $1$. Since $M=-1$ modulo $p$, [the Igusa divisor formula (1)](2026-12-07-the-complete-igusa-logarithm-and-cartier-law-for-the-two-minus-seven-masses.md) gives (2), including its sign.

On each component these two native symbols have nonzero absolute differential. At the original supersingular marked point the differentials have exact order $(r+1)(p-1)$, with $r=2,3$ for the positive and negative twists. Over the union of all components the two differentials are linearly independent over the constant field: use $b=1$ and any $b\in k^\times\setminus\mathbf F_p^\times$. The two rows of multipliers are $(1,1),(b,b^p)$ with determinant $b^p-b\ne0$. Thus even the complete pair of symbols in the function field of the good integral modular model does not reduce to a single constant-coefficient row. This is a statement about functions on the modular curve. Evaluation at the one supersingular CM lift does not preserve independence of functions or their differentials.

## The opposite map from an actual cyclic quotient

Now work in characteristic zero at the original point with a complete basis $\alpha(v)=[v]Q$. Fix $C=\ker\ell$ as a cyclic subgroup of $E[p]$, $\lambda:E\to E/C$, and choose the generator $P^\vee\in\ker\lambda^\vee$ such that $\lambda(\alpha(v))=[\ell(v)]P^\vee$. Give $E/C$ the prime-to-$p$ markings $\lambda(T_v)$. Define
$$
 {\cal W}_\ell=\sum_{k_0\in\mathbf F_p^\times}[k_0]^{-1}
                  \otimes \Phi_{E/C}([k_0]P^\vee).
$$
The transported normalized original function equals $\mathrm{Norm}_{\lambda}\Phi$ divided by its value at $O$. The latter factor is removed by $\sum[k_0]^{-1}=0$ in $W(k)$, before any projection. The genuine quotient therefore gives exactly
$$
 {\cal W}_\ell=\sum_{\ell(v)\ne0}[\ell(v)]^{-1}\otimes \Phi([v]Q),\qquad
 e_\chi{\cal W}_\ell=J_{\chi,\ell}\,{\cal U}_\chi(\alpha),                 \tag{3}
$$
where the action on the original CM orbit uses $\sigma_v Q=[v]Q$ and
$$
 J_{\chi,\ell}=\sum_{\ell(v)\ne0}\chi(v)[\ell(v)]^{-1}
             =(p-1)\chi(b)^{-1}\sum_{\mathrm{Tr}(x)=1}\chi(x).
$$
The last two sums over the trace-one line are equal for $\chi=\omega,\omega^p$ since Frobenius permutes that line. Their common value $S$ satisfies
$$
 S\equiv p\pmod{p^2},\qquad
 J_{\chi,\ell}/p\equiv-\overline{\chi(b)}^{-1}\pmod p.                    \tag{4}
$$

To see the full precision elementarily, choose $d\in\mu_M$ with $d^p=-d$. A complete set of lifts of trace-one residues is $1/2+d z$ with $z\in\{0\}\cup\mu_{p-1}$. Raising to $q=p^2$ gives their Teichmüller lifts modulo $p^2$. Summing the binomial expansions over $z$ leaves $p2^{-q}$ and the powers $j(p-1)$ for $1\le j\le p+1$, each with factor $p-1$. If $p\nmid j$ then $\binom q{j(p-1)}$ is divisible by $p^2$, by $\binom qi=(q/i)\binom{q-1}{i-1}$. The only remaining case is $j=p$; $\binom q{p(p-1)}=\binom{p^2}p\equiv p\bmod p^2$ by Lucas after removing the factor $p$, and $d^{p(p-1)}=-1$. It follows that $S\equiv p2^{-q}-(p-1)p2^{-p}\equiv p\bmod p^2$. This proves (4).

In (2) the trace-one scalar comes from the inverse character in the original idempotent and is a unit. In (3) the cyclic pushforward, followed by the idempotent, gives the direct character and loses precisely one $p$. Both formulas concern the actual old marks and the two original CM characters. They do not supply a bound on the valuations after CM evaluation.
