# A single valuation test for arbitrarily many twist primes on each Eisenstein branch

Take $p>73$ prime with $p\equiv1\bmod8$, $J=J_{\rm ns}^+(p)$, and the local dyadic Eisenstein good Hecke order $\mathcal T$ of [the full support theorem](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md). Fix a geometric eigenform $f$ in this localization and a 2-adic embedding as there. Use $v_2(2)=1$.

**Theorem (proved).** Take any finite set $R$ of odd primes different from $p$ with
$$
                       v_2(a_r(f)-1-r)\le1\qquad(r\in R).           \tag{1}
$$
For $\chi_R=\prod_{r\in R}\chi_{r^*}$, $r^*=(-1)^{(r-1)/2}r$, one has
$$
      \operatorname{ord}_{s=1}L(f\otimes\chi_R,s)
                     =\frac{1+\chi_R(-1)}2 .                       \tag{2}
$$
This also gives the rank over the coefficient field of the twisted modular abelian variety. All Galois conjugates have this rank. The assertion includes the equality case of (1), even for a nonmaximal local Hecke order and for a system of higher principal inertia order. In particular the number of twisting primes is unrestricted.

The new features compared with [the negative prime-discriminant family](R2119-the-complete-character-rank-table-in-the-nonsquare-multiquadratic-field.md) are the choice of split as well as inert auxiliary primes in the CM field, and multiplication by **all** elements of an ideal of the normalization supported at the chosen field. This keeps the information at the boundary $v_2=1$.

## 1. A triangular relation with even-degree error terms

The empty set is covered by the full support theorem. Otherwise choose a prime $q>3$ outside $R$, $q\equiv3\bmod4$, nonsquare modulo $p$, such that for $K=\mathbf Q(\sqrt{-q})$
$$
                     \chi_K(r)=(-1)^{(r-1)/2}\qquad(r\in R).
$$
The conditions follow by CRT and Dirichlet. Thus $p$ is inert, the maximal order has odd class number $h$, and the units are just the signs. For $S\subset R$ let $G_S$ be the ring class group of conductor $\prod_{r\in S}r$ and $P_{S,a}$ its canonical CM marks on the nonsplit normalizer. With $\xi_r=\chi_{r^*}\circ N_{K/\mathbf Q}$ put
$$
  Z_S=\sum_{a\in G_S}\prod_{r\in S}\xi_r(a)P_{S,a},
 \qquad
  D_S=\sum_{\substack{a\in G_S\\\xi_r(a)=-1\ (r\in S)}}P_{S,a}.
$$
At $S=\varnothing$ these are the same unsigned trace of degree $h$. For $S\ne\varnothing$, $Z_S$ has degree zero and
$$
                  \deg D_S=h\prod_{r\in S}\frac{r-\chi_K(r)}2
                       \quad\text{is even}.                       \tag{3}
$$
Indeed the local kernel for forgetting a new prime is the residue-unit group of the split or unramified quadratic algebra modulo scalars, of size $r-\chi_K(r)$. The norm induces its nontrivial quadratic character, since it is surjective on units and gives a square on scalars. These characters are independent on the product of the local kernels by the ring class exact sequence. Every factor in (3) is even by the choice of $K$. The divisors are defined over a finite multiquadratic field $F$ unramified at $p$, for instance the compositum of $K$ and the fields of the $r^*$. These facts use the same reciprocity and conductor calculation as [the genus-divisor theorem, §§1 and 5](R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors.md).

Write $x(D)=[D-(\deg D)c]$ modulo torsion, for a geometric cusp $c$. Work first with rational coefficients. For each $S$,
$$
 (-2)^{|S|}x(D_S)=
 \sum_{U\subseteq S}(-1)^{|S|-|U|}
        \prod_{r\in S\setminus U}
          \big(T_r-d_r\chi_U(r)\big)\,x(Z_U),\qquad
                      d_r=1+\chi_K(r).                            \tag{4}
$$
Expand $\prod_{r\in S}(\xi_r-1)$ and sum over the classes. For the term indexed by $U$ the signs descend to conductor $\prod_{r\in U} r$. In raising that conductor by a new $r$, every descending target has a unique ascending kernel, and horizontal terms occur precisely in the split case. The two horizontal permutations have weights $\chi_U(r)$ because the ideals and their inverses have the same quadratic character, with norm $r$. This proves (4) by iteration. There are no unit factors and the cusp correction works by Manin–Drinfeld.

## 2. An integral coefficient at the initial trace

Let $E$ be the local field factor of $\mathcal T[1/2]$ selected by $f$, $\mathcal O$ its integers and $\mathfrak p_E$ its maximal ideal. Work in that rational factor of the Mordell–Weil group, using the real cyclotomic cusp field as well as $F$ if necessary. Set
$$
             l_r=a_r(f)-d_r,\qquad l_S=\prod_{r\in S}l_r.
$$
Since $r+1-d_r$ is divisible by four, $v_2(l_r)\le1$, so $l_r\ne0$ and $2/l_r\in\mathcal O$. For every $U$ the ratio
$$
                   \frac{a_r(f)-d_r\chi_U(r)}{l_r}
                       \ \in\ 1+\mathfrak p_E
$$
because the numerator differs from the denominator by zero or four. Divide (4) by $l_S$, putting $Y_U=x(Z_U)/l_U$ on this factor. The system is triangular with diagonal one, and modulo $\mathfrak p_E$ its coefficients on the $Y_U$ are all one. In particular
$$
                     Y_R=\sum_{S\subseteq R} c_S x(D_S)
         \quad\text{with}\quad c_S\in\mathcal O,\qquad
                                      c_\varnothing\in\mathcal O^\times.       \tag{5}
$$
For the last assertion, in the formal inverse system the initial coefficient for $Y_\varnothing$ is one. For each nonempty $S$ its reduced value is the negative sum of its values at the $2^{|S|}-1$ proper subsets, hence one by induction in characteristic two. Only the coefficient of $x(D_\varnothing)$ is tracked here.

## 3. Detecting (5) without division in the integral Hecke order

Choose an odd prime $\ell$ splitting completely in $F$, congruent to three modulo four and nonsquare modulo $p$. This is possible by taking $\ell$ a square modulo all the odd primes underlying $F$ and then using CRT and Dirichlet. Set $t=T_\ell-1-\ell$ and $b(D)=[tD]$. At a place of $F$ over $p$, use the geometric Eisenstein component $C_E$ of the full support theorem (the subscript here denotes Eisenstein). It is free of rank one over $\mathcal T/s\mathcal T$, with $s=A-2$ the inertia trace minus two.

The component of $b(D_\varnothing)$ generates $C_E$. Indeed $\ell$ splits in $\mathbf Q(\sqrt{-p})$ with odd class exponent in the cyclic 2-Sylow by its two negative genus signs. In the $Y$-calculation of [the common-factor theorem](R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source.md), the odd class component is discarded and an odd power of the chosen generator still gives an operator of exact $Y$-order two. The same calculation therefore applies. Moreover the components of $b(D_S)$ for nonempty $S$ belong to $\mathfrak m C_E$, with $\mathfrak m$ the maximal ideal of $\mathcal T$. To see this, apply $t$ to the degree-zero divisor $hD_S-(\deg D_S)D_\varnothing$ and use (3). The integral degree-zero class is defined over $F$ unramified at $p$, hence specializes to the original geometric component group, identified in [the full torsion theorem](R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md). The scalar $h$ is odd and $t\in\mathfrak m$. No rationality of the individual vertices at $p$ is needed.

Embed $E$ as the selected direct summand of $\mathcal T[1/2]$ and let $\mathfrak a=\varpi^j\mathcal O$ be the largest fractional $\mathcal O$-ideal in that field contained in $\mathcal T$, with $\varpi$ a uniformizer. Such $j$ exists by commensurability of full lattices. Then
$$
                           \mathfrak a\not\subset s\mathcal T.        \tag{6}
$$
Indeed $s$ has nonzero coordinate in every field factor and strictly positive valuation in $E$ by the dyadic type calculation. Containment would imply $s_E^{-1}\mathfrak a\subset\mathcal T$, contrary to maximality.

If $Y_R$ were zero, multiplication of (5) by **each** $u\in\mathfrak a$ would give a relation modulo torsion with integral local Hecke coefficients $u c_S\in\mathcal T$. This forces
$$
                      \sum_{S\subseteq R}u c_S b(D_S)=0
$$
in the localized completed Mordell–Weil group including torsion. In fact $T_\ell-\sigma_\ell-\ell\sigma_\ell^{-1}$ kills torsion over the compositum of $F$ with the real cyclotomic cusp field, by unramified good reduction at $\ell$ and the odd-prime formal logarithm. Here $\sigma_\ell$ is arithmetic Frobenius, trivial on $F$. The operator sends $[D-(\deg D)c]$ to $b(D)$ by the exact cusp identity in [the torsion removal argument](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md). It commutes with the good operators and this argument extends by completion.

In the basis $b(D_\varnothing)$ of $C_E$ write the component coordinates of $b(D_S)$ as reductions of $z_S\in\mathcal T$, choosing $z_\varnothing=1$ and all other $z_S\in\mathfrak m$. Specializing the last relation gives
$$
               u\left(c_\varnothing+\sum_{S\ne\varnothing}
                                 c_S(z_S)_E\right)\in s\mathcal T
                            \qquad (u\in\mathfrak a).
$$
The indicated parenthesis is a unit of $\mathcal O$, since the field projection sends $\mathfrak m$ into $\mathfrak p_E$. Multiplication by that unit permutes $\mathfrak a$, contradicting (6). This proves nonvanishing on the selected field.

## 4. Twisted ranks

The signed divisor comes from the nontrivial ring class character $\chi_R\circ N_K$ of conductor $\prod_{r\in R}r$. Its induction is $\chi_R\oplus\chi_R\chi_{-q}$. One character is even and the other odd. The toric height argument in [the genus-divisor theorem, §§4–6](R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors.md) applies directly to this character. In particular both characters are unramified at $p$, their product there is the unramified quadratic, the level is $p^2$ and the finite quaternion algebra for the height formula is split. The shared odd conductor primes can be split or inert in $K$. The two coprime parts of the discriminants are $1$ and $-q$, and the common prime factors have the local norm characters just computed. The height proof only needs these local sign and conductor facts. The auxiliary splitting assumptions on odd primes in that theorem were used for its component detection, replaced here by §§1–3. The nonzero projected class thus gives nonzero derivative for the even twist and nonzero central value for the odd twist. Rational support gives the same implication at every conjugate. This proves (2) and the rank assertion by the rank theorem cited there.
