# R2. Exact ordinary mod-p jet defects and large-prime Smith bounds

2026-12-13. Proved intermediate result. Use the actual native odd module $W_H$ and twisted operator $A=g[g]^*-1$ of [R1](R1-height-two-native-denominators.md). These are the operators in the original differentiated Bernoulli towers, not a replacement Selmer condition.

## Statement

Suppose the good prime $p$ is ordinary, and $1\le r\le p-2$. Put $h=\lfloor 2H/(p-1)\rfloor$. Then
$$\dim_k W_H/(A^r W_H+pW_H)=\sum_{s\ge0}\min(r,\lfloor h/p^s\rfloor). \tag{1}$$
Here $k$ is the residue field and the dimension denotes the dimension of the indicated quotient over $k$.

In particular for $p\ge7$ the mod-$p$ codimension difference between the images of $A^2$ and $A^4$ is exactly
$$\sum_{s\ge0}\bigl({\bf1}_{3(p-1)p^s\le2H}+{\bf1}_{4(p-1)p^s\le2H}\bigr). \tag{2}$$
Summed over the good ordinary rational primes with weight $\log p$, this is $(7/12+o(1))H$ (one count per rational prime). This is a universal jet-space codimension statement, not a claim of independent constraints on the two original rows across primes.

If $0<h<p$, then on the trivial tame block the cokernel of $A^r$ has length $rh$ and is annihilated by $p^{h+r-1}$, for all $r\ge1$. For $r=2$, its two invariant factors, including a unit factor if $h=1$, have exponents
$$
(h-1,h+1)\ \text{if }\sum_{i=1}^h i^{-1}\ne0\text{ in }\mathbb F_p,\qquad
(h,h)\ \text{otherwise}. \tag{3}
$$
In particular this improves the previous inverse-power adjugate exponent $rh$ for large-prime blocks.

## Proof of (1)

Extend the residue field to its algebraic closure; ranks do not change. Choose $m\ge1$ with $p^m\ge2H$. The ordinary connected $p^m$-torsion of the elliptic curve is $\mu_{p^m}$ over the algebraically closed field: its Cartier dual is the etale cyclic quotient of the dual ordinary elliptic curve. The coordinate algebra of the connected kernel is the formal coordinate algebra modulo $[p^m](t)$, whose ideal in characteristic $p$ is $(t^{p^m})$ by height one. This gives an isomorphism compatible with all integer multiplications to
$$k[T]/(T^{p^m}-1),\quad T=1+X.$$
The full truncated coordinate ring modulo $t^{2H}$ corresponds to the quotient modulo $(T-1)^{2H}$. Its odd part under inversion is $W_H/pW_H$ (inversion acts by $t\mapsto-t$); since $2$ is a unit the even and odd parts split. In the full group algebra the action of $[g]^*$ sends $T^a$ to $T^{ga}$. Its linear dual identifies with functions on $\mathbb Z/p^m$ by evaluation on these basis elements. The transpose of $A$ acts by $f(a)\mapsto\bar g f(ga)-f(a)$.

The nonzero orbits of multiplication by $g$ are precisely the shells $v_p(a)=s$, $0\le s<m$. On a shell, write $a=p^s y$ with $y$ a unit modulo $p^{m-s}$. Its length is $(p-1)p^{m-s-1}$. On the space of functions on the shell the operator $\bar g[g]^*$ is a twisted cyclic permutation, with cyclic characteristic polynomial $Z^{(p-1)p^{m-s-1}}-1$. Thus the eigenvalue 1 has a single Jordan block of size $p^{m-s-1}$. At $a=0$ the scalar is $\bar g\ne1$ and there is no kernel.

For $m-s\ge2$ use the homomorphism $\ell:(\mathbb Z/p^{m-s})^\times\to\mathbb F_p$ factoring through reduction modulo $p^2$ and normalized by $\ell(g)=1$. It exists because $g$ generates the units modulo $p^2$. A basis of the kernel of $(A^*)^r$ on each shell is
$$
 f_{s,j}(a)=
 {\bf1}_{v_p(a)=s}\bar y^{p-2}\binom{\ell(y)}j,
 \qquad 0\le j<\min(r,p^{m-s-1}).
$$
For $m-s=1$ take just $j=0$ without $\ell$. For the displayed range $j<p$, Pascal's identity shows that $A^*$ sends the $j$th function to the $(j-1)$st and sends the zeroth to zero; $\bar g\,(\overline{gy})^{p-2}=\bar y^{p-2}$. The functions are independent since $\ell$ is surjective when $m-s\ge2$, and their number equals the Jordan-block kernel dimension. They are all odd: $\ell(-1)=0$ and $p-2$ is odd. Consequently no other kernel functions from the full coordinate algebra contribute to the dual of $W_H/pW_H$.

It remains to determine precisely which kernel functions descend to the truncation modulo $(T-1)^{2H}$. A function on the cyclic group descends if and only if it annihilates all $(T-1)^i$, $2H\le i<p^m$. Pairing with $(T-1)^i$ is the $i$th finite difference at zero. Newton interpolation on the integer representatives $0,\ldots,p^m-1$ therefore shows that descent is equivalent to degree at most $2H-1$ in the finite binomial basis $\binom ai$, $0\le i<p^m$. Call this the Mahler degree. Lucas's congruence expresses $\binom ai$ as the product of $\binom{a_\nu}{i_\nu}$ over the base-$p$ digits. Consequently the Mahler degree is also the maximum weighted degree $\sum_\nu e_\nu p^\nu$ of the unique digit polynomial with degree at most $p-1$ in each digit: the change between these bases is triangular in the weighted degree, with nonzero diagonal.

We compute this degree exactly for $f_{s,j}$. The indicator of zero first $s$ digits has polynomial $\prod_{\nu<s}(1-a_\nu^{p-1})$, weighted degree $p^s-1$. In the next digits $y_0=a_s$ and $y_1=a_{s+1}$, on $y_0\ne0$,
$$\ell(y_0+py_1)=\ell(y_0)+c\,y_1/y_0$$
for a nonzero $c\in\mathbb F_p$, by multiplicativity and the homomorphism on $1+p\mathbb Z/p^2$. The coefficient of $y_1^j$ in $\bar y^{p-2}\binom{\ell(y)}j$ is $c^j y_0^{p-2-j}/j!$. This also extends by zero at $y_0=0$ because $j\le r-1\le p-3$. Every other coefficient of a power $y_1^{j'}$ for $j'<j$ is a function of $y_0$, represented by a polynomial of degree at most $p-1$; its weighted degree is strictly smaller than that of the displayed leading term. The same argument for $j=0$ uses just $y_0^{p-2}$, including at the bottom shell. The exact Mahler degree is therefore
$$p^s-1+(p-2-j)p^s+jp^{s+1}=(p-1)(j+1)p^s-1.$$
These degrees are pairwise distinct because $1\le j+1\le r\le p-2$. Hence no linear combination of the basis functions can cancel its highest Mahler degree. The descending kernel basis consists exactly of the functions with $(p-1)(j+1)p^s\le2H$. Counting them gives (1). The shell bound on $j$ does not truncate this count further: for $s=m-1$ only $j=0$ can satisfy the inequality, and all earlier shells permit the full range $0\le j<r$. By duality this is the dimension of the asserted cokernel modulo $p$.

For (2) subtract the cases $r=2,4$ of (1). At ordinary primes $p\equiv1\bmod4$, the terms $s=0$ contribute $\theta_{1\bmod4}(2H/3+1)+\theta_{1\bmod4}(H/2+1)$ up to the fixed omitted primes. By the prime number theorem in this progression this is $(7/12+o(1))H$. For $s\ge1$ one has $p=O(\sqrt H)$ and the number of terms for each prime times $\log p$ is $O(\log(2H))$. Their total is $O(\sqrt H\log(2H))=o(H)$, even counting all integers in this range. Fixed excluded primes cost $O(\log(2H))$. This proves the weighted assertion.

## Proof of the integral bound and (3)

The nontrivial tame blocks are integral automorphisms by R1. The remaining trivial block is triangular with diagonal $\lambda_i=g^{(p-1)i}-1$, $1\le i\le h$. If $0<h<p$, all $\lambda_i$ have valuation one, and reduction of $A$ has characteristic polynomial $Z^h$. By (1) with $r=1$, its kernel dimension is one. It is thus a single nilpotent Jordan block, with cyclic vector modulo $p$. Lift this vector to $v$ over the original complete DVR. The vectors $v,Av,\ldots,A^{h-1}v$ are an integral basis because their reductions are a basis. The module with $A$ acting as multiplication by $Z$ is consequently $\mathcal O[Z]/P(Z)$, where $P(Z)=\prod_{i=1}^h(Z-\lambda_i)$: the characteristic polynomial annihilates $A$, and the displayed basis proves the isomorphism.

The cokernel of $A^r$ is $\mathcal O[Z]/(P,Z^r)$. Equivalently it is presented on $\mathcal O[Z]/(Z^r)$ by multiplication by $P$. Write $P(Z)=c_0\prod_i(1-Z/\lambda_i)$, $v_p(c_0)=h$. The inverse multiplication in the characteristic-zero truncated ring has coefficients of degree $j$ with valuation at least $-h-j$: expand the product of geometric series, noting each degree-$j$ term contains precisely $j$ inverse eigenvalues. The inverse matrix therefore becomes integral on multiplication by $p^{h+r-1}$. This proves the annihilator bound. Its length is $rh$, either from the determinant of the original block or the presentation with constant diagonal $c_0$.

For $r=2$ the latter presentation is the $2$ by $2$ matrix with diagonal $c_0$ and sole possible nonzero off-diagonal entry $c_1=-c_0\sum_i\lambda_i^{-1}$. Its smaller Smith exponent is $\min(h,v_p(c_1))$, the larger being $2h$ minus this. Write $c=(g^{p-1}-1)/p\in\mathcal O^\times$. Then $\lambda_i/p\equiv ci\bmod p$, so $v_p(c_1)=h-1$ if the sum in (3) is nonzero and $v_p(c_1)\ge h$ otherwise. This proves (3), including $h=1$.

## Application and limits

The exact inclusion in [9b31e7c2 R1](../../GPT62-ShaPair-9b31e7c2-20261213/results/R1-native-euler-derivative-removes-euler-denominators.md) applies unchanged. For an actual tower coefficient with inverse power $e=(j-s)_+>0$ and $0<h<p$, its common denominator exponent is at most $h+e-1$ (rather than $eh$); it is zero if $e=0$ or $h=0$. At the original ordinary places R32 implies $D f_d\bmod t^{2H}$ belongs to $A^2W_H$, and under original usual-primary infinitude belongs to $A^4W_H$, by the integral chain rule in the cited R1. Formula (2) counts the resulting extra universal mod-$p$ jet conditions exactly. It does not show that a particular nonzero actual minor has positive valuation. The integral quotient can contain deeper constraints not seen modulo $p$.

The proofs of (1) and the height-two estimate are local formal-group and finite algebra arguments. No external unproved nonvanishing input, and no change of the original Kummer local conditions, is involved. Neither G1 nor G2 is proved; in particular the complex factorial cost in the actual Bernoulli transforms has not been removed.
