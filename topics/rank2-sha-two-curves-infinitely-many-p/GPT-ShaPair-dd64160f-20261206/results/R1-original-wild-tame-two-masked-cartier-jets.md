# R1 — Exact transfer of the original wild–tame coefficient to two twisted Cartier jets

**Proved intermediate result; neither infinitude nor whole Sha finiteness is proved.** This continues c9c9 R47 and 3a7a9a81 R1 at their actual original mixed coefficient, not the supersingular signed rows or the shifted diagonal indices.

## 1. Setting and result

Use all the hypotheses, the two fixed original functions $g_d$, and the operator $U_p=(D^p-a_pD)/p!$ of [c9c9 R47](../../Astra-ShaPair-c9c9d1e4-20261205/results/R47-the-full-wild-tame-coefficient-on-the-fixed-old-pole-set.md) (blob b3491e4bf573a30602dce56b375568967785b7c6). Here $E=E_1$, $d\in\{137,219\}$, $\omega=dx/(2y)$, and $D$ is the invariant derivation dual to $\omega$. At a sufficiently large ordinary split study prime $p$, let $\alpha=\bar\pi\bmod\pi=a_p\bmod p\ne0$. For an allowed inert auxiliary prime $q\equiv1\bmod p$, let $L(u)=\lambda_q(Nu)$ and $c=\lambda_q(p)\ne0$. The genuine mixed coefficient is a specified nonzero scalar times
$$W_d=\sum_{u\in\mathbf F_{q^2}^\times}L(u)K_{d,p}(C_u),\qquad K_{d,p}=\bar U_p D^{p-2}\bar g_d.$$
Nonzero $W_d$ is a sufficient witness of usual primary finiteness by R47(1) and its registered original comparison. We do not assume it.

Use the actual $P,V,\zeta,B_q$ of [3a7a9a81 R1](../../GPT-ShaPair-3a7a9a81-20261206/results/R1-original-wild-tame-division-polynomial-artin-schreier-trace.md) (proof blob 57a8dbe9ba1977b6778653631e8db703f6fefe3d). Denote the quotient map by $s=x^2:E\to\mathbf P^1$, using $s$ rather than the local coordinate below, and put
$$\eta=s^*(B_q(s)\,ds),\qquad \eta_0=s^*(P'(s)/P(s)\,ds).$$
These are actual meromorphic differentials, not arbitrary choices of local germs. Over an algebraic closure of the residue field, use the same ordinary Igusa multiplicative coordinate $T$ translated to every old pole $A$ of either function $g_d$. Write $X=1+T$. The formal period $b$ of R47 is an unramified unit, $\omega=b^{-1}dX/X$, and $\bar b^{p-1}=\alpha$. In all residue-field formulas below write $b$ for its reduction. Define the actual old residue $r_{d,A}=\operatorname{Res}_A(\bar g_d\omega)$.

For $1\le k<p$ set $f_p(k)=(k^{p-1}-1)/p\bmod p$ and use the two polynomials
$$F_p(X)=\sum_{k=1}^{p-1}k^{-1}X^k,\qquad Q_p(X)=\sum_{k=1}^{p-1} f_p(k)X^k.$$
Here the subscript $p$ indicates dependence on the study prime. Let $\mathscr C$ be the absolute (inverse Frobenius semilinear) Cartier operator in the translated formal disk. Define the two regular differentials
$$\mathscr C(Q_p(X)\eta)=u_A(T)dT,\qquad
  \mathscr C(F_p(X)\eta)=v_A(T)dT.$$
The same two masks and the same actual $\eta$ are used for both old rows, with the coordinates translated to their respective old points.

**Exact identity.**
$$
\boxed{\quad W_d=c\alpha^2 b
  \sum_{A\ {\rm old\ pole\ of}\ g_d}r_{d,A}
       \big(u_A(0)+v_A(0)+v_A'(0)\big)^p.\quad}       \tag{1}
$$
The order-one jet here is a jet *after* twisted Cartier; computing it may require the original depth of $\eta$. There is no claim that the two masks are fixed as $p$ varies or that the actual sum is nonzero.

In addition, the untwisted actual differential satisfies the exact affine Cartier equation
$$\mathscr C(\eta)=\eta-\eta_0,\qquad
  \mathscr C(\eta_0)=\eta_0.                         \tag{2}$$
This equation alone does not determine the twisted Cartier jets in (1).

## 2. Proof: the local complete polar part, including the period correction

Lift to the unramified characteristic-zero formal disk used in R47. Old torsion orders are prime to $p$, so their points and the simple-pole expansions have integral lifts outside the fixed exceptional set. At an old point, a simple pole of $g_d$ has polar part $r b/(X-1)$ with $r=\operatorname{Res}_A(g_d\omega)$; the difference from this polar part is regular and integral. Indeed $\omega=b^{-1}dT/(1+T)$ and the residue is precisely the $T^{-1}$ coefficient of $g_d$ divided by $b$. The invariant differential operator is $D=bX\,d/dX$ exactly.

Set $m=p-1$ and, temporarily in characteristic zero,
$$U(n)=\frac{b^p n^p-a_pb n}{p!},\qquad A_b=\frac{b^p-a_pb}{p!}.$$
Both quantities are integral for every nonnegative integer $n$ because $b^{p-1}\equiv a_p\bmod p$ (R47), $n^p\equiv n\bmod p$, and $v_p(p!)=1$. The regular part of $g_d$ contributes no pole to $U_pD^{p-2}g_d$: on integral regular functions $D^p-a_pD$ is zero modulo $p$, and the quotient is integral and regular, as in R47. Thus it suffices to apply the operator to $rb/(X-1)$. Its auxiliary Taylor expansion at $X=0$ is $-rb\sum_{n\ge0}X^n$; this is just a rational-function calculation, not a change of the local old point $X=1$. The resulting function is
$$-r b^{p-1}\sum_{n\ge0}n^{p-2}U(n)X^n.$$
All its Taylor coefficients are integral and it has a denominator which is a power of $1-X$, with constant coefficient one. Consequently reduction coefficientwise agrees with reduction of the rational function (multiply by that denominator first).

Now reduce. Terms with $p\mid n$ disappear. For $n=k+pj$, $1\le k<p,\ j\ge0$, binomial expansion modulo $p^2$ gives $(k+pj)^p\equiv k^p\bmod p^2$. Wilson's formula $(p-1)!\equiv-1\bmod p$ yields the **complete** affine dependence on the block number $j$:
$$U(k+pj)\equiv U(k)+\alpha b j,\qquad
  k^{-1}U(k)\equiv A_b-b^p f_p(k) \pmod p.$$
For the second equality subtract $A_b$ before dividing: $U(k)/k-A_b=b^p(k^{p-1}-1)/p!$. No factorial with nonunit reduction has been discarded. Write $S(X)=\sum_{k=1}^{p-1}X^k$. Since $n^{p-2}\equiv k^{-1}$, summing the blocks and using $\sum_{j\ge0}jZ^j=Z/(1-Z)^2$ gives, modulo $p$, the full rational representative of the local polar part:
$$-r\alpha\left(
   \frac{A_b S(X)-b^p Q_p(X)}{1-X^p}
  +\frac{\alpha b X^p F_p(X)}{(1-X^p)^2}
  \right).$$
Here and below $A_b$ also means its integral reduction. Since
$$\frac{S(X)}{1-X^p}=\frac1{1-X}-\frac1{1-X^p}
                    =-\frac1T+\frac1{T^p},\qquad b^p=\alpha b,$$
we obtain
$$K_{d,p}\equiv
r\alpha A_b(T^{-1}-T^{-p})
-r\alpha^2 b\left(\frac{Q_p(X)}{T^p}
                     +\frac{X^pF_p(X)}{T^{2p}}\right)
        \pmod{\text{regular at }A}.                  \tag{3}$$
In particular the highest pole is $2p-1$ as in R47: $F_p(1)=0$ and $F_p'(1)=-1$ in the residue field. The calculation specifies all lower polar coefficients as well as the top coefficient.

## 3. Exact cancellation of the first term in (3)

This is a cancellation of the *original* sum, not a termwise assertion. The primitive mass vanishing in R47 implies
$$\sum_{u\ne0} L(u)D^{p-1}\bar g_d(C_u)=0.             \tag{4}$$
Indeed R47 writes this sum as the reduction of $b^{p-1}M_{p-1}$ for the actual horizontal translated row, and $M_{p-1}\equiv0$. There is also an unweighted identity with precisely the same function. Applying arithmetic Frobenius to (4) and reindexing $u$ by $\pi u$, the norm labels satisfy $L(\pi u)=L(u)+c$, and $D^{p-1}\bar g_d$ is defined over $\mathbf F_p$. This gives
$$0=-c\sum_{u\ne0}D^{p-1}\bar g_d(C_u);$$
as $c\ne0$ the unweighted sum is zero. This argument does not assert a general unweighted vanishing for arbitrary kernels.

At a $q$-division point the residue of $\eta$ is $L(u)/c+\zeta$, as proved in 3a7a9a81 R1; the map $s$ is unramified there. That proof shows $\eta$ has no further poles, in particular none at $O$ or the two-torsion. The two sums just established therefore imply
$$\sum_{A\ {\rm old}}\operatorname{Res}_A(D^{p-1}\bar g_d\,\eta)=0$$
by the global residue theorem. The geometric sum over old points includes each point exactly once. Locally,
$$D^{p-1}\bar g_d\equiv r b^p(T^{-1}-T^{-p})
                 \pmod{\text{regular at }A};$$
this follows from the same auxiliary Taylor expansion and $n^{p-1}\equiv1$ if $p\nmid n$. Thus the first term of (3) is the same common multiple $A_b/b$ of this local polar part at every old point. Its contribution to the true sum of residues vanishes. In particular no unknown characteristic-zero second digit of the Igusa period remains in the final test.

## 4. Cartier adjunction and the actual phase

For a local meromorphic differential $\xi$, the coordinate formula is
$$\mathscr C\left(\sum_j a_jT^j dT\right)
   =\sum_i a_{pi+p-1}^{1/p}T^i dT.$$
It implies $\mathscr C(h^p\xi)=h\mathscr C(\xi)$ and $\operatorname{Res}(\mathscr C(\xi))=\operatorname{Res}(\xi)^{1/p}$, including Laurent series. These identities apply to the two polynomial masks in (3) at each old point since $\eta$ is regular there. Therefore
$$\begin{aligned}
 \operatorname{Res}_A(T^{-p}Q_p(X)\eta)&=u_A(0)^p,\\
 \operatorname{Res}_A(T^{-2p}X^pF_p(X)\eta)
 &=\operatorname{Res}_A(T^{-2}Xv_A(T)dT)^p\\
 &=(v_A(0)+v_A'(0))^p.
 \end{aligned}$$
The original unweighted sum of $K_{d,p}(C_u)$ is zero by 3a7a9a81 R1. Using the actual residues $L(u)/c+\zeta$ at all $q$-division points gives $W_d=-c\sum_{A\ {\rm old}}\operatorname{Res}_A(K_{d,p}\eta)$. Combining this with (3), the cancellation of Section 3 and the two displayed residue identities proves (1). There is no factor four on this geometric elliptic-curve sum: the factor four on the rational quotient in the previous R1 counts the four points above each quotient root.

Finally $\eta=s^*(d\log V+\zeta\,d\log P)$, $\eta_0=s^*(d\log P)$. Cartier fixes logarithmic differentials and is inverse Frobenius semilinear on coefficients. Since $\zeta^{1/p}=\zeta-1$, the two equations (2) follow directly, also after the separable pullback $s$. For example if $\eta=\sum a_jT^jdT$ and $\eta_0=\sum e_jT^jdT$ at an old point, then $a_{pj+p-1}=(a_j-e_j)^p$. This constrains the untwisted Cartier coordinates, but the coefficients of the polynomial masks mix other coordinates. A common change of $\zeta$ does not affect (1), because it does not change the original weighted trace; arbitrary different changes on the Frobenius orbits are still not permitted.

## 5. Remaining original arithmetic

The proof uses the actual norm-log labels at all auxiliary division points and cancels only the proved original primitive mass. It replaces the full polar-jet pairing by two explicit masked Cartier jets on the same descended differential; it does not give a size estimate, independence of values, or a bound on the cost of computing these jets. The masks and the auxiliary division polynomial still vary. The exact outstanding sufficient statement is that for infinitely many ordinary study primes $p$ there is an actual admissible $q$ with $c\ne0$ for which (1) is nonzero for at least one original $d$. No such new prime is obtained. The independent complete-auxiliary-progression criterion of 93e06dda R5 remains open; the second (whole Sha) goal remains open as well. No external unreviewed preprint or RH/GRH assertion is invoked in this proof.
