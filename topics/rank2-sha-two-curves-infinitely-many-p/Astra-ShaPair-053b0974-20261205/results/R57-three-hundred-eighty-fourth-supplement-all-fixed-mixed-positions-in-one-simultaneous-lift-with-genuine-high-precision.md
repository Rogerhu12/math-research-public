# R57.384. All fixed mixed positions in one simultaneous lift, with genuine high precision

Use both original curves and the exact corrected Kronecker series $K$ of R302–303 at $p=4n-1$, with the actual Gaussian correction. Write $D_0=[z^{p-1}]B_{\bar a}$ as in R302. Fix arbitrary positive integers $R,h$. We give simultaneous characteristic-zero sequences in the fixed old number field reading
$$
      D_0/p^2,\qquad K_{p,2}/p,\qquad
      K_{2p,3},\ \ldots,\ K_{Rp,R+1}
                              \pmod {p^h} .                         \tag{1}
$$
Here and below restrict the mixed list to $1\le j\le R$. Congruence means valuation of the difference at least $h$, also when no integrality has been assumed in higher rows. In particular we can read the always integral $p^jK_{jp,j+1}$ to this precision. R280 and R302 give integrality of the first three displayed readings; the first one nonzero modulo $p^2$ or the third one nonzero modulo $p$ proves vanishing of the **entire usual** primary group. We make no new Selmer assertion on the later rows.

The logarithms of the house at $n$ and of the common positive denominator through $N$ are $O_{R,h}(n)$ and $O_{R,h}(N)$, respectively. The same coefficient algebra of rank $O_{R,h}(B^2/\log B)$ works on each R382 interval $B\le n<B'$ for both curves and all rows. The construction extends R382's first mixed reduction to the genuine corrected values at arbitrary fixed precision. The low-only deformation below is essential when one reaches the first index with $p\mid 4i+1$.


## Exact exchange before reduction

Keep $U=1/(f\bar b),\ V=fb,\ b=2(1-i),\ f=8d$ of R303. Put $A=UV^p,\ u=u_\sigma=-(-1)^n\binom{2n}nD^n/(2(p+1))$ as in R305. For a uniformizing parameter $Y$, write
$$
      P_r(Y)=[z^r]\Theta_a(z,Y),\qquad B_r=[Y^{rp}]P_r(Y).
$$
Use the **uncorrected** theta kernel in this definition. The exchange $\Theta_a(z,Y)=\Theta_a(UY,Vz)$ gives, for $0\le j\le R<p$,
$$
           K_{jp,j+1}
         =\sum_{r=0}^j \frac{(-u/p)^{j-r}}{(j-r)!} A^r B_r .
                                                                    \tag{2}
$$
Indeed after removing the initial $Y$, the $zY^p$ term in the exponential cannot contribute; the full sum has no negative $Y$-powers by $\sum a_Q=0$. For each $z^pY$ taken, subtract one from the residual mixed index. Then exchange the remaining kernel. In particular $B_0=0$ by the ground central value and
$$
        K_{p,2}=A B_1,\qquad K_{2p,3}= A^2 B_2-(u/p)A B_1.
$$
The last summand includes the lower polar correction. Equivalently expanding R303 via the corrected reverse jet gives the coefficient $-u A^2/p+u(A-1)A/p=-u A/p$, with no residue-field simplification.


Use $w=x^{-1/2}$, $s=w^4$, $\Delta=1-Ds$, $Y=wF(s)$, $Z=w\zeta(Y)$ from R305. For $r\ge1$ there are fixed algebraic power series $T_{r,a}(s)$ on the old field, $0\le a\le r$, such that
$$
  w^r P_r(Y(w))=\sum_{a=0}^r T_{r,a}(s) Z(s)^a=:T_r(s,Z),\qquad
  B_r=[s^{rn}]\frac{T_r(s,Z)}{\sqrt\Delta\,F^{rp+1}} .              \tag{3}
$$
Here is an explicit recipe. In the $Q$ term take $\phi_Q(Y)$ times the degree-$r$ coefficient in the formal exponential with logarithm $\sum_{j=1}^r L_{Q,j} z^j/j!$, where
$$
 L_{Q,1}=\zeta(Y)+\frac{y(Y)-y(Q)}{x(Y)-x(Q)},\qquad
 L_{Q,j}=\zeta^{(j-1)}(Q+Y)-\zeta^{(j-1)}(Q),\quad j\ge2 .
$$
This is differentiation of the actual kernel of R303. The higher $L$'s are algebraic regular functions at the selected lift of the origin, since $\zeta'=-x$. Replace $\zeta(Y)$ by an indeterminate $Z/w$, multiply by $w^r$, and sum with the original $a_Q$. Each coefficient has order at least $-1$ in $w$ by the simple pole of $\phi_Q$. Each is invariant under $w\mapsto iw$: use $a_{iQ}=ia_Q,\ \phi_{iQ}(iY)=i^{-1}\phi_Q(Y)$, the type $i^{-j}$ of $L_{Q,j}$ under simultaneous rotation and keep $Z$ invariant. Thus all exponents are multiples of four and nonnegative. The residue change of variables then gives (3) because $r(p+1)=4rn$.


## Simultaneous high precision

All $F_i$ for $0\le i\le Rn$ are $p$-integral when $p$ is sufficiently large depending on $R$. Indeed $p^2>4Rn+1$; if $p\mid4i+1$, then $i\bmod p=(3p-1)/4$, so doubling $i$ carries and cancels the one power of $p$ in the denominator. In contrast $Z_i$ may cost one power; never more in this range. The finitely many algebraic germs in (3) have integral expansions after fixed exclusions by the algebraic-series denominator theorem. Thus $p^r B_r$ and $p^j K_{jp,j+1}$ are integral by (2)–(3). In addition $A$ is a unit and $u$ integral.

In the construction of R382 take precision $H=h+R+3$ and truncate through $J=RB'$. Change only
$$
       F_i=\binom{2i}i(D/4)^i/(4i+1)
       \quad (1\le i<B)
$$
to the entries of R382 (2), keeping $F_i$ for $i\ge B$ as exact rational numbers. This avoids **all** forbidden inversions of $[4i+1]_X$, even at larger $R$. In the common multiplier use only the nonempty parts of the dyadic intervals below $B$, with $r_k=\lfloor J/2^k\rfloor$ as there. The total number of factors is $O_R(B)$ and the repeated cycles through $1,\ldots,B$ are still bounded in number. Keep the full $Z$. Evaluate (3), (2) with this replacement and also evaluate the true pure expression $[s^{n-1}]T_d(s)F^{-p}$. In the coefficient algebra multiply by the same $\mathcal W$ and take $I$ as in R382. Read the outputs after the divisions in (1).


Here the inverses with large powers are formal powers of a constant-one series, not a geometric expansion in a denominator $p$. The precision check can be made before the last divisions: multiply (2) by $p^j$ to clear every $p$-pole. The $r$ copies of $Z$ allowed in (3) cost at most $p^r$, covered by that factor together with $p^{-(j-r)}$ in (2). The other rational coefficients, including the unchanged high $F_i$, are integral locally. Thus the augmentation calculation takes place in the localized integral algebra modulo $p^H$. The multiplier has augmentation one and all changed coefficients return to their genuine values. Since $I$ agrees with that augmentation, division by $p^j$ and the additional powers in (1) is paid in full by $H$. This proves the congruences with the actual marked rows.

For the global bounds, an expansion of $F^{-a}$ with $1\le a\le Rp+1$ in powers of $F-1$ uses the integer multipliers $(-1)^t\binom{a+t-1}t$ through $t\le J$, of size $\exp(O_R(B))$. Each monomial of index at most $J$ uses at most $J/B$ unchanged high entries, so their denominators cost only a **fixed power** of $\operatorname{lcm}(1,\ldots,4J+1)$ besides the powers of four. At most $R$ copies of $Z$ cost another fixed power. The exponential house and denominator bounds on fixed algebraic germs can be taken simultaneously at all embeddings. The factors $A^r,u^{j-r}$ have the same bounds with a common denominator through the entire interval: only fixed bases to linear powers, bounded factorials, and bounded powers of the integers $p+1$ occur. The final powers of $p$ and $p+1$ can be cleared for all indices by a fixed power of $\operatorname{lcm}(1,\ldots,4B'+2)$.


Every changed low index still pairs with a numerator $1-X^{H_k}$ as in R382. The total weight of low occurrences is at most $J$, so the geometric sum and jet estimates there are $\exp(O_{R,h}(B))$, including the unchanged entries and all the preceding integer multipliers. The same Hermite partial fractions give this house bound for $I$. The denominator statement follows from integrality of the operators over the monic coefficient algebra and the preceding rational denominator estimates. Summing over the geometric intervals gives the asserted bound through $N$.

## One interpolation on the interval even with growing exponents

Here is an additional uniformity of these readings. On the entire interval replace $p$ by $4n-1$ in the formulas, whether or not it is prime. Treat the jets of the deformed $F$ through $J$ as polynomial germs; call the resulting constant-one series $F_*$. All their coefficients are fixed on this interval. In (3) put $v=sF_*^4$, invert the series at zero and use the exact residue identity
$$
 B_r^*=[v^{rn}]
      \left(\frac{T_r(s,Z)F_*^{r-1}}{\sqrt\Delta}\,
           \frac{1}{1+4s F_*'/F_*}\right)_{s=s(v)} .
$$
This works coefficientwise in the finite jet ring, including its nilpotents. Indeed $(rp+1)=4rn-r+1$, and $dv/v=(1+4sF_*'/F_*)ds/s$. The pure expression likewise uses $v^{n-1}$ with numerator $T_d(s)F_*^{-3}$. Thus even the variable powers do not require a distinct holonomic function for each $n$ in the interval.


For clarity, at the reduced node the inverse $s(v)$ is algebraic by its defining polynomial with derivative one. In each further jet it is obtained by division by this same nonzero derivative and algebraic operations. Composing $Z$ with this algebraic change gives a G-function: $Z=w\zeta(Y)$ is obtained from the integral of an algebraic differential by the algebraic parameter $w$; alternatively it is holonomic by its displayed hypergeometric series in R305, and substitution by an algebraic series preserves the finite-dimensional differential span. For the denominator and house parts, its coefficients have a common exponential bound and denominator through degree $N$, and the algebraic change has zero constant term and denominators cleared in degree $j$ by $C^{j+1}$. In products forming the composite, total index is at most $N$, so the common denominator remains exponential. Convergence near zero also persists at all embeddings. Higher jet terms use finitely many derivatives. Decimations, finite sums and Hadamard products as in R382 finish the assertion: the scalar sequences $U V^{4n-1},u_\sigma,1/(4n-1)$ are geometric or hypergeometric with the same exponential bounds, and the Hermite coefficient extraction is linear. Only the prescribed prime indices are asserted to give (1); the analytic interpolation is specific to this interval, with no bounded differential order asserted as $B$ varies.
