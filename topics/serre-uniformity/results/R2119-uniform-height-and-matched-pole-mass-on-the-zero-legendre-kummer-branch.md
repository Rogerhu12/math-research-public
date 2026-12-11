# Uniform height and matched pole mass on the zero Legendre Kummer branch

**Proved.** Let \(E/\mathbf Q\) be an original non-CM exceptional curve at a sufficiently large prime \(p\), with actual nonsplit Cartan normalizer image, Cartan quadratic field \(K\), and \(J=j(E)\). Put \(L=\mathbf Q(E[2])\), \(H=h(J)\), and
$$
 J=A/B,\qquad (A,B)=1,\quad B>0,\qquad W_\infty=\log^+|J|.
$$
Let \(\lambda\in L\) be an ordered Legendre parameter. Suppose
$$
                    \lambda,\ 1-\lambda\in L^{\times p}.             \tag{1}
$$
There are absolute effective constants such that
$$
             W_\infty\ll(1+H/p)\log(2p).                             \tag{2}
$$
Among the true poles \(q\) of \(J\), let \(S\) consist of those at which the Fermat phase defined below is nontrivial. Then
$$
 \sum_{q\notin S}(-v_qJ)\log q\le 2H/p+O(1),                         \tag{3}
$$
where the sum is over true poles. Every \(q\in S\) has all of the following properties.
    
* The two-division field is unramified at \(q\).
* The pole order \(-v_qJ\) is divisible by \(2p\).
* The two-division Frobenius has sign
  $$
                    \chi_2(q)=q\bmod p=\chi_K(q)\in\{1,-1\}.        \tag{4}
  $$
  Here \(\chi_2\) is the sign of the permutation of the three nonzero two-torsion points.

Consequently
$$
             \sum_{q\in S}(-v_qJ)\log q
                         \ge (1-O(\log(2p)/p))H.                    \tag{5}
$$
In particular, for all sufficiently large \(p\), the integral-\(J\) case of (1) is impossible. The constants do not depend on \(L\), its discriminant, its class group, or its units.

The fixed-five-field calculation in [R1300](R1300-original-archimedean-height-and-weighted-Fermat-cusp-denominators.md) already establishes the corresponding estimate for the CM comparison powers in those five fields. The point here is the uniform extension of the zero-class branch to every actual two-division field and both signs of \(J\). The [earlier rational-trace argument](R2119-the-denominator-mass-and-common-signs-of-the-original-fermat-phases.md) gives a two-thirds mass bound for positive \(J\) under a cubic-mark power hypothesis. We use the two actual powers in (1), and obtain (5) for negative \(J\) as well.

## 1. The bounded-degree roots

The six anharmonic parameters are
$$
 \lambda,\quad 1-\lambda,\quad \lambda^{-1},\quad
 (1-\lambda)^{-1},\quad \frac{\lambda}{\lambda-1},\quad
 \frac{\lambda-1}{\lambda}.
$$
For every one of these parameters \(\mu\), both \(\mu\) and \(1-\mu\) are \(p\)-th powers in \(L\). This follows from (1), since their expressions are signed monomials in \(\lambda,1-\lambda\), and \(p\) is odd. Fix the unique root
$$
                           \delta_\mu^p=1-\mu,\qquad\delta_\mu\in L.
$$
Uniqueness holds because \([L:\mathbf Q]\le6<p-1\), so \(L\) contains no nontrivial \(p\)-th root of unity.

The fixed degree-six morphism
$$
                     J=256\frac{(1-\mu+\mu^2)^3}{\mu^2(1-\mu)^2}
$$
and the elementary height comparison for a fixed rational morphism give, uniformly among the six parameters,
$$
                  h(1-\mu)=H/6+O(1),\qquad
                  h(\delta_\mu)=H/(6p)+O(1/p).                      \tag{6}
$$
All degrees here are at most six. No choice of a unit basis is involved.

## 2. The archimedean estimate

If \(|J|\) is bounded by an absolute constant, (2) follows immediately. Otherwise, at any complex embedding, one of the six parameters can be chosen with \(|\mu|\le1/2\), and the displayed rational formula gives
$$
                     W_\infty\le 2\log|\mu|^{-1}+O(1).              \tag{7}
$$
For example, outside neighborhoods of \(0,1,\infty\) the same formula has an absolute bound, while each of those neighborhoods is moved to \(0\) by an anharmonic transformation.

Put \(\delta=\delta_\mu\). Use a principal logarithm of \(\delta\), and choose an integer \(k\), with \(|k|\le p+1\), for which
$$
       \Lambda=p\log\delta-2k\log(-1)=\operatorname{Log}(1-\mu).
$$
This form is nonzero because \(\mu\ne0\). Moreover
$$
                        |\Lambda|\le2|\mu|.
$$
The Baker–Wüstholz lower bound for a nonzero linear form in at most two logarithms, with degree at most six and coefficients \(O(p)\), gives
$$
                \log|\Lambda|\ge
                         -C(1+h(\delta))\log(2p).                  \tag{8}
$$
Indeed the modified height of \(-1\) is bounded, and that of \(\delta\), with the chosen logarithm, is at most an absolute multiple of \(1+h(\delta)\). If \(\delta\) is a root of unity, its degree bounds its order absolutely, and the same inequality follows directly from the finitely many possible nonzero values of \(1-\delta^p\).

One reference for the precise logarithmic-form bound is A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, Journal für die reine und angewandte Mathematik 442 (1993), 19–62. The quantitative statement is also displayed in G. Wüstholz, *One Century of Logarithmic Forms*, in *A Panorama in Number Theory or the View from Baker's Garden* (2002), §5, [publisher's excerpt, p. 6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf). Only the bounded-degree, two-logarithm case is used here.

Combining (6)–(8) proves (2).

## 3. The principal phases and their total weight

All true poles of the original exceptional curve satisfy
$$
                          q\ne2,p,\qquad q\equiv\pm1\pmod p.
$$
These are the original Tate-curve restrictions. At a place \(w\) of \(L\) above such a pole choose an anharmonic \(\mu\) with \(v_w(\mu)>0\), and normalize \(v_w(q)=1\). The invariant formula gives
$$
                            -v_qJ=2v_w(\mu).                        \tag{9}
$$
The element \(\delta_\mu\) is a unit at \(w\), and its reduction \(\zeta_w\) is a \(p\)-th root of unity.

There are exactly two anharmonic parameters with positive valuation at \(w\). They are \(\mu\) and \(\mu/(\mu-1)\). Their roots \(\delta\) are mutual inverses, since
$$
                1-\frac{\mu}{\mu-1}=\frac1{1-\mu}
$$
and the \(p\)-th root in \(L\) is unique. A change of the place \(w\) acts through a Galois conjugation and the same relabeling. Thus the condition \(\zeta_w=1\) is intrinsic to the rational prime \(q\). Call it a principal phase and define \(S\) by the opposite condition.

At a principal phase, the factorization
$$
          \mu=1-\delta_\mu^p
                   =(1-\delta_\mu)(1+\delta_\mu+\cdots+\delta_\mu^{p-1})
$$
has second factor a unit because \(q\ne p\). Hence
$$
                       v_w(\mu)=v_w(1-\delta_\mu).                  \tag{10}
$$
Sum (9)–(10) over principal-phase places, with the usual normalized local height weights. Assign a place to one of its two possible \(\mu\)'s. Each of the six possible choices contributes at most the height of \(1-\delta_\mu\), so
$$
 \begin{aligned}
 \sum_{q\notin S}(-v_qJ)\log q
   &\le2\sum_{\mu}h(1-\delta_\mu)\\
   &\le2\sum_\mu\{h(\delta_\mu)+\log2\}\\
   &\le 2H/p+O(1).
 \end{aligned}
$$
The first inequality uses \(h(z^{-1})=h(z)\) to bound the positive finite valuations of \(z\). This proves (3).

## 4. The nonprincipal phases preserve the actual signs

At a pole, decomposition preserves the unique cusp of the Legendre line to which the parameter reduces. Its permutation on the two nearby roots is therefore either the identity or their transposition. In the first case it fixes \(\delta_\mu\), and in the second case it sends \(\delta_\mu\) to its inverse, by the identity in §3.

Inertia acts trivially on prime-to-\(q\) roots of unity in the residue field. If the two-division inertia contained the transposition, it would also send \(\zeta_w\) to \(\zeta_w^{-1}\). A nontrivial root of odd order \(p\) cannot satisfy this. Thus \(L/\mathbf Q\) is unramified at every \(q\in S\). Frobenius then gives
$$
                           \zeta_w^q=\zeta_w^{\chi_2(q)},
$$
so \(q\equiv\chi_2(q)\pmod p\). The actual Tate representation in the nonsplit normalizer gives \(q\equiv\chi_K(q)\pmod p\). Since \(p>2\), the two signs agree, proving (4).

The positive valuation \(v_w(\mu)\) is a multiple of \(p\), by (1) and the signed-monomial formulas. It is an integer at the unramified place. Equation (9) therefore gives \(2p\mid-v_qJ\). In particular, when \(q\equiv1\pmod p\), the two-division field is split locally, and when \(q\equiv-1\pmod p\) it is the unramified quadratic extension. This also follows directly from the local Tate description \(L_w=\mathbf Q_q(\sqrt{Q_{\rm Tate}})\).

## 5. The height comparison and its remaining scope

For rational \(J\),
$$
                           H=\log B+W_\infty.
$$
The original exceptional-height estimate \(H\gg p\) is recalled, with its source, in [the simultaneous archimedean estimate](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md). Thus (2) implies \(W_\infty/H=O(\log(2p)/p)\). Combining this with (3) proves (5). If \(B=1\), the same equations would give
$$
                         1\ll \log(2p)/p,
$$
which fails for all sufficiently large \(p\).

Condition (1) is still a hypothesis. The nonzero standard Kummer classes have not been excluded, and (5) permits unbounded denominators supported on the specified nonprincipal phases. The theorem does not bound those denominators.
