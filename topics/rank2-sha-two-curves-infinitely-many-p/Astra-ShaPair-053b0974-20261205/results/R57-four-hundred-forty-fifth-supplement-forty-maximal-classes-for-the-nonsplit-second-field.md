# R57.445. The forty-class formula when the second imaginary field is inert

Assume $p\equiv1\bmod4$ sufficiently large and inert in $F$. Use
$$
       N=4(p-1),\qquad s=N/2,\qquad L=p+1,\qquad
       i_-=s-L,\quad i_0=s,\quad i_+=s+L .
$$
Take $H_g$ for $\theta_K(\psi^{N+1})$ as in R444 §1, $a$ its $p$-th Hecke eigenvalue, $\alpha_4$ the common nonzero reduction scalar there. Put $\omega=\sqrt{-30003}$. Choose the unramified quadratic local basis from R441 and let $B$ send a column for $u\in\mathcal O_{F,p}$ to $(u,\bar u)^t$. Its determinant is a unit. Write
$$
           \widetilde H_{g,i}=[X^{N-i}Y^i]H_g(B^{-1}(X,Y)^t).
$$
As in R444 use the forty fixed idele representatives $g_b$ with component one at $p$. For each take a norm-one element $c_b$ of the principal units satisfying
$$
                c_b\equiv 1+p\omega L_p(\mathfrak a_b)\pmod{p^2}.
$$
Such a lift exists by taking the quotient of $1+p\omega L_p(\mathfrak a_b)/2$ by its conjugate. Define
$$
            C_{b,i}=\frac{a\,\widetilde H_{g_b,i}}{\binom Ni c_b^i},
            \qquad \Delta_b=C_{b,i_-}-2C_{b,i_0}+C_{b,i_+}.
$$
Then all these $C_{b,i}$ are integral, and
$$
       \boxed{\quad \sum_b\delta(\mathfrak a_b)\frac{\Delta_b}{p^2}
                  \equiv-\alpha_4\,
                     \frac{\omega^2 L^2}{\binom{p-1}2}\,Q_p
                                                          \pmod p.\quad}         \tag{1}
$$
This reads the same ordinary test of R441 using no horizontal corrections and exactly the three stated coefficients. Raw precision $p^4$ suffices.

## 1. Integral parent frames

For $t\in\mu_{p+1}$ let $T=c_b t$ and choose a unit $v_t\in\mathcal O_{F,p}$ with $v_t/\bar v_t=T$, possible by cyclic Hilbert 90 and multiplying by a rational power of $p$. Use the rational local matrix $h_t$ whose two columns in the lattice model are $p\omega v_t/2,\ v_t$. Thus
$$
          B h_t=
          \begin{pmatrix}
             p\omega v_t/2&v_t\\
             -p\omega\bar v_t/2&\bar v_t
          \end{pmatrix}.
$$
Its determinant has valuation one. The images of the $p+1$ matrices modulo $p$ give all the first lines, because the residue ratio distinguishes the projective lines in the unramified quadratic field. The child line $(d,1)$ gives the conjugate ratio
$T(1+p\omega d)\bmod p^2$. Hence R442 (2) gives its logarithm as $-d\bmod p$, the sign disappearing in the quadratic test. Infinity is the predecessor.

## 2. The three surviving indices

The adjugate in R444 (1) composed with $B^{-1}$ is $(\det B)^{-1}\operatorname{adj}(B h_t)$. Consequently its action on the two variables is
$$
          \frac{\bar v_t}{\det B}
                   \left(X-TY,\ \frac{p\omega}{2}(X+TY)\right).
$$
The indices $p-3,2p-2,3p-1$ are all even, and all equal $-4\bmod p+1$. Each $\binom Ni$ has valuation one: $N=3p+(p-4)$, and the three units digits are $p-3,p-2,p-1$. Thus
$$
 C_{b,i}=\sum_t U_t\sum_{j=0}^N
       (p\omega/2)^j H_{g_b h_t,j} R_j(i),\qquad
 U_t=(\bar v_t/\det B)^N t^{-4},
$$
where $H_{g,j}$ uses the original, rational child frame and
$$
 R_j(i)=\binom Ni^{-1}\sum_{a'=0}^j(-1)^{a'}
                       \binom j{a'}\binom{N-j}{i-a'} .
$$
The units $U_t$ are independent of $i$, and $U_t\equiv1\bmod p$. Indeed $\bar v_t^{p-1}\equiv t$ and $(\det B)^{p-1}\equiv-1$, since conjugation interchanges the rows. This is the reason for using degree $4(p-1)$ and this shifted triple of indices.

To order three the normalized polynomials are integral since expanding $X+TY=(X-TY)+2TY$ gives
$$
            R_j(i)=\sum_{a'=0}^j\binom j{a'}(-2)^{a'}
                     \frac{(i)_{a'}}{(N)_{a'}},
$$
with $N\equiv-4\bmod p$. For all $j$ the original formula loses at most one $p$, so $j\ge3$ contributes zero modulo $p^3$. This proves the asserted integrality. The first three polynomials are
$$
        1,\qquad 1-2i/N,\qquad
        1-4i/N+4i(i-1)/(N(N-1)).
$$
The second difference at spacing $L$ kills the first two and gives $8L^2/(N(N-1))$ on the third. Thus
$$
        \Delta_b\equiv
            p^2\omega^2\,\frac{2L^2}{N(N-1)}
                              \sum_t H_{g_b h_t,2}\pmod{p^3}.
$$
Now R444 (2) and the child power sum in R443 yield (1). The unit $\omega^2=-30003$ does not alter the test. This proves the reduction for the remaining ordinary splitting type, without proving that the three-term expression is nonzero modulo the required power at infinitely many primes.
