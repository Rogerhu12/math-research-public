# R22 — All angular sectors of the fixed modular eigenframe in the first short range

**已证明；中间进展。** 使用 [R17](R17-actual-first-division-period-roots-and-entrywise-quadrature.md)、[R18](R18-one-fixed-quadrature-on-the-same-nodes-at-all-primes.md) 的同一原标记period frame及真实Hecke分支。

Fix the same marked raw germ $F\in\mathcal O_K[[t]]$ and write $F=\sum_{n\ge0}\kappa_n qX^n$ in the exact square-CM frame $q=1/B$, $X=tU/B$. At either sort of sufficiently large prime set $\epsilon=\chi_{-4}(p)$, $M=p-\epsilon$, $e^M=p$, and let $c$ be the nonzero $y^M$ coefficient of the vanishing period on rescaling $t=ey$ (this is $-D_d^2$ in the inert case). For every $0\le r<M$, $0\le j<p$, the quantity $p^j\kappa_{jM+r}$ is integral, and one has
$$
 \overline{p^j\kappa_{jM+r}}=
 \begin{cases}
 c^j\binom{r+j}{j}\bar\kappa_r,&\epsilon=-1,\\
 (-c)^j\binom rj\bar\kappa_r,&\epsilon=1.
 \end{cases}                                                      \tag{1}
$$
The fixed germ may in particular be either original marked section. The formula for $r>0$ uses its actual coefficients in those sectors; neither central vanishing nor a change of the original mark is assumed.

### A genuine integral projector in any finite range

Choose a Gaussian endomorphism on the marked canonical lift, with $\alpha\equiv1$ at its full prime-to-$p$ level, prime to $p$, and ratio $\gamma=\bar\alpha/\alpha$ of infinite order whose reduction has order $M$. For inert primes this is the branch in the mother calculation; at split primes prescribe the two split-prime components of the required ratio by CRT and then choose a nonreal lift with ratio not a fourth root of unity. The Hecke pullback at the canonical center with fiber endomorphism $[\bar\alpha]$ has integral map and multiplier, since its prime-to-$p$ kernel lifts uniquely. The characteristic-zero square-CM fractional linear computation in the mother calculation gives $T(qX^n)=\eta_n qX^n$ with $\eta_n=\bar\alpha\gamma^n$ on the same normalized algebraic frame, for both Frobenius types.

Take $J=(p-1)M+r$ and set $Q_r(Y)=\prod_{0\le i\le J,\ i\not\equiv r\bmod M}(Y-\eta_i)$. Its coefficients are integral and its values at the selected angular indices are units with a common reduction $Q_0$. Thus $F_r=Q_r(T)F$ is raw integral, begins in degree $r$ with coefficient $Q_r(\eta_r)\kappa_r$, and only the selected weights through $J$ survive. In particular $\kappa_r$ is integral. The series $e^{-r}F_r(ey)$ is integral and reduces to $Q_0\bar\kappa_r y^r$. Write $W=X(ey)/e$; its formal inverse is integral since the linear term is one. Multiplying by $B(ey)$ and taking the inverse change of parameter proves integrality of each of the selected $e^{jM}\kappa_{jM+r}$ and identifies its residue by coefficient extraction in $W$. We use only the formal inverse at the origin.

In the inert case $\bar W=y/S$, $\bar B(ey)=S$, $S=1+c y^M$. Put $T_0=W^M$. Then $S=1+cT_0 S^{p+1}$, so $S=(1-cT_0)^{-1}\bmod T_0^p$. The right side in the last coefficient extraction is $Q_0\bar\kappa_r\,W^r S^{r+1}$. This gives the first formula. At split primes $\bar W=yS$, $\bar B(ey)=1$, $S=1+c y^M$ by the exact ordinary period result. Now $S=1+cT_0S^{1-p}$ and again $S=(1-cT_0)^{-1}\bmod T_0^p$. Here the right side is $Q_0\bar\kappa_r W^rS^{-r}$, proving the second formula.

### An actual divided-derivative relation

At inert primes put $a_n=n!\kappa_n$. If $0\le j,s<p$, then $a_{jp+s}$ is integral and
$$
 \bar a_{jp+s}=
 \begin{cases}
 (-c)^j\left(\dfrac{s!}{(s-j)!}\right)^2\bar a_{s-j},&s\ge j,\\
 0,&s<j .
 \end{cases}                                                      \tag{2}
$$
For $s\ge j$ use $jp+s=jM+(s-j)$ and $(jp+s)!/p^j\equiv(-1)^j j!s!\bmod p$. For $s<j$ with $j\ge1$, use instead $jp+s=(j-1)M+(p+1+s-j)$. The angular formula gives integrality of $p^{j-1}\kappa_{jp+s}$, whereas the factorial supplies $j$ powers of $p$. This proves the claimed zero (and whenever $j\ge2$, the binomial factor can provide a further zero in the first angular digit). In particular through this full range the recurrence for consecutive Frobenius blocks is $\bar a_{(j+1)p+s}=-c\,s^2\bar a_{jp+s-1}$ for $j+1<p$, $1\le s<p$, with the entries at $s=0$ in every positive block equal to zero.

At split primes the same factorial calculation yields $\bar a_{jp+s}=c^j\bar a_{s+j}$ whenever $0\le s$ and $s+j\le p-2$, using $jp+s=jM+(s+j)$. The unramified $p$-adic lifting of the full ordinary moment sequence, or its behavior at the omitted wrap-around, is not needed for (1). The angular residue $r=0$ has $\kappa_0=0$ on the two original bad-curve sections; its additional higher $p$-divisibility and square profile come from the separate original arithmetic comparison, beyond (1).
