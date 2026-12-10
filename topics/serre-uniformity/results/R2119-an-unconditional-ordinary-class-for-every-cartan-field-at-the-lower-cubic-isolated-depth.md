# An unconditional ordinary class for every Cartan quadratic field at the lower cubic isolated depth

**Status: proved.** Astra-serre-272e3495-20261206; 2026-12-10 UTC. The conclusion is an ordinary class-group obstruction on the original field, with the stated integral-invariant and lower-cubic hypotheses.

Let $E/\mathbf Q$ be non-CM with integral $J$, full residual nonsplit normalizer at $p>37$, and a nonquadratic own-prime type of defect three or six with $\theta=1/3$. Thus $p=5\bmod6$. Put $L=\mathbf Q(E[p])$. If the **global** Cartan depth is $h=1$, then
$$
                                 p\mid h(L) .                         \tag{1}
$$
This holds for every actual Cartan quadratic field and every compatible own-prime depth $\nu\ge1$. The new case is precisely the isolated $\nu=h=1$. There it gives the following alternatives, with $\omega$ the Teichmüller cyclotomic character and the normalizer plane $V_j$ having Cartan weights $j,pj$ in the actual marking:

* If $p\nmid B_{1,\omega^{-3}}$, then the ordinary class group $\mathrm{Cl}(L)/p$ has a quotient of type $V_{5p+1}$, split at **every** $p$-place.
* If $p\mid B_{1,\omega^{-3}}$, the ordinary $p$-class group of the actual subfield $\mathbf Q(\mu_p)$ has nonzero $\omega^3$ component. Its extension of ideals is nonzero in $\mathrm{Cl}(L)[p]$.

The second alternative concerns the cyclotomic subfield already present in every $L$. The theorem does not require the equianharmonic CM field to be contained in $L$, and does not assume a higher Hurwitz coefficient nonvanishing. In particular a field $L$ with $p$-prime class number excludes the entire indicated $h=1$ branch.

## The four angles on the true lower disk

Suppose first $\nu=1$. Use the compatible cubic-center model and marking of the [second projective character theorem](R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md) and the [all-depth working-disk bound](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md). Write $N=p^2-1$, $k=\mathbf F_{p^2}$, $K_0=\mathbf Q_{p^2}$, $\pi^N=p$, and $T=p\pi^{N/3}t_0$, $t_0\in\mathcal O_{K_0}^\times$, on $y^2=x^3+Tx+b_0$. The center has invariant additive parameter $z$, integral Lubin–Tate parameter $Z$, $z=\beta Z+O(Z^{N+1})$ with $\beta$ a unit, and $w=x^{-1/2}=H_0(Z)$. Write $X(z)=z^{-2}+\sum_{m\ge4}w_m z^{m-2}$, $w_m=(m-1)S_m$. A change of retained cubic unit $b_0$ scales each weight $6d$ by a unit to the $d$th power. Thus unit status may be checked on $y^2=x^3+1$ with $dx/(2y)$.

For genuine marked four-label cross-ratios $U$, let $P_j(U)=\sum_{(u,v),\pm}\delta(u\pm v)^j$ for the four signed pairs in its two products of differences. Let $Y_j$ be the angular log projection with coefficients $[r]^{-j}/N$. Use the two low angles and the two mirror high angles
$$
\begin{array}{c|ccc}
 & j &d\ \text{(first degree in }T\text{)} &m=j-d(p-1)\\\hline
 1&5p+1&2&3(p+1)\\
 2&p+5&1&6\\
 3&N-4p&1&p^2-5p\\
 4&N-4&2&(p-3)(p+1).
\end{array}                                                         \tag{2}
$$
Rows 1 and 2 are Frobenius mates, as are 3 and 4. Rows 1 and 3 pair to $N+p+1$, as do 2 and 4. The first and last angles are $2\bmod6$ and permit degrees $2\bmod3$; the other two are $4\bmod6$ and permit degrees $1\bmod3$ by simultaneous $\mu_6$ symmetry. The projected CM constants vanish multiplicatively on the completed principal units.

For all these rows the first terms, with one common unit $c$, are
$$
 \begin{split}
 p[T]Y_j&=-c\,\beta^{m-1}S_m\pi^jP_j(U)\pmod{\pi^{j+1}},&&d=1,\\
 p^2[T^2]Y_j&=-\tfrac12 c^2\beta^{m-2}w_m\pi^jP_j(U)
                              \pmod{\pi^{j+1}},&&d=2 .              \tag{3}
 \end{split}
$$
Here the quadratic formula is needed up to $j=N-4$, beyond the low quadratic window in the second-character theorem. We give the precision argument. In the notation of its equations (3)–(6), the invariant displacement $-pD_1(H_0([u]\pi))=c[u]^p\pi^p+O(\pi^N)$. Indeed $dD_1$ on the cubic special fiber is a constant multiple of $x\,dx/y^3$, with only double poles at finite two-torsion and zero residues. Cartier takes it to a scalar multiple of the holomorphic differential; in the LT variable this has no intermediate terms through degree $N-1$. Thus among exponents divisible by $p$ below $p^2$ only $p$ survives in $pD_1\bmod p$, with unit coefficient from $\binom{-3/2}{(p-5)/6}b_0^{(p-5)/6}$. The $w$-integral degrees are $n=5\bmod6$; when $v_p(n)=2$, $n\ge5p^2$, and for $a=v_p(n)\ge3$ one has $n-(a-1)N>N$. The other degrees above the truncation have integral coefficients after multiplying by $p$. This proves the evaluated error $O(\pi^N)$, also after integral substitution.

A first log derivative of a signed difference costs at most $\pi^{-1}$. For $d=1$ the sigma addition formula gives the paired zeta terms with displacement factors $[u]^p\pm[v]^p$, the singleton terms cancel, and $\zeta$ has coefficient $-S_m$ at degree $m-1$. Replacing the CM additive arguments by the straight paths $\beta[u]Z,\beta[v]Z$ preserves the required Laurent coefficients as $m-1<N-3$. This is justified in the rational logarithmic derivative with a simple pole in the scaling variable and unit leading denominator after extracting its order. Thus (3) evaluates no additive formal logarithm at a nonzero torsion point. Reduction of the residue factors gives $(u\pm v)^j$.

For $d=2$, set $h_0=F_0'$ and use $D_u=h_0(w_u)^{-1}\partial_{w_u}$, with $b_u=-pD_1(w_u)$ held constant while differentiating. Exact differentiation of $F_T(w(T))=0$ and the log of the ratio $f$ gives
$$
 p^2[T^2]f
 =\tfrac12(\sum_u b_uD_u)^2f
       -\sum_u(p^2D_2+p^2D_1'w_1)_uD_u f .
$$
The $D_2$ terms in the $w$-integral have degree $n=9\bmod6$, with coefficient denominator valuation at most $v_p(n)$. When $v_p(n)\le1$ the order in $\pi$ of $p^2D_2$ is at least $N$; for $a=v_p(n)\ge2$ one has $n-(a-2)N\ge N$ (already $n\ge p^2$ for $a=2$). Also $D_1'$ is integral and $w_1=-D_1/h_0$ has order at least $p-N$. Hence the last sum is $O(\pi^{N-1})$. Second derivatives cost at most $\pi^{-2}$. Replacing $b_u$ in the squared constant-direction derivative by $c[u]^p\pi^p$ costs $O(\pi^{N+p-2})$. Both errors are beyond $j=N-4$.

The second log derivative of the sigma addition identity is the signed sum of $-(b_u\pm b_v)^2X(P_u\pm P_v)$ and singleton terms which cancel. The CM torsion argument of $X$ in the integral LT coordinate is $[u\pm v]\pi$. Its Laurent coefficient at degree $m-2<N-3$ is $\beta^{m-2}w_m$. Its integral Laurent series begins in degree $-2$; after multiplication by $\pi^{2p}$ angular projection below $N$ selects just degree $j$. The factor $([u]^p\pm[v]^p)^2$ reduces to $(u\pm v)^{2p}$, giving exactly (3). This handles the full high quadratic angle rather than extrapolating a low second derivative modulo $\pi^{3p}$.

## Explicit reflected values and the normalized local pair

Put $S=S_{3(p+1)}$ and $B=E_{p+1}/12$ at the cubic center. Here $B$ is a unit and the Hasse lift $E_{p-1}$ vanishes by $\mu_6$, as in [R980 §3](R980-original-level-one-Hurwitz-reflection-and-distinct-mirror-pairs.md). Robert's two reflections $n^*+pn=p+1\bmod N$ are $6^*=p^2-5p$ and $(3(p+1))^*=(p-3)(p+1)$, both with $(n^*-n)/(p+1)=p-6$. None of the four weights is exceptional. The formula in R980 and Gillard [§1.1.1, printed II.4](https://www.numdam.org/article/STNG_1981-1982__10__A2_0.pdf#page=5) gives $b_n=v!/(p-k+v)!$ for $n=k+v(p-1)<pk$, here $k=6,\ v=0,3$. Wilson gives $1/(p-6)!=120$ and $3!/(p-3)!=-12\bmod p$. Thus
$$
 S_{p^2-5p}=120B^{p-6}S_6,\quad
 S_{(p-3)(p+1)}=-12 B^{p-6}S,\quad
 w_{3(p+1)}=2S,\quad w_{(p-3)(p+1)}=48B^{p-6}S
                  \pmod p .                                       \tag{4}
$$
Here $S_6=g_3/140$ is a unit. First assume $S$ is a unit as well.

For the low packet set $A=P_{5p+1}(U)$ and for an independent high packet $D=P_{N-4p}(U')$. The mates are $A^p,D^p$. Both sweep $k$ under $\mathbf F_p$-combinations of globally marked rotations. Indeed on rational labels $P,Q,R,V$ the low moment restricts to the sixth-power moment $30(P^2-V^2)(Q^2-R^2)(P^2+Q^2+R^2+V^2)$, which is nonzero for a permissible choice: $(P,Q,R,V)=(1,2,3,4)$ works for every $p>37$. The high one restricts to the inverse-fourth-power moment; with $Q,R,V$ fixed distinct up to sign and nonzero, it is a rational function of $P$ with a pole at $Q$, numerator degree at most sixteen, and more than sixteen admissible $P$. Neither Cartan character is Frobenius-fixed, so the translates of nonzero moments span $k$.

Leave the low packet undivided. The entire high packet is locally $p$-divisible and can be given its canonical local $p$-root. The four log grades $i$ and coefficients of $\pi^i$, through the endpoint $H=p(p+1)$, are
$$
\begin{array}{c|c|c}
 &i&\text{coefficient}\\\hline
 1&s=2N/3+5p+1&-c^2 t_0^2\beta^{3p+1}w_{3(p+1)}A/2\\
 2&l=N/3+p+5&-ct_0\beta^5 S_6 A^p\\
 3&r=N/3-4p&-ct_0\beta^{p^2-5p-1}S_{p^2-5p}D\\
 4&t=2N/3-4&-c^2t_0^2\beta^{p^2-2p-5}w_{(p-3)(p+1)}D^p/2.
\end{array}                                                        \tag{5}
$$
For omitted degrees $d$ the raw Gauss bound is $(p+1)/N+d(1/3-2/N)$. In a high linear slot the next permitted degree is four: after division by $p$ the bound starts at $1/3+(p-7)/N>r/N$. In a high quadratic slot the next is five, with bound $2/3+(p-9)/N>t/N$. Each fixed Taylor angle lies on $K_0\pi^j$, and all permitted degrees at that angle are identical modulo three, so the next possible actual grade is greater by $N$ and exceeds $H$. For the two low slots the raw omitted bounds are already above $H/N$. The error in each displayed leading Fourier coefficient likewise advances by $N$. All grades in (5) exceed $N/(p-1)$ for $p\ge41$, which both justifies the canonical root and allows ordinary exponentiation of the indicated logs. The multiplicative packets divided by their CM constants before projection are inside the exponential disk by the cited working-disk estimate; the constants are killed by the actual symmetry. Replacing the ordinary exponentials by Artin–Hasse monomials does not alter (5) to this precision since $pi/N-1>H/N$ for each listed grade.

We have $s+r=l+t=H$, $s+t>H$, and $l+r=2N/3-3p+5\equiv13/3\bmod p$ is prime to $p$. The individual residues of the four grades are $1/3,14/3,-1/3,-14/3$. Vostokov's endpoint law, [§6.4 Proposition 9 (64)](https://doi.org/10.1070/IM1979v013n03ABEH002077), or [R1267 (IH.4)](R1267-original-integral-j-full-marked-Hilbert-pair-and-Gaussian-cancellation.md), therefore leaves just the two endpoint products with a common nonzero fixed normalization, the first grade, and the residue trace. Their $\beta$-powers both equal $\beta^{p^2-2p}$. Substitution of (4) gives, for one common $C\in k^\times$, the entire Hilbert exponent
$$
                 \operatorname{Tr}_{k/\mathbf F_p}
                          \big(C(5AD+14A^pD^p)\big).                \tag{6}
$$
Indeed before multiplying by their grades the coefficient factors are $2\cdot120$ and $48$, with the same $1/2$. This order assigns the norm coefficient to the **quadratic low** derivative and $S_6$ to the **linear low** derivative. Interchanging those differentiation weights would use a different packet. Nondegeneracy of trace shows that (6) is not identically zero: otherwise $C^{p-1}=-5/14$, whose norm cannot be one for $p>37$.

## The original ordinary class and the complementary cyclotomic case

Every genuine cross-ratio is an ordinary unit for integral $J$ by potential good reduction away from $p$ and the equal valuation of the four differences at $p$. If the high packet were globally in $p$ times its ordinary unit block, its normalized local classes in (5) would come from global ordinary units. To justify roots at finite precision, work in the rational $\mathbf Z_p$ normalizer projector to the pair of conjugate characters and approximate a divided point by integral products. No local $p$-power torsion component survives: $\mu_p$ is cyclotomic of weight $p+1$ on inertia, whereas the high weights differ from it even on the rotation subgroup of index at most three (the differences modulo $N$ are $-5p-1,-p-5$, and their triples have absolute values $<N$). In residue this separates the characters and therefore kills all local $p$-power torsion in the projected array. Restriction to the compatible marked good tame field scales a local symbol by a prime-to-$p$ degree.

There can be one or three $p$-places in the cubic case. Choose Cartan rotation representatives $b$ for the decomposition group cosets. The transported $A,D$ acquire factors $b^{5p+1},b^{N-4p}$. Both products $AD,A^pD^p$ acquire the same $\det b=b^{p+1}$ by (2), which is exactly removed upon transporting the exponent to the fixed global $\mu_p$. Thus the values of (6) add with the same sign across all the places, and their number is prime to $p$. Two ordinary units have trivial $p$-Hilbert symbol away from $p$ and at infinity. The nonzero (6) contradicts Hilbert reciprocity if the indicated global division were possible. Therefore the high packet is primitive in the ordinary units. Its irreducible image has the high type and is locally $p$-divisible at every $p$-place; Kummer over $L$ yields an everywhere unramified, $p$-split quotient of type $V_{N-4p}^\vee(1)=V_{5p+1}$. The same conclusion follows taking the conjugate partners in (2).

It remains to decide the unit status of $S$ without assuming the Cartan field is $\mathbf Q(\sqrt{-3})$. Use the auxiliary $I=\mathbf Q(\sqrt{-3})$, $D_I=I(\mu_p)$, and the one-dimensional $\Phi=\omega^3|_{\operatorname{Gal}(D_I/I)}$. Since $p$ is inert in $I$, its level-one type on a principal ideal is $n=3(p+1)$; $h(I)=1$ and the prime-to-$p$ conductor is one. The specialization of Gillard [§§2.3.2–2.3.2.2, printed II.12–13](https://www.numdam.org/article/STNG_1981-1982__10__A2_0.pdf#page=13) is as in the [quartic theorem](R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative.md): the sole ideal class and level-one translation give $S_n$, multiplied by the unit formal-coordinate factor and $12(-1)^{n-1}/n$. Both $n$ and $n-1$ are $p$-units. The Frobenius-conjugate characters coincide. At the full conductor-$(p)$ ray field the degree over $D_I$ is $(p+1)/6$, prime to $p$. The $\Phi$-part of the elliptic-unit kernel descends by norm and restriction, using Robert [Grenoble §2, printed IV.3–4](https://www.numdam.org/article/STNG_1978-1979__7__A4_0.pdf#page=4) and the absence of $\Phi$ in roots of unity. Thus $S\bmod p=0$ exactly when the elliptic-to-primary-unit map on this character has nonzero kernel.

For that abelian $D_I/\mathbf Q$, Charkani El Hassani–Gillard [Prop.3.3.1, §2.2 and Th.3.1.3, printed pp.33–36](https://www.numdam.org/item/10.5802/aif.1057.pdf#page=9) give the kernel test $\delta(\Phi^*)\vee\delta(\Phi\omega^{-1})$. Here $\Phi^*$ is the contragredient character in their §2.2; this is distinct from the modified Leopoldt notation in the 1982 paper. The odd extension of $\Phi^*=\omega^{-3}$ is the **untwisted** $\omega^{-3}$ on $\mathbf Q(\mu_p)$; the odd extension of $\Phi\omega^{-1}=\omega^2$ is $\epsilon_3\omega^2$ where $\epsilon_3$ is the quadratic character of $I$. The latter factor is always a unit. In fact $p=3d+2$, and the defining conductor-$3p$ Bernoulli sum, grouped by $r+bp$ for $1\le r<p,\ 0\le b\le2$, gives
$$
 B_{1,\epsilon_3\omega^2}
 =-\sum_{s=0}^d[3s+1]^2
 \equiv-\sum_{s=0}^d(3s+1)^2=2/9\bmod p .
$$
Here $\sum_b\epsilon_3(r+bp)=0$ and $\sum_b b\epsilon_3(r+bp)$ is $1,-2,1$ for $r=0,1,2\bmod3$, while $\sum_r[r]^2=0$. Consequently $S$ vanishes mod $p$ exactly if $p\mid B_{1,\omega^{-3}}$. The cited Theorem 3.1.3 then gives a nonzero class in the odd extension of $\Phi$, namely $\omega^3$. It is **trivial** on $\operatorname{Gal}(D_I/\mathbf Q(\mu_p))$; norm and extension of ideals identify its $p$-primary component with that in $\mathbf Q(\mu_p)$, as the relative degree is two. Inclusion $\mathbf Q(\mu_p)\subset L$ and $p\nmid[L:\mathbf Q(\mu_p)]$ carry it into the original ordinary class group. This completes the isolated case. Finally if $h=1$ and $\nu>1$ with integral $J$, the [ordinary mirror exact-depth theorem](R2119-the-exact-own-prime-depth-from-all-ordinary-mirror-units-at-the-first-global-exit.md) gives an unramified $p$-split Kummer quotient since the ordinary mirror unit depth is $\nu-1>0$. This last implication uses the existing first-exit class, without extrapolating (5) to unequal global and local depth. All calculations here are symbolic.


The remaining global problem includes the other own-prime types, nonintegral invariants, and fields whose ordinary class groups satisfy the necessary condition (1). No upper bound for the class numbers of these varying original fields is asserted, so (1) is not an absolute exceptional-prime bound.
