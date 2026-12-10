# R1727 — Concentration bounds for the true first child digit in ordinary cylinders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-concentration-bounds-for-the-true-first-child-digit-in-ordinary-cylinders.md)。以下保留全部证明正文。

# Concentration bounds for the true first child digit in ordinary cylinders

On the marked curves and rays of the [two-column Wronskian](../notes/2026-12-10-a-fixed-wronskian-reads-every-ordinary-cylinder-of-the-original-and-reference-measures.md) fix the original numerator $C=s^{90}R$, $R=P_{225}(x^3)$, and let $n=q^h$. Write $M_h(b)=\mu_C(b+n\mathbf Z_q)$, $1\le b<n$, $q\nmid b$. Where this mass is a unit, define the actual centered first logarithmic digit
$$
 I_h(b)=\frac{1}{M_h(b)}\int_{b+n\mathbf Z_q}
                          \frac{\log(x/b)}{n}\,d\mu_C(x)\pmod q .
$$
The logarithm is unambiguous here since $x/b\in1+n\mathbf Z_q$. For each residue value $\alpha$,
$$
   \#\{b:M_h(b)\text{ is a unit and }I_h(b)=\alpha\}
                         \ll_E (q^h)^{4/5}.                           \tag{1}
$$
The bound is uniform in $q,h,\alpha$ for all sufficiently large ordinary primes. At most $90$ further labels have nonunit mass. In particular the fraction of cylinders of a fixed ordinary prime whose first child logarithmic moment is a unit tends to one as the depth increases. The use of the least positive representative $b$ in $I_h$ is retained throughout.

At the first level one can instead take the actual uncentered moment with the original Teichmüller orientation, without subtracting the logarithm of the integer representative. Write
$$
 I^{\rm t}(b)=\frac{1}{M_1(b)}\int_{b+q\mathbf Z_q}
                   \frac{\log\langle x\rangle}{\log(1+q)}\,d\mu_C(x)
                                      \pmod q .
$$
For each residue $\alpha$ at most $O_E(q^{5/6})$ denominators that are units give $I^{\rm t}(b)=\alpha$.

## The difference of the actual two traces

Let $P=P_{h+1,1}$, $W=[n]P$, $U=[a]bP$ and $H=a\bmod\pi$. Use the native reduction throughout the following calculation, including the conjugate coefficients $\widetilde R$ of the Wronskian formula. Put $B=D\log(\widetilde R)/90$. Since $\log(x/b)/n\equiv (x-b)/(nb)\bmod q$ for $x\in b+n\mathbf Z_q$, equation (2) there says
$$
        I_h(b)^q=-\frac{H B(U)+J_a(bP)}{b\,\gamma(W)}.                \tag{2}
$$
Here $P$ has order $q^{h+1}$ and $J_a$ is evaluated away from its pole set. Reduction remains injective on this entire étale group.

For every positive $i$ prime to $q$ let $c_i=\lfloor ib/n\rfloor$, $b_i=ib-nc_i$, so $1\le b_i<n$. Translation by a kernel point changes $J_a$ by its additive coordinate. The actual division law $J_a(ibP)=iJ_a(bP)+(H/i)J_i(U)$, with $J_i=D\log\psi_i$, therefore gives
$$
 J_a(b_iP)=iJ_a(bP)+(H/i)J_i(U)-c_i\gamma(W),\qquad
 G_i(U)=J_i(U)/i^2+B(iU)/i .
$$
Consequently whenever $I_h(b_i)=I_h(b_j)$ at defined entries,
$$
              G_i(U)-G_j(U)=\frac{\gamma(W)}{H}
                                      \left(\frac{c_i}{i}-\frac{c_j}{j}\right).
\tag{3}
$$
The carries depend on $b$ through at most $i+j+1$ intervals as $1\le b<n$. They must be retained before counting the zeros.

For $i<j$, $q\nmid ij$, the rational function $G_i-G_j$ is nonconstant with pole degree $\ll_E i^2+j^2$, including when $i$ and $j$ have the same residue modulo $q$. Indeed
$$
       90G_i\,\omega=i^{-2}\,d\log\!\left(\psi_i^{90}
                                      (\widetilde R\circ[i])\right).
$$
The divisor inside the logarithm is $[i]^*\operatorname{div}(\widetilde C)-90i^2[O]$, where $\operatorname{div}(\widetilde C)$ is the effective section divisor. Its distinct support has size $s\ge1$, at most ninety. On the complement of the origin each of its pullbacks has a nonzero simple logarithmic residue: the section multiplicity is at most $90<q$ and $[i]$ is étale. There are $s j^2$ distinct points in the support pulled back by $j$, and only $s i^2$ in that pulled back by $i$. The origin is in both supports, since $C$ has order six there. Some nonzero pole of $G_j$ is therefore absent from $G_i$. This argument permits multipliers much larger than $q$ at high depth.

For $1\le i,j\le B_0$ each common carry interval in (3) allows $O_E(B_0^2)$ values of $U$. As $b$ ranges, the $U$ are distinct. For a level set $S$ in (1), this bounds $\#\{b:b_i,b_j\in S\}$ by $O_E(B_0^3)$ when $i\ne j$. Use all multipliers up to $B_0$ prime to $q$, of which there are $\gg B_0$. Each multiplication permutes the unit labels. Cauchy–Schwarz applied to $\sum_{i\le B_0,(i,q)=1}\mathbf1_S(b_i)$ yields
$$
                  |S|^2\ll n|S|/B_0+n B_0^3 .
$$
Taking $B_0=\lfloor n^{1/5}\rfloor$ proves (1).

## The uncentered first tame digit

At the first level use the Teichmüller representative modulo $q^2$. Put $\ell(U)=q^{-1}\log_\pi\Gamma(U)\bmod q$ on $E_1[a]\setminus\{O\}$. Before summing over the tame labels, the [first ordinary derivative formula](../notes/2026-12-10-the-first-ordinary-logarithmic-moment-from-the-dual-frobenius-kernel-and-the-marked-theta-derivative.md), equations (4) through (7), gives the normalized uncentered digit after Frobenius as
$$
                 F(U)=\ell(U)-B(U)/\gamma(U)+c ,
$$
up to one common nonzero factor, with $c$ independent of $U$. The simple relation $\Gamma(iU)=i\Gamma(U)-qJ_i(U)/i$ gives, for $F(iU)=F(jU)$,
$$
                    (G_i-G_j)(U)=c_{ij}\gamma(U)
\tag{4}
$$
for a residue constant $c_{ij}$ determined by $\log_\pi(i/j)/q$. In contrast with (3), there is no carry cell in (4).

If a rational function $f$ of pole degree $D<q$ is nonconstant, the set of points on this kernel where $f(U)=c'\gamma(U)$ has size $O(1+\sqrt{Dq})$. For each nonzero kernel translate $T$, the function $f(U+T)-f(U)$ is nonconstant: otherwise its pole divisor would be stable under an element of order $q$, impossible at degree $D<q$. Thus at most $2D$ points can lie in the level set and its translate, by the additivity of $\gamma$. Counting ordered differences proves the bound. Apply it with $f=G_i-G_j$ and $i,j\le B_0=\lfloor q^{1/6}\rfloor$, so $D\ll_E B_0^2<q$ for large $q$. In the preceding Cauchy–Schwarz argument the pair-intersection bound is now $O_E(B_0\sqrt q)$, giving
$$
                       |S|^2\ll q|S|/B_0+B_0q^{3/2}.
$$
This proves the asserted $O_E(q^{5/6})$. Both estimates apply to genuine moments on individual cylinders. The specified global derivative sums their unnormalized contributions over the complete tame component.

