# A split prime in the exponent of the original negative-square pole pair

Let \(p>37\) be an original exceptional prime on the negative-square pole locus, with Cartan field \(M=\mathbf Q(\zeta_3)\). Write \(u=a^d,\ v=b^d\) with \(p\mid d\), \(a,b\) distinct coprime positive integers and \((ab,6p)=1\). The original comparison gives \(p=2\bmod3\) and \(q\equiv\chi_M(q)\pmod p\) at each prime \(q\mid ab\). In particular \(a/b=\pm1\pmod p\). Only the first-power congruence is used. Put \(S=u^2-v^2\) and \(R=\prod_{q\ge5,\ 3\nmid v_q(S)}q\). We extend the oriented Eisenstein argument for inert primes in the exponent to a prime which splits in \(M\).

Choose \(\ell\mid d\) with
\[
  v_3(\ell-1)=1,\qquad 3^{(\ell-1)/3}\ne1\pmod\ell.
\]
Let \(D_\ell\subset\mathbf Q(\zeta_\ell)\) be the real cyclic cubic subfield. For \(n\mid2d\) write \(i=v_3(n)\ge1\), and require \(p\ell\mid n\). Among the prime divisors of \(n\), the only one congruent to \(1\bmod3\) is \(\ell\). Put
\[
   s=\operatorname{rad}(n)/(3\ell),\qquad c=3^i\ell,\qquad
   m=n/(cs),\qquad X=a^m,\quad Y=b^m.
\]
Thus \(p\mid s\). For \(i=1\) impose the explicit condition \(\ell\nmid\Phi_n(a,b)\), where \(\Phi_n\) is the homogeneous cyclotomic polynomial. A sufficient condition is \(n/\ell^{v_\ell(n)}\nmid \ell-1\). At \(i\ge2\) this sufficient condition always holds.

For a rational prime \(r\ne3\), put \(j_r=v_3(r^{\operatorname{ord}_3(r)}-1)\). Set \(e_\ell(r)=1\) if \(r\ne\ell\) is inert in \(D_\ell\), and \(e_\ell(r)=0\) otherwise. The latter convention includes the totally ramified prime \(\ell\). Attach three labels to primes by
\[
 r\mid b:\ 0,\qquad r\mid X^2-Y^2:\ 1,\qquad r\mid a:\ 2 .
\]
Only \(r\ne3\) are used. The prime 2 always has label 1, and the original \(p\) also has label 1. For any two primes \(r_1,r_2\) of different labels put \(b_i(r)=\max(0,j_r+e_\ell(r)-i)\). Then
\[
  \boxed{\quad \min_{Q\mid\Phi_n(a,b)} v_3(v_Q(\Phi_n(a,b)))
       \ \le\ \max\{b_i(r_1),b_i(r_2)\}.\quad}                 \tag{1}
\]
Every rational prime \(Q\) on the left has \(\operatorname{ord}_Q(a/b)=n\). In particular, two different labels with \(j_r+e_\ell(r)\le i\) force a noncubic valuation at this exact order. One can take 2 and any original pole dividing \(ab\) whenever \(i\ge\max\{2,j_r+e_\ell(r)\}\). The two-pole version also applies if the label at 2 has a larger bound.

## The auxiliary fields

Let \(K_i=\mathbf Q(\zeta_{3^i})D_\ell\), \(L_i=\mathbf Q(\zeta_{3^i},\zeta_\ell)\). Every \(K_i\) has class number prime to 3. Indeed \(K_1/M\) is cyclic cubic and ramifies just at the two primes over \(\ell\), both with ramification index three. Chevalley's ambiguous class number formula gives the order of its invariant class group as
\[
  \frac{3}{[\mathcal O_M^\times:\mathcal O_M^\times\cap N_{K_1/M}K_1^\times]} .
\]
A unit which is a local norm there has cubic residue in \(\mathbf F_\ell^\times\), since a preimage of valuation zero is a unit and the three conjugates have equal reductions. The residue of \(\zeta_3\) is not a cube because \(v_3(\ell-1)=1\). Thus the index is three. Every nonzero finite abelian 3-group acted on by a 3-group has a nonzero fixed element. This proves the base assertion. Next 3 is inert in \(D_\ell\) by the stated power test. Above 3 there is just one place of \(K_i\), the compositum of the unramified cubic extension and the totally ramified cyclotomic extension. The step \(K_{i+1}/K_i\) is cyclic cubic and totally ramified only there. The same formula now gives an invariant class number dividing \(h(K_i)\), proving the induction.

The degree \([L_i:K_i]=(\ell-1)/3=:g\) is prime to three. Write \(\zeta=\zeta_{3^i}\zeta_\ell\) for a primitive \(c\)-th root. Then \(N_{L_i/K_i}\zeta=\zeta_{3^i}^{g}\). The \(\ell\)-part disappears since the subgroup defining \(D_\ell\) contains complex conjugation on \(\mathbf Q(\zeta_\ell)\). The only roots of unity of \(K_i\) are \(\mu_{2\cdot3^i}\), since it is a subfield of \(L_i=\mathbf Q(\zeta_c)\) and does not contain \(\zeta_\ell\).

## A factor with a specified root

For \(e\mid s\) let \(e^{-1}\) in an exponent of \(\zeta\) denote its inverse modulo \(c\). The element
\[
  \alpha=\prod_{e\mid s}(X^{s/e}-\zeta^{e^{-1}}Y^{s/e})^{\mu(e)}
       \in\mathcal O_{L_i}
\]
is a specialization of a homogeneous monic polynomial. To see this, every root \(z\) of a factor satisfies \(z^s=\zeta\). Write \(z=\zeta_{cs}^h\) with the choice \(\zeta_{cs}^s=\zeta\), so \(h\equiv1\bmod c\). The factor for \(e\) vanishes exactly when \(e\mid h\). The Möbius sum therefore retains each primitive root of order \(cs\) with \(s\)-th power \(\zeta\) once and cancels all others. Taking the norm to \(\mathbf Q\) gives \(\Phi_{cs}(X,Y)=\Phi_n(a,b)\). The last identity uses \(\operatorname{rad}(m)\mid cs\).

No prime divides both \(ab\) and this value. If a prime \(Q\mid n\) divides it, then \(\operatorname{ord}_Q(a/b)=n/Q^{v_Q(n)}\) for odd \(Q\), by the cyclotomic factorization modulo \(Q\). The analogous characteristic-two formula would require the odd part of \(n\) to be one. All primes \(Q\mid n\) with \(Q=2\bmod3\) are thus impossible since \(3\mid n/Q^{v_Q(n)}\), and \(Q=3\) is impossible since \(p>37\) remains. The case \(Q=\ell\) was expressly excluded. Hence every divisor \(Q\) is prime to \(n\) and has exact order \(n\). In particular \(Q\equiv1\bmod n\) and splits completely in \(L_i\).

At each such \(Q\), exactly one prime of \(L_i\) divides \(\alpha\). In a chosen identification with \(\mathbf F_Q\), the reductions of \(\zeta\) at the primes above \(Q\) run once through the primitive \(c\)-th roots. Exactly one equals \((X/Y)^s\bmod Q\). The order \(cs\) of \(X/Y\) ensures that this root was retained in the polynomial. With \(\beta=N_{L_i/K_i}\alpha\), exactly one prime of \(K_i\) consequently divides \(\beta\) above \(Q\), with valuation \(v_Q(\Phi_n(a,b))\). The residue degree in this ideal norm is one.

## Comparing two primes at a time

Suppose \(3^j\) divides every \(v_Q(\Phi_n(a,b))\). The ideal of \(W=\beta/\bar\beta\) is a \(3^j\)-th power. As the class group of \(K_i\) has order prime to three, \(W=\epsilon\gamma^{3^j}\) for a global unit \(\epsilon\). Dividing by its conjugate gives \(W^2=(\epsilon/\bar\epsilon)(\gamma/\bar\gamma)^{3^j}\). The field is CM and every conjugate of the unit \(\epsilon/\bar\epsilon\) has absolute value one, so this ratio is a root of unity. Since 2 is invertible modulo \(3^j\), this proves \(W=\eta\delta^{3^j}\) with \(\eta\in\mu_{2\cdot3^i}\) and \(\delta\in K_i^\times\).

Put \(A=\sum_{e\mid s}\mu(e)e^{-1}=\prod_{q\mid s}(1-q^{-1})\bmod c\). Since each \(q\mid s\) is \(2\bmod3\), both \(A\) and \(gA\) are 3-adic units. At any prime above a labeled \(r\), the reductions of \(\alpha/\bar\alpha\) are \(1,\zeta^A,\zeta^{2A}\) for labels \(0,1,2\), respectively. At \(r\mid X\), evaluate the two constant terms. At \(r\mid Y\), use their identical leading terms. For label 1 use \(X/Y=1\) or \(-1\) in the residue field. In each factor the ratio is \(\zeta^{e^{-1}}\) times a sign. If \(X/Y=1\) the signs cancel because \(s>1\); for \(X/Y=-1\) the residual sign may be retained since it is a \(3^j\)-th power. No denominator vanishes, even at \(r=\ell\), since the residual \(3^i\)-th root remains primitive. Taking the norm gives the corresponding \(3\)-parts \(\zeta_{3^i}^{gA t}\) at label \(t\), in the sense of the quotient by \(3^j\)-th powers. Here \(\delta\) is a unit at every labeled place, so reduction is valid.

The residue degree in \(K_i\) is the least common multiple of \(\operatorname{ord}_{3^i}(r)\) and the residue degree \(1\) or \(3\) in \(D_\ell\), including \(r=\ell\) with the latter degree one. Thus if \(f\) denotes this degree,
\[
  v_3(r^f-1)=\max(i,j_r+e_\ell(r))=i+b_i(r).
\]
Write the \(3\)-part of the one global \(\eta\) as \(\zeta_{3^i}^{a_0}\). In a cyclic group whose 3-part has order \(3^{i+b_i(r)}\), its subgroup of order \(3^i\) is generated by a \(3^{b_i(r)}\)-th power of a generator of the 3-part. If \(j>b_i(r)\), reduction of \(W=\eta\delta^{3^j}\) forces \(a_0\equiv gA t\bmod3\). This implication also holds for \(j>i\). Two different labels give incompatible classes modulo three. This proves (1).

## Passing to the original valuation

Take any finite set \(\mathcal N\) of distinct orders satisfying the hypotheses and the noncubic conclusion of (1), allowing \(\ell\) to vary. Define
\[
 E=\prod_{\substack{Q\mid 2d,\ 3\nmid v_Q(2d)\\
                     n\mid Q-1\text{ for some }n\in\mathcal N}}Q .
\]
For an individual witness \(Q\) of order \(n\), the lifting-the-exponent formula gives
\[
 v_Q(S)=v_Q(\Phi_n(a,b))+v_Q(2d).
\]
Every witness therefore divides \(R E\). Witnesses belonging to different orders are different rational primes. Consequently
\[
   \omega(R)\ge |\mathcal N|-\omega(E), \qquad
   RE\ge\prod_{n\in\mathcal N}(n+1).
\]
This accounts for extra prime divisors of an arbitrary common exponent \(d\). For all orders with \(i\ge2\), only primes \(Q\equiv1\bmod9\) can enter \(E\). If the split primes in \(d\) are all \(4,7\bmod9\), there is no loss for these orders.

For instance \(\ell=7\) has \(3\) inert and \(2\) inert in \(D_7\). When \(d=2^k3^s7^v p^h\), every \(n=2^j3^i7^w p^t\) with \(0\le j\le k+1\), \(1\le w\le v\), \(1\le t\le h\), and \(2\le i\le s\) satisfying \(i\ge j_r+e_7(r)\) for one pole \(r\mid ab\), gives a distinct split active prime of \(S\). The orders with \(7\nmid n\) can be treated by the earlier inert-prime argument. For \(\ell=31\), \(2^{10}=1\) and \(3^{10}=25\bmod31\). The prime 2 already calibrates the middle label at \(i=1\), and \(31<p\) excludes the exceptional top prime. For \(d=2^k3^s31^v p^h\), if one pole \(r\mid ab\) has \(j_r=1\) and splits in \(D_{31}\), all the \((k+2)svh\) orders containing \(31\) above give true active primes, apart from a possible LTE loss at \(Q=31\) which is actually impossible since \(Q\equiv1\bmod p\). Thus these orders include the first true \(3\cdot31p\) and \(6\cdot31p\) components for \(s,v,h\ge1\).

For the class number step see the proof of Chevalley's formula in F. Lemmermeyer, *The ambiguous class number formula revisited*, Theorem 1, [author's manuscript](https://arxiv.org/abs/1309.1071).
