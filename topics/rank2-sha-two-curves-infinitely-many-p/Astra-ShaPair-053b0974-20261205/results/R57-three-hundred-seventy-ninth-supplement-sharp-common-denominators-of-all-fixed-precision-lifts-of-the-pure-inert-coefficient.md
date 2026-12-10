# R57.379. Sharp common denominators of all fixed precision lifts of the original pure inert coefficient

Let $E_d:y^2=x^3-Dx$, where $d=137,219$ and $D=d^2$. Use the complete negative old row $B_-(z)=\sum_Q\bar a_QL_Q(z)$ of R280 and R302, with the original marks of conductor $8d$. Here $dz=dx/(2y)$, $w=x^{-1/2}=z+O(z^5)$, $s=w^4$, and $z=wF(s)$, where
$$
 \Delta=1-Ds,\qquad
 F(s)=\sum_{i\ge0}\frac{\binom{2i}{i}D^i}{4^i(4i+1)}s^i,\qquad
 dz=dw/\sqrt{\Delta}.
$$
The identity is on the branch $y=-w^{-3}\sqrt\Delta$. Define the nonzero algebraic germ $T$ by
$$
                 B_-(z(w))/\sqrt{\Delta}=w^2 T(s).
$$
Indeed the original row is regular at the identity. Its nonzero simple residues at the primitive old marks prove that it is not identically zero. The complete negative weights and $L_{iQ}(iz)=-iL_Q(z)$ give $B_-(iz)=-B_-(z)$. Thus only the displayed quartic component occurs. All coefficients belong to a fixed number field $K_0$. For some fixed positive integer $A$, all $A^{i+1}T_i$ are algebraic integers. This is the Eisenstein denominator bound for an algebraic germ. In this instance it follows directly by adjoining the fixed old coordinates and expanding the étale old curve and its rational marked functions in the algebraic parameter $w$, away from finitely many fixed denominators. At each of the finitely many remaining places convergence on a disk gives a linear valuation bound. A fixed common enlargement of $A$ therefore suffices.

Put $\theta=s\,d/ds,\ \mathcal D=4\theta+3,\ t=\log F$. For every fixed $h=n+1\ge2$ form the single characteristic-zero series
$$
        P_h=\sum_{j=0}^n\frac{(-1)^j}{j!}\mathcal D^j(Tt^j).               \tag{1}
$$
In particular $P_2=T-\mathcal D(Tt)$ and $P_3=P_2+\frac12\mathcal D^2(Tt^2)$. Let $L_h(M)$ be the least positive integer clearing all coefficients $[s^j]P_h$, $0\le j\le M$, in $\mathcal O_{K_0}$.

**Theorem.** For each sufficiently large good inert prime $p=4m+3$,
$$
 [s^m]P_h\equiv[z^{p-1}]B_-(z)\pmod {p^h},\qquad h\ge2\text{ fixed}.
 \tag{2}
$$
In particular $h=4$ suffices to retain the R280 test: if this coefficient is nonzero modulo $p^4$, the usual $\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]$ vanishes, since its residual dimension is even and bounded by the valuation minus two. The study place is the one used for the original un-depleted-at-$p$ pure coefficient. For either fixed original row, as $M\to\infty$,
$$
             \log L_h(M)=2M\log M+O(M),\qquad h\ge2\text{ fixed}.              \tag{3}
$$
Thus all the direct pure-coordinate lifts retain a superexponential common denominator, including the lift at third precision where cancellation of two logarithmic moments must be taken into account. The asymptotic is over all integer coefficient indices through $M$. It concerns the concrete series (1).

**Study-prime calculation.** Formal change of variables in the residue gives exactly
$$
 [z^{p-1}]B_-=[w^{p-1}]\,(B_-(z(w))/\sqrt\Delta)F(w^4)^{-p}
              =[s^m]T(s)F(s)^{-p}.
$$
The first index $i\ge0$ for which $p\mid4i+1$ exceeds $m$. Hence $F$ is integral there through the required degree, as are $t$ and the exponential factorials in this window, since $m<p$. Expanding $\exp(-p t)$ gives (2), as $[s^m]\mathcal D U=p[s^m]U$. In particular the inverse $F^{-1}$ of the reverse second-mixed formula of R305 is absent in (1).

For the global upper bound exclude the finitely many rational primes dividing $2DA$ and the denominators of the old model. An auxiliary split prime $\ell=4L+1$ satisfies $v_\ell(F_i)\ge-i/L$. In fact $\ell^b\mid4i+1$ implies $i\ge(\ell^b-1)/4\ge bL$. For an inert auxiliary prime one has $v_\ell(F_i)\ge-4i/(\ell^2-1)$. Indeed $\ell\mid4i+1$ implies $i\equiv(3\ell-1)/4\bmod\ell$; the least digit in doubling $i$ gives one carry, so $\ell\mid\binom{2i}i$. For $b\ge2$ use $\ell^b-1\ge(b-1)(\ell^2-1)$. These estimates propagate to a coefficient of $t=\sum_{j\ge1}(-1)^{j-1}(F-1)^j/j$ with extra loss at most $\log_\ell M$ through degree $M$; at most $n$ copies cost at most $n$ times this. The Euler operators have integral multipliers. For $\ell>4M+1$ with $M\ge n$ all these coefficients are integral. Each fixed exceptional place costs $O(M)$ in the logarithm of the rational denominator, by its fixed positive convergence radius. The arithmetic-progression Mertens estimate and Chebyshev's prime bound now yield
$$
 \log L_h(M)\le
 4M\!\sum_{\ell\le4M+1,\ \ell\equiv1(4)}\frac{\log\ell}{\ell-1}
 +4M\!\sum_\ell\frac{\log\ell}{\ell^2-1}+O(M)
 =2M\log M+O(M).                                                   \tag{4}
$$

**Lower bound without a restriction $M<\ell^2$.** Fix $e=\operatorname{ord}_0 T$, and discard the additional finite set where $T_e$ or $c=4e+3$ fails to be a unit. At any remaining auxiliary split $\ell$, in a finite local extension choose $\varpi^L=\ell$, with $v_\varpi(\varpi)=1$. Use the scaled germs
$$
        F_0(s)=F(\varpi s),\qquad T_0(s)=\varpi^{-e}T(\varpi s).
$$
Both are integral, and at every such place
$$
          F_0\bmod\varpi=1+\beta s^L,\qquad
          T_0\bmod\varpi=T_e s^e,\qquad \beta\ne0.
$$
For $F_0$, equality in the preceding bound $i\ge bL$ with $i>0$ is possible only for $i=L,\ b=1$, and $\binom{2L}L$ is then an $\ell$-unit. Write $P_{h,0}=\varpi^{-e}P_h(\varpi s)$, so (1) holds with $T_0,F_0$ throughout. A formal logarithm need not be integral on this entire scaled window. We will eliminate it before taking any initial form.


**Eliminating all logarithmic moments with a pole to spare.** In this paragraph abbreviate the scaled $F_0,T_0$ by $F,T$. Introduce an independent letter $t$ with $\theta t=(\theta F)/F$, commuting $\partial_t$ with $\theta$. In (1) write $P=P_{h,0}$ as a polynomial in that letter. Put
$$
 W=\det(\theta^j\partial_t^i P)_{0\le j,i\le n},\qquad
 B=n(n-1)+n(n+1)/2.
$$
Both $W$ and all cofactors $W_j$ belonging to column zero are independent of $t$. Indeed $t\mapsto t+c'$ for an arbitrary constant effects unipotent triangular column operations, also on the columns numbered $1,\ldots,n$ alone. In characteristic zero this proves the independence before any reduction. Substituting $t=\log F$ in column zero we have the exact identity
$$
       \sum_{j=0}^n F^B W_j\theta^j P_{h,0}=F^B W .            \tag{5}
$$
Here $W_j$ includes the cofactor sign. All multipliers $F^B W_j$ are differential polynomials in $F,T$, over $\mathbf Z[1/n!]$. In fact column $i=n$ comes from $(-1)^n\mathcal D^n T$ and has no denominator. In all other columns the denominator exponent of $F$ in row $j$ is at most $n+j$, since each differentiation by $\theta$ can raise it by at most one. For a cofactor use this bound on at most $n-1$ columns and sum the row indices up to $n(n+1)/2$. For the right side the same count leaves at most $F^n$ in the denominator. Thus the right side is integral as a power series outside the fixed exceptions, since $F(0)=1$.


We now show that the exact pole order $n$ survives. In the initial form write $u=\beta s^L,\ F=1+u,\ T=T_e s^e$. Divide each column by $T$. The entries are now rational in $u$ and polynomial in $t$; the only possible finite pole in $u$ is at $-1$. There $\theta F=Lu\ne0$. To attain the top pole of $W$, column $n$ must occupy row zero, contributing $(-1)^n c^n$. All other columns $0\le i<n$ must attain exponent $n+j$ in rows $1\le j\le n$. For that coefficient the only terms are from differentiating $t^{n-i}$ the full $n+j$ times in the summand of (1) indexed by $n$, with all derivatives on the singular part. More explicitly, writing $D_t=\partial_t$, the coefficient in row $j$, column $i$, is
$$
   \frac{(-1)^n4^n}{(n-i)!}(\theta F)^{n+j}
                 \prod_{r=0}^{n+j-1}(D_t-r)\ t^{\,n-i}.           \tag{6}
$$
This follows by applying $\theta$ to $F^{-r}A(t)$ and retaining $F^{-r-1}(\theta F)(D_t-r)A(t)$. Differentiating coefficients regular at $-1$ instead would lose at least one pole order.


The determinant in (6) is nonzero outside finitely many primes. After extracting the indicated row and column scalars, the polynomials
$$
        \prod_{r=0}^{n}(D_t-r)\ t^{\,n-i},\quad 0\le i<n ,
$$
have distinct degrees $n-i-1$ and nonzero leading coefficients when $\ell>2n$. They form a basis of polynomials of degree at most $n-1$. The remaining rows apply monic polynomials in $D_t$ of consecutive degrees $0,\ldots,n-1$, a unit triangular change from the usual derivatives. Their determinant on this basis is a nonzero constant, by the triangular derivative matrix on monomials. Hence after extraction of $T^{n+1}$ the initial form of $F^B W$ has a pole of **exact** order $n$ at $-1$. It has a polynomial part of degree bounded only in terms of $n$, by the finite differential formula and $\theta u=Lu$. For larger indices $k$ its coefficient of $u^k$ is $(-1)^k$ times a polynomial in $k$ of degree $n-1$ with nonzero leading coefficient, by expanding $(1+u)^{-r}$, $1\le r\le n$. Among any $n$ consecutive such indices at least one therefore gives a unit.

It remains to transfer this unit back to the input coefficients uniformly down to the fixed smallest auxiliary primes. Write $h_\ell=1+\log_\ell(4M+1)$. The coefficients through degree $M$ of every fixed differential polynomial $H$ in $F_0,T_0$ used as an operator coefficient in (5) satisfy
$$
       v_\varpi([s^j]H)\ge0,\qquad
       v_\varpi([s^j]H)\ge j-C(e+Lh_\ell).
$$
Here and below the constants are independent of $\ell,M$. For $F_0$ this follows from $v_\ell(4j+1)\le\log_\ell(4M+1)$. For $T_0$ the second bound is $j-e$. Each of the finitely many products has a fixed number of factors, and Euler derivatives preserve both inequalities. On the other hand all coefficients of $P_{h,0}$ through $M$ have valuation at least $-nLh_\ell$, by integrality of $F_0-1$ and the at most $n$ formal logarithm denominators. Expand the left side of (5) as a finite sum of integral operator coefficients times Euler derivatives of $P_{h,0}$. A summand whose operator coefficient index exceeds $C'(e+Lh_\ell)$ contributes strictly positive valuation.

Choose a fixed $c_0>0$ small enough that for $\ell\le c_0M$ the uniformly bounded polynomial part in the initial output has been passed. Take an output degree $(n+1)e+kL$ in (5) between $M-O(L)$ and $M$ with unit coefficient. Some input coefficient with index $j\ge M-O(e+Lh_\ell)$ has $v_\varpi([s^j]P_{h,0})\le0$. Since this valuation is $j-e+Lv_\ell([s^j]P_h)$, at all the indicated split primes outside the fixed exceptional set,
$$
                  v_\ell L_h(M)\ge 4M/(\ell-1)-O(h_\ell).
$$
Summing the main term over split primes through $c_0M$ gives $2M\log M+O(M)$, including the cost of the fixed exceptional set. The sum of $h_\ell\log\ell$ over these primes is $O(M)$, since $\pi(c_0M)\log(4M+1)=O(M)$. With (4) this proves the stated additive-error form (3).

**The low logarithmic moment that does admit a short lift.** The original whole residual comparison at R280 gives $v_p([z^{p-1}]B_-)\ge2$ for both rank-two curves. Thus
$$
 b_m=\frac{[s^m]T}{4m+3}\equiv[s^m](T\log F)\pmod p
 \quad(p=4m+3).
$$
This fixed sequence has $\log$ common denominator $O(M)$, bounded by $A^{M+1}\operatorname{lcm}(1,\ldots,4M+3)$, and house $\exp(O(M))$. The next actual digit is
$$
 [z^{p-1}]B_-/p^2\equiv
 (b_m-[s^m](T\log F))/p+\tfrac12[s^m](T(\log F)^2)\pmod p .
$$
The first congruence alone has insufficient accuracy in this formula. No infinite-prime nonvanishing or obstruction to a different diagonal arithmetic lift is claimed.
