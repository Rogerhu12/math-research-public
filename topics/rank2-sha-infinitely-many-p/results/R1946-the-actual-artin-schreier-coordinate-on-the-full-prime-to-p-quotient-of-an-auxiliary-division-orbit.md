# R1946 — The actual Artin–Schreier coordinate on the full prime-to-p quotient of an auxiliary division orbit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-actual-artin-schreier-coordinate-on-the-full-prime-to-p-quotient-of-an-auxiliary-division-orbit.md)。以下保留全部证明正文。

# The actual Artin–Schreier coordinate on the full prime-to-p quotient of an auxiliary division orbit

Let \(E:y^2=x^3+225\) over \(K=\mathbf Q(\sqrt{-3})\), and let \(G\in K(S)\), \(S=x^3\), be the fixed six-unit projection of the complete conductor-90 translated function on the original 648 marks. It is regular at infinity, \(G(\infty)=0\), and has simple poles at the indicated primitive order-90 points modulo the six units. Retain only good primes of this fixed datum. Write \(d=\deg_E G\), which is independent of all subsequent choices. We describe the true second augmentation coefficient in one class of inert reductions, including the entire complementary subgroup.

Take a rational inert prime \(p>5\), let \(k=\mathbf F_{p^2}\), and put \(L=\mathbf F_{p^{2p}}\), with \(\sigma x=x^{p^2}\). Arithmetic Frobenius over \(k\) on the reduced curve is the endomorphism \([-p]\). Indeed its rational Frobenius has trace zero at inert primes by complex multiplication, and its quadratic equation is \(X^2+p=0\). The original function is defined over \(k\); its individual poles and residues may be taken in an algebraic closure.

## An auxiliary orbit with precisely the required primary part

Put
\[
 m=\Phi_p(-p)=(p^p+1)/(p+1).
\]
It is prime to \(p(p+1)\): modulo \(p+1\) the cyclotomic sum is \(p\). Every rational prime \(\ell\mid m\) has \(\operatorname{ord}_\ell(-p)=p\) and therefore \(\ell\equiv1\bmod p\). Moreover \(m\equiv1-p\bmod p^2\). Consequently at least one \(\ell\mid m\) has \(p\parallel(\ell-1)\), and it can be chosen with \(p\nmid v_\ell(m)\). Otherwise multiplication of the prime powers would give \(m\equiv1\bmod p^2\). All these auxiliary primes avoid the fixed old conductor once \(p\) is large.

Choose such an \(\ell\). When \(\ell\) splits in \(K\), take either prime \(\mathfrak l\mid\ell\) and use \(E[\mathfrak l]\); when \(\ell\) is inert, take \(\mathfrak l=(\ell)\) and use the whole \(E[\ell]\). Set \(D_0=(\mathcal O_K/\mathfrak l)^\times/\mu_6\). Let \(H\) be its subgroup of order prime to \(p\). The field-size factors are respectively \(\ell-1\) and \(\ell^2-1\). The prime \(p\) divides the applicable factor to exactly the first power, so
\[
                    D_0=H\times\langle -p\rangle ,
              \qquad |\langle-p\rangle|=p .
\]
Write \(N=|D_0|\) and \(Q\) for a generator of the division module. The \(N\) points \(s_a=S([a]Q)\) are pairwise distinct: away from its branch locus \(S:E\to\mathbf P^1\) has the six-unit orbits as fibers. All lie in \(L\). The monic polynomial \(D(X)=\prod_{a\in D_0}(X-s_a)\) belongs to \(k[X]\). Its irreducible factors have degree exactly \(p\), since \([-p]\) acts freely on each of these orbits.

Let \(z\in L\) satisfy \(\sigma z-z=1\). It exists by the additive trace theorem, since \(\operatorname{Tr}_{L/k}1=p=0\). Put \(u=z^p-z\in k\); then \(u^p+u=1\). In particular \(U^p-U-u\) is irreducible over \(k\). Write \(A=k[X]/D(X)\). Interpolate the unique polynomial of degree less than \(N\) satisfying
\[
             Y\bigl(s_{h(-p)^j}\bigr)=z+j,\qquad h\in H,\quad j\in\mathbf F_p.        \tag{1}
\]
Conjugating all arguments and values by \(\sigma\) sends \(j\) to \(j+1\); hence \(Y\in k[X]\). The algebra \(k[Y]\subset A\) satisfies the Artin–Schreier equation \(Y^p-Y=u\) and equals \(A^H\). Over the algebraic closure its \(p\) fibers are exactly the \(H\)-orbits, and it has degree \(p\) over \(k\). In particular \(A\) is free of rank \(N/p\) over this embedded field. Changing \(z\) translates \(Y\) by an element of \(k\). For every scalar \(a\), pullback adds the actual logarithm \(\log_{-p}(a\bmod H)\) to \(Y\). These properties fix the choice of section simultaneously on every irreducible factor of \(D\).

The degree of this polynomial coordinate is at least \(N/3\). Take \(\delta=\sqrt{-3}\) and write \(f_\delta(S)=S([\delta]P)\) for the descended map on the line. Its degree is three and it fixes infinity. For \(e=\deg Y\) the rational function \(Y(f_\delta(X))-Y(X)-\log_{-p}(\delta\bmod H)\) is nonzero because its first composition has degree \(3e\) and \(e>0\). Its polar degree is at most \(3e\): away from infinity only the composite has poles, and at infinity the pole of the composite has order at least the pole of \(Y\). By (1) it vanishes at all \(N\) distinct \(s_a\). This gives the claim without bounds on discrete logarithms.

### A split auxiliary factor for every inert study prime

There is an alternative choice that guarantees splitting in \(K\), since the actual coordinate \(S\) and original \(G\) factor through the six-unit quotient. Put \(X=-p\) and
\[
 M=\Phi_{3p}(X)=\frac{X^{2p}+X^p+1}{X^2+X+1},\qquad
 \alpha=\frac{X^p-\omega}{X-\omega^2}\in\mathcal O_K .
\]
The indicated quotient defining \(\alpha\) is polynomial because \(p\equiv-1\bmod3\). We have \(N\alpha=M\), \(M\equiv1+p\bmod p^2\), and neither \(3\) nor \(p\) divides \(M\). For \(3\), reduce \(X\equiv1\bmod3\) and use \(\Phi_{3p}(1)=1\). Every \(\ell\mid M\) has \(\operatorname{ord}_\ell(-p)=3p\), since this cyclotomic polynomial has primitive roots upon reduction in characteristic prime to \(3p\). Hence every factor is split and at least one satisfies \(p\parallel(\ell-1)\) and \(p\nmid v_\ell(M)\). At that prime use the genuine CM axis \(\mathfrak l\mid\alpha\). The ideals \((\alpha),(\bar\alpha)\) are relatively prime, since a common divisor would divide both \(X^p-\omega\) and \(X^p-\omega^2\), and \(3\nmid M\). Thus \(\mathcal O_K/(\alpha)\simeq\mathbf Z/M\). On the whole \(E[\alpha]\) one has \(\sigma^p=[\omega]\). It follows that every \(S\)-coordinate lies in \(L\), although the marked point itself need not do so. On the simple prime axis \(-p\) has exact order \(p\) after the six rotations. All the conclusions about \(A,H,Y\) apply to this choice.

There is an additional old-mark calculation on the original congruence \(p\equiv-1\bmod90\). The polynomial geometric sum gives
\[
 \alpha\equiv\sum_{i=0}^{p-1}\omega^{2i}=-\omega\pmod{90\mathcal O_K},
                  \qquad \alpha\equiv\omega^2\pmod{p\mathcal O_K}.
\]
The conductor-90 arithmetic CM character sends an ideal with a generator congruent to a unit \(v\bmod90\) to that generator divided by \(v\). Consequently \(\psi_{225}((\alpha))\equiv-\omega\bmod p\), and at least one oriented prime factor of \((\alpha)\) has \(\psi_{225}(\mathfrak l)\not\equiv1\bmod p\). This multiplicative argument need not select the same factor as the congruence \(M\equiv1+p\bmod p^2\).

## Three absolute traces, with fixed old polar evaluations

Take the genuine relative trace \(b=\operatorname{Tr}_{A/k[Y]}G(X)\). Under the embedding \(Y\mapsto z\) it is
\[
                            B=\sum_{h\in H}G(s_h).
\]
The pushed original column on the order-\(p\) quotient is therefore \(\sum_{j=0}^{p-1}\sigma^j B[(-p)^j]\). Define its augmentation coefficients \(M_i=\sum_{j=0}^{p-1}\binom ji\sigma^j B\). For \(0\le i<p\),
\[
            M_i=(-1)^i\sigma^i(\sigma-1)^{p-1-i}B.                          \tag{2}
\]
Indeed \(\sum_{j=0}^{p-1}[\sigma(1+T)]^j=(\sigma(1+T)-1)^{p-1}\) in characteristic \(p\). In a normal basis \(L\) is a free rank-one \(k[\langle\sigma\rangle]\)-module. Thus for \(1\le t\le p\), vanishing of \(M_0,\ldots,M_{t-1}\) is equivalent both to \(B\in(\sigma-1)^tL\) and to \(M_{t-1}=0\).

For the quadratic test write \(T_i=\operatorname{Tr}_{A/k}(Y^i G(X))\). Expansion on the full division set gives exactly
\[
                M_0=T_0,\qquad M_1=T_1-zT_0,\qquad
     2M_2=T_2-(2z+1)T_1+(z^2+z)T_0.                                      \tag{3}
\]
In particular the original pushed column lies in the cube of the augmentation ideal if and only if \(T_0=T_1=T_2=0\). Once the two lower moments vanish the quadratic coefficient equals \(T_2/2\in k\) under every translation of the chosen coordinate.

These traces can be evaluated solely at the fixed old poles. Write \(G(X)=\sum_B r_B/(X-a_B)\) in a splitting field of its pole divisor, with the original residues. Set
\[
 J_i(X)=Y(X)^iD'(X)\bmod D(X),\qquad \deg J_i<N .
\]
Simple partial fractions at the \(s_a\) give
\[
                    T_i=-\sum_B r_B\frac{J_i(a_B)}{D(a_B)}.               \tag{4}
\]
Indeed \(J_i(X)/D(X)\) has residue \(Y(s_a)^i\) at each \(s_a\) and vanishes at infinity. All displayed denominators at the old points are nonzero by prime-to-\(p\) torsion separation. Formula (4) keeps every \(H\)-coset entry. Changing the field of definition of the individual poles leaves this complete expression in \(k\).

## A quantitative distinction between a single Frobenius orbit and the full complementary trace

One may also take any point \(P\) on the much larger \(E[m]\); all these points are defined over \(L\), since \((-p)^p-1=-(p+1)m\). Apply (2) to \(B=G(S(P))\) without the complementary trace. For \(1\le t\le p\) the set of \(P\) at which its \((t-1)\)-st moment vanishes has at most
\[
                             d\,p^{2(p-t)}
\]
elements. Indeed the kernel of \((\sigma-1)^{p-t}\) has \(k\)-dimension \(p-t\), and the fixed nonconstant map \(G\circ S:E\to\mathbf P^1\) of degree \(d\) takes each finite value at most \(d\) times. There are no old polar points on \(E[m]\) for all large \(p\).

The \(\mathcal O_K/m\)-generators in \(E[m]\) number
\(m^2\prod_{\mathfrak l\mid m}(1-1/N\mathfrak l)\). Every rational prime divisor is \(1\bmod p\). Their number is less than \(p\), since \(m<p^{p-1}\) and each divisor exceeds \(p\). The product is therefore at least \((1-1/p)^{2p}\). Also \(m\ge p^{p-1}/2\). In particular the proportion of primitive points where the quadratic single-orbit moment vanishes is \(O_d(p^{-4})\). This estimate applies before summing over \(H\); (3) and (4) specify the additional cancellation that would have to be excluded to deduce the nonvanishing of the projected quadratic coefficient. The split construction gives the same quantitative estimate on the single CM module \(E[\alpha]\), of size \(M\asymp p^{2p-2}\). Its primitive fraction is \(\prod_{\ell\mid M}(1-1/\ell)\), bounded below by an absolute constant since every factor exceeds \(3p\) and there are fewer than \(2p\) of them. In counting fibers use the same map \(G\circ S\) on the geometric points; only its values have to lie in \(L\). The nonvanishing of the full complementary trace and the desired conclusion about the usual primary group remain open.
