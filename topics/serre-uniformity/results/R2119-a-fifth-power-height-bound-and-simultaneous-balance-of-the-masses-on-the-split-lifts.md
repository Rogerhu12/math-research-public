# A fifth-power height bound and simultaneous balance of the masses on the split lifts

**Theorem (proved).** Let $p\equiv3\bmod4$ be a sufficiently large nonsplit-normalizer prime for a non-CM rational curve, $J=A/B^p$ reduced, $v_2(J)=0$, $B$ a square. Put $H=h(J)$, $F=\mathbf Q(\zeta_p)^+$, $s=[F:\mathbf Q]$, $X=X_{\rm ns}^+(p)$. Use the detecting orbits of [the splitting theorem](R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point.md) and their one order equation. Let $V$ be their matching space after that equation, of dimension $b$ or $b-1$ for $b$ detecting orbits. In the nonintegral case make one further linear restriction: for the product $W_e$ attached to $e$, require
$$
                         [\tfrac12\operatorname{div}_F W_e(P)]=0
                                         \quad\text{in }\operatorname{Cl}(F).
                                                                            \tag{1}
$$
This is the finite ideal divisor of the value. Write $r$ for the dimension after restriction. In particular
$$
                 r\ge\dim V-\dim_{\mathbf F_2}\operatorname{Cl}(F)[2],
$$
and $r=\dim V$ for $B=1$ or odd class number.

There are labels $x_v\in\mathbf F_2^r$ of the actual poles and the real place, specified below. Give them masses
$$
                    H_\infty=\log^+|J|,\qquad
                 H_q=p v_q(B)\log q\quad(q\mid B).
$$
They sum to $H$. For $0<\delta\le1/4$, **either**
$$
                         H\ll \delta^{-2}p^5\log p ,                    \tag{2}
$$
**or** all nonzero linear forms $l$ on the label space satisfy
$$
                     \left|\sum_v (-1)^{l(x_v)}H_v\right|
                                      \le\delta H.                      \tag{3}
$$
All constants are absolute and effective. In particular:

* For the integral points in the splitting range $r\ge1$ this improves the bound to $H\ll p^5\log p$.
* For arbitrary allowed poles, outside (2) the total mass of **any** one label differs from $2^{-r}H$ by at most $\delta H$. Also $\omega(B)+1\ge (2^{-r}+\delta^2)^{-1}$.
* If the real place and poles use fewer than $2^r$ labels, then $H\ll 4^r p^5\log p$. It suffices in this assertion to use any smaller $r$ obtained by restricting to a subspace for which a label is missed.

The polynomial in (2) has no dependence on the dimension. We work separately on single double covers. The large simultaneous cover need not enter the height estimate.

## 1. Global square classes and the labels

Every $W_e(P)$ has even finite valuations by the [pole order calculation](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md). The half-divisor class is a well-defined linear function of $e$ with values in the indicated two-torsion. Its kernel means that $W_e(P)$ is an ordinary unit modulo squares. To justify the signature argument on this kernel, the map from the full augmentation space to the half-divisor classes is equivariant for the cyclic label action with the square relabeling of the splitting theorem. Thus if $e$ lies in the kernel, so do each of its simple components by semisimplicity. The map on that kernel to units modulo squares and sign is equivariant as before. Indeed the unit group modulo squares embeds in $F^\times/F^{\times2}$, so the class after removal of the square is unique. The proof of §§1–2 of the splitting theorem applies: the ordinary comparison with CM still holds since $B$ is square. For each remaining $e$,
$$
                    Z_e^2=W_e/\lambda_e,\qquad
                        \lambda_e=\operatorname{lead}_c W_e
$$
has an $F$-rational lift of $P$ and two rational branches at the fixed real cusp $c$. The leading coefficient $\lambda_e$ is an ordinary unit. Each nonzero $e$ gives a geometrically connected double cover since its order is odd at some other cusp.

Choose roots at $P$ for a basis of the remaining space. In the local parameter $w$ at $c$ the two branches are distinguished by the initial sign of $Z_e/w^{\operatorname{ord}_c(W_e)/2}$, whose leading value is $+1$ or $-1$. Every $q\mid B$ splits completely in $F$. Among its $s$ places exactly one reduces $P$ to $c$, since the cusps are permuted freely and transitively and are disjoint on the prime-to-$p$ model. At this place use the initial sign of the local branch of the chosen root. These expansions are integral at $q$ after their leading monomials are removed, as follows from the Siegel products and binomial expansion since $q\nmid 2p$. At infinity use the corresponding sign along the real path. The path carries each root continuously since the product has no zeros or poles there and is positive after normalization. These bits give $x_v$. A sum of basis directions uses the product of the roots, removing an exact square factor normalized by its leading coefficient. The signs then multiply. In particular replacing any representative by one differing by a square does not change its bit with this convention.

## 2. A function vanishing to high order at one branch

Fix a nonzero form on the labels, hence one double cover $Y$ with coordinate $Z$, and one of the two branches $c_+$ at $c$. Use the opposite branch later as well. Work over $\mathcal K=\mathbf Q(\zeta_p)$, of degree $2s$, and put $D=sp$. We detail the estimates with a parameter $0<\eta\le1/10$. Use [the small-order basis and the balancing of the representative](R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound.md). Write $g_1,\ldots,g_D$ for the scaled integral functions of that basis and $o_{c'}=\operatorname{ord}_{c'}W$ for the balanced representative. Thus $\sum_{c'}|o_{c'}|\ll p^3$.

Take $A_1=\lceil C p/\eta\rceil$, $M=p A_1$ for a large absolute $C$. Use
$$
                    j^a g_i Z^b,\quad
           0\le a\le A_1,\quad 1\le i\le D,\quad b=0,1 .
$$
At a cusp $c'$ all pole orders in the *base* parameter are at most
$$
                      M+E_{c'},\qquad E_{c'}=p^2+|o_{c'}|,\qquad
                      \sum_{c'}E_{c'}\ll p^3 .
$$
Take $C$ large enough so that $\sum E_{c'}\le\eta s M$. Impose vanishing only at $c_+$ to order
$$
                       L=\lfloor(2-4\eta)sM\rfloor-M .
$$
There are at most $M+E_c+L$ linear conditions, compared with $2D(A_1+1)\ge2sM$ variables, leaving surplus $\gg\eta sM$. The $M$ subtracted here will be restored in the local inequality by counting the pole allowance on the selected branch.

The expansion and box estimates in §§2–3 of [the polynomial Runge construction](R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits.md) give a nonzero combination $f$ with algebraic integer coefficients in $\mathcal K$ of logarithmic size
$$
                  O(\eta^{-1}sM\log p)=O(\eta^{-2}p^3\log p)           \tag{4}
$$
at every embedding. Here one can avoid any $\log(1/\eta)$ in the denominator estimate as follows. For the binomial series with exponent $1/(2p)$, all coefficients through index $n$ have a common denominator dividing $(2p)^{2n}$. At primes outside $2p$ this follows by approximating the exponent by nonnegative integers in the local integer ring, and at $2,p$ use $v_\ell(n!)\le n$. The needed truncations are $O(sM)$, and on a disk $|w|\le p^{-C_2}$ the normalized monomials are bounded by $\exp(O((sM)\log p))$ by the elementary series bounds of the basis construction. The logarithm of the number of variables is also $O(sM\log p)$. The independent basis makes $f$ nonzero.

## 3. Bounding the exceptional zeros by a polynomial norm

The norm $N_f$ of $f$ down to $\mathcal K(j)$ is a nonzero polynomial in $j$: $f$ is regular off the cusps. Its coefficients are algebraic integers. Indeed the $g_i$ are integral over $\mathcal O_{\mathcal K}[j]$. For $Z$ it suffices to check $W^{24p}$; in every transformed frame the leading coefficient is a unit by the single pair on the distinguished line of every color, and the remaining Fourier products and their inverses after stripping their monomials have integral coefficients. As in the basis calculation take the product of the linear factors over all sheets and compare successive leading powers of $j$. This proves integrality for $W^{24p}$, hence for $Z$ since $\lambda$ is a unit.

At every embedding the logarithms of the coefficient sizes of $N_f$ are
$$
                              O(\eta^{-2}p^5\log p).                     \tag{5}
$$
Indeed evaluate on $|j|=p^{C_3 p}$ for a sufficiently large absolute $C_3$, so that all the parameter moduli lie between $p^{-2C_3}$ and $p^{-C_3/2}$. The normalized series estimates and (4) bound each $f$ by $\exp(O(\eta^{-2}p^3\log p))$, even after the pole contribution $(M+\max E_{c'})O(\log p)$. There are $2D$ factors. Apply Cauchy's estimate to the norm polynomial. Thus if $f$ vanishes at the lifted point, $H\ll\eta^{-2}p^5\log p$. To see the root bound directly, at a finite place the positive logarithm of a root is at most the log of the maximum coefficient norm minus the log of the leading norm, and at infinity add $\log2$. Sum and use the product formula.

## 4. The local inequalities

Suppose $f$ does not vanish there. At every true pole $q$ its logarithmic absolute value at each place over $q$ is at most
$$
                       (M+E_{c'})H_q/p
$$
when the visited cusp is $c'$, since the series coefficients are integral after stripping the leading terms and $-\log|w|=H_q/p$. At the unique place over $F$ visiting $c_+$, if that branch is selected by the label, one can replace this upper bound by $-L H_q/p$. In the sum over the $s$ places over $F$ this saves at least $(M+L)H_q/p$. One uses both extensions with their local degree weights if $\mathcal K/F$ splits there, or the unique extension otherwise. At other finite places there is no positive contribution by integrality. The lift is defined over $F$; the function coefficients may be over $\mathcal K$.

At infinity the same estimates hold with $H_q$ replaced by $H_\infty$ and an added $O(\eta^{-2}p^3\log p)$ per embedding. For $H_\infty>C_4p\log p$ this follows by (4), the series bound on $|w|=p^{-C_2}$ and the vanishing order at $c_+$ (use the maximum principle after removing the relevant power). We have $-\log|w|=(H_\infty+O(1))/p$ and the cusp is visited exactly once over the real embeddings of $F$, by the same permutation argument. For smaller $H_\infty$ the missing saving is absorbed since $L=O(sM)$. Also the size of $f$ there is bounded with this error: on the circle $|j|=p^{C_5 p}$ enclosing this range use the individual bounds in §3 and apply the maximum principle to its inverse disk on the compactified cover, where $f$ is regular. These estimates do not require a deep real cusp neighborhood when $H_\infty$ is small.

Let $H_+$ be the sum of the masses visiting the chosen sign. Using the product formula for the nonzero value over $\mathcal K$, multiplying by $s$ after normalization, gives
$$
      (M+L) H_+ \ \le\
            (sM+\textstyle\sum_{c'} E_{c'})H+
                      O(s p\,\eta^{-2}p^3\log p).
$$
Since $M+L\ge(2-4\eta)sM-1$, we obtain
$$
                H_+\le (1/2+C_6\eta)H+
                                  O(\eta^{-1}p^2\log p).
$$
The same construction applies to the other sign. Choose $\eta$ a sufficiently small absolute multiple of $\delta$. Outside (2), with the constant there enlarged as needed, the two estimates prove (3), including the case when one of the auxiliary functions would have vanished by §3.

Fourier inversion of the normalized mass distribution on $\mathbf F_2^r$ gives the single-label assertion. Parseval gives a sum of squares at most $2^{-r}+\delta^2$, and Cauchy gives the stated support bound. Taking $\delta=2^{-r-1}$ when $r\ge1$ proves the missing-label implication, and in the integral case any fixed $\delta<1$ contradicts (3) when $r\ge1$.

The alternative permits many large split poles whose labels are close to uniformly distributed. Odd pole orders can also obstruct the specialization square classes before this comparison.
