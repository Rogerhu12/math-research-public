# R4047 — One fixed old multiplier removes every primitive Fermat term from the global Frobenius trace of the untranslated ordinary digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-old-multiplier-removes-every-primitive-fermat-term-from-the-global-frobenius-trace-of-the-untranslated-ordinary-digit.md)。以下保留全部证明正文。

# One fixed old multiplier removes every primitive Fermat term from the global Frobenius trace of the untranslated ordinary digit

Keep the original $E:y^2=x^3+225$, $\omega=dx/(2y)=dz$, $\alpha=G\omega$, $t=-x/y$, $\Phi=[\pi]$, $e=p-1$, $h=p/\pi$ and $g_e=[z^e]G(\exp_E z)$. At an ordinary split prime use the genuine differential
$$
Y=\frac{\Phi^*t-t^p}{\pi t},\qquad
\beta=t^{-p}(3-3Y^p+Y^{2p})\alpha
$$
of the [five-trace calculation](../notes/2026-12-14-five-true-frobenius-traces-put-the-entire-unknown-ordinary-digit-on-one-fixed-logarithmic-differential-after-explicit-old-unit-terms.md). Write $v=-x^3/225$, the quotient by the six rotations. Its values $\infty,0,1$ correspond to $O$, the two nonzero points in $E[\sqrt{-3}]$, and the three nonzero points in $E[2]$.

For any fixed rational $c$ there is a fixed rational function $H_c(v)$ regular away from $v=1$, equal to $1$ at $\infty$, equal to $c$ at $0$, and vanishing at every primitive old pole of $G$. To construct it put $a=1/(v-1)$ and take the monic polynomial $P(a)$ on the distinct images of the primitive old marks, enlarged by Galois conjugation if necessary. Neither $0$ nor $-1$ is a root. Choose a linear $L$ with $L(0)P(0)=1$ and $L(-1)P(-1)=c$, and set $H_c=LP$. It may be chosen over $\mathbb Q$ since the full primitive conductor set is Galois stable. In what follows discard only finitely many primes depending on this fixed polynomial and the old data.

The entire global differential obtained by genuine CM trace satisfies
$$
\begin{aligned}
(\Phi^5)_*((\Phi^*H_c)\beta)
  &=(\Phi^4)_*(H_c\,\Phi_*\beta)\\
  &\equiv g_e\left(\frac{c}{4}\,d\log x
                    -\frac{1+c/2}{3}\,d\log y\right)\pmod{p^3}.
\end{aligned}                                                           \tag{1}
$$
The first equality is the projection formula over characteristic zero. With $c=1$ the right side is $(g_e/4)d\log(x/y^2)$. The choices $c=-2$ and $c=0$ give just $-(g_e/2)d\log x$ and $-(g_e/3)d\log y$. All coefficients of the filter are fixed before the study prime is chosen.

Indeed $\Phi$ permutes the primitive old marks, so multiplication by $\Phi^*H_c$ cancels the complete original simple pole at every such mark already in characteristic zero. Its additional poles lie in $\Phi^{-1}(E[2]\setminus\{O\})$. Let $d$ bound its pole order on the elliptic curve before pullback. In the preceding trace argument the source pole bounds become $(2p^2+3p+1)D_0+(2p+d)D_1$ with $D_i=(\Phi^i)^*E[90]$. The multiplier has no vertical pole at the generic point of the special fiber. At precision $p^b$ the same two binomial divisions with $q_i=p^{2-i}$ give target pole order at most $3+3+2(b-1)=2b+4$ after two traces for $p>d$. At $b=3$ this leaves order at most ten. Three further traces multiply the principal coefficient of order $k=2,\dots,10$ by $\pi^{3(k-1)}$ in the translated invariant coordinate. This kills it modulo $p^3$ for all sufficiently large $p$. The sole possible simple-pole support now consists of the three specified small orbits.

For clarity, if $S$ is $O$ or a nonzero point in $E[\sqrt{-3}]$, its source residue disc contains just one pole of the product, at $S$. In the translated logarithmic parameter $z$ the Taylor series of $H_c$ at $\Phi S$ contains only degrees divisible by $6$ at $O$ or by $3$ at the other two points. The coefficients needed through degree $p-1$ are integral since $\omega$ has integral unit linear term and the formal logarithm and exponential have integral coefficients through that degree. Consequently
$$
(\Phi^*H_c)(S+\exp_E z)-H_c(\Phi S)\in p^3\mathcal O[[z]]+(z^p)
$$
through the required jet. The coefficients of the principal part of $\beta$ there are integral: in a fixed integral uniformizer $Y$ is regular and integral on this disc, and changing to $z$ through degree $p-1$ is integral. For the coefficient of order $-1$ one may omit the degree-$p$ coordinate term since $G(S)=0$. Equivalently the source pole order is strictly less than $p$ as $G(S)=0$. The exact residue calculation in the preceding note therefore gives $g_e$ at $O$ and $c g_e/4$ at each of the two points of order three, modulo $p^3$.

The rotation group permutes the other three possible simple poles transitively. Each complete traced residue there is $-(1+c/2)g_e/3$ modulo $p^3$ by the global residue theorem. The resulting residues agree with (1) since $\operatorname{div}(x)=(S_+)+(S_-)-2(O)$ and $\operatorname{div}(y)=\sum_i(B_i)-3(O)$. A holomorphic differential fixed by the six rotations is zero, also modulo $p^3$. This proves (1) on the whole curve.

In particular the vanishing of the original normalized digit $-2g_e/(hp^2)\bmod p$ is equivalent to the vanishing of this entire filtered form modulo $p^3$. A fourth-order original central zero forces this global congruence. The coefficients of $H_c$ and the output logarithmic differential are fixed. The input $\beta$ still contains the $p$th powers and the CM Frobenius quotient $Y$. Formula (1) gives the genuine intervening trace, without identifying $\beta$ across primes with a fixed horizontal vector of a connection.
