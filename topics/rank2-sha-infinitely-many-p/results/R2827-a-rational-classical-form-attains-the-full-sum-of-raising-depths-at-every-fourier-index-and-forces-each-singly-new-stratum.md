# R2827 — A rational classical form attains the full sum of raising depths at every Fourier index and forces each singly new stratum

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-rational-classical-form-attains-the-full-sum-of-raising-depths-at-every-fourier-index-and-forces-each-singly-new-stratum.md)。以下保留全部证明正文。

# A rational classical form attains the full sum of raising depths at every Fourier index and forces each singly new stratum

Let $f=f_B$ be the normalized weight-two newform of the original reference curve $B=E_{2025}$, of primitive conductor $N_B$ and trivial character. Use distinct fine primes $q_1,\ldots,q_k$ and $Q=\prod_iq_i$. Fix signs $\epsilon_i=\pm1$, write $a_i=a_{q_i}(f)$, and put
$$
 c_i=a_i+\epsilon_i(q_i+1),\qquad
 d_i=v_t(c_i),\qquad d=\sum_i d_i>0,\qquad
 F_\epsilon=\prod_i(1+\epsilon_i q_i V_{q_i})f .
$$
Here $t\nmid N_BQ$ is sufficiently large with fixed exclusions, independent of the number of moving primes. The [exact signed weak level-raising depth](../notes/2026-12-12-exact-addition-of-weak-level-raising-depths-and-the-full-old-congruence-module-at-several-singular-tame-primes.md) can be attained by a classical cusp form at this very level. There exists a weight-two form $G\in S_2(\Gamma_0(N_BQ),\mathbf Q)$, with $a_1(G)=1$ and rational Fourier coefficients integral at $t$, such that
$$
             a_n(G)\equiv a_n(F_\epsilon)\pmod {t^d}
                         \qquad\text{for every }n\ge1.                     \tag{1}
$$
It has Fricke signs $\epsilon_i$ and belongs to the span of packets new at at least one $q_i$. It may be a linear combination of normalized eigenforms and their signed old degeneracies. All the indices in (1) are included, even those divisible by the moving or old conductor or by $t$.

For **every** such full congruence, maximality of the depth has a certificate involving just $2^k$ coefficients of squarefree index dividing $Q$. Moreover, when $d_i>0$, the characteristic-zero spectral expansion of $G$ must contain a constituent new at $q_i$ and old at every other $q_j$. The Fourier functional isolating this stratum has exact valuation $d-d_i$. Thus when all $d_i>0$ the optimal full congruence requires all $k$ singly new strata, even if one allows forms also new at several moving primes.

## Old local factors and the signed Euler polynomials

First all bad primes of $B$ are additive potentially good because $j(B)=0$. At each fixed bad prime $v$, for $t\ne v$ its $t$-adic representation has finite inertia with determinant one on inertia. For all sufficiently large $t$ the order of this inertia is prime to $t$ and reduction preserves its conductor, including its Swan conductor. Indeed the inertia image in the potential-good model has bounded order independent of $t$; the invariants of each of its ramification subgroups are projected by the averaging idempotent, which remains integral, and the finite inertia representation is faithful after reduction for these primes. Nontrivial finite inertia with determinant one in dimension two has zero invariants here. The conductor exponent at $v$ is therefore at least two, and the prime-to-$t$ conductor of $B[t]$ is exactly $N_B$.

Any primitive characteristic-zero packet at level dividing $N_BQ$ with residual system $B[t]$ consequently has the full old exponent at each $v\mid N_B$: the conductor cannot increase under reduction and it divides $N_BQ$ before reduction. Its old nebentype is trivial, so a prime dividing its primitive conductor to exponent at least two has Euler factor one, the standard weight-two newform Euler factor. Thus it has zero coefficients at indices divisible by old bad primes, just as $f$ does. In the partly new sign space retain the Galois-stable union $Y$ of all packets with full old conductor. The weak character modulo $t^d$ of the preceding theorem still factors through the Hecke action on $Y$, since the residual localization in its proof uses only such packets. We use the version including $T_t$. Its values on good prime operators are the corresponding $a_s(f)$.

For each primitive $g$ in $Y$ take the normalized signed representative
$$
                     g_\epsilon=
         \prod_{\{i:\,g\text{ old at }q_i\}}
                      (1+\epsilon_i q_i V_{q_i})g .
$$
Only packets with the required sign at their new primes occur. This choice has no further old degeneracies at primes dividing $N_B$. For the packetwise tame Frobenius trace $\Theta_i$, define $H_{-1}=0,H_0=1,H_j=XH_{j-1}-q_iH_{j-2}$, and
$$
                       S_{i,j}(X)=H_j(X)+\epsilon_iq_i H_{j-1}(X).
$$
These polynomials have integer coefficients, with no division by $q_i+1$. The coefficient at $\prod_iq_i^{r_i}s$, $(s,N_BQ)=1$, of $g_\epsilon$ is the evaluation on its packet of
$$
                           T_s\prod_i S_{i,r_i}(\Theta_i).                  \tag{2}
$$
At an old prime this is the Euler recurrence for the normalized signed degeneracy. At a new prime put $b=-\epsilon_i$ and $\Theta_i=(q_i+1)b$. Then $H_j(\Theta_i)=b^j(1+q_i+\cdots+q_i^j)$, hence $S_{i,j}(\Theta_i)=b^j$, as required for the new Euler factor. Coprime multiplicativity gives (2). On $F_\epsilon$ use the same formula with $\Theta_i=a_i$. The operators $\Theta_i$ belong to the $t$-adic good Hecke order by Galois trace approximation, since $t\ne q_i$. In the weak character their values are $a_i\bmod t^d$: it is the common scalar character of the original $B$ system and the indicated partly new quotient on the completed good order.

## Lifting the scalar functional to a rational cusp form

Let $T_Y$ be the image on $Y$ of the global $\mathbf Z$-order generated by primes outside $N_BQ$, including $t$. It spans rationally the product of the primitive eigenfields occurring there, one factor for each Galois orbit, by strong multiplicity one. Its weak character to $\mathbf Z/t^d$ lifts as an **additive** functional to $\lambda:T_Y\to\mathbf Z$, since $T_Y$ is a finite free abelian group. The rational extension of $\lambda$ is a sum of evaluation functionals on the embeddings of those fields with Galois-compatible coefficients. Apply those coefficients to the corresponding signed representatives $g_\epsilon$. This yields a rational classical form $G_0$ in $Y$.

On every operator (2) its Fourier coefficient equals the continuous extension of $\lambda$ to $T_Y\otimes\mathbf Z_t$, because (2) agrees packet by packet and all its operators are $t$-integral in that order. The result is therefore $t$-integral and congruent modulo $t^d$ to its value on $F_\epsilon$. At indices divisible by $N_B$ in the sense of having a common prime factor with $N_B$, both coefficients vanish by the local conductor calculation. This proves (1) for $G_0$. Finally $a_1(G_0)$ is rational and congruent to $1$, so dividing by it gives the normalized $G$ with the same congruences. If coefficients integral over $\mathbf Z$ everywhere are desired instead, the rational expansion has a common denominator prime to $t$ after removing redundant factors, by its finite eigenform expression. Clearing it by a multiple congruent to $1\bmod t^d$ preserves (1), with first coefficient then only required to be congruent to one.

## A finite test and the individual strata

For a subset $A\subset\{1,\ldots,k\}$ use the linear functional
$$
      L_A(g)=a_1\left(\prod_{i\in A}(U_{q_i}+\epsilon_i)g\right)
       =\sum_{S\subset A}\left(\prod_{i\in A\setminus S}\epsilon_i\right)
                                  a_{\prod_{i\in S}q_i}(g).
$$
It vanishes on every packet new at some $q_i$ with $i\in A$ in the prescribed sign, since $U_{q_i}=-\epsilon_i$ there. On $F_\epsilon$ one has $L_A(F_\epsilon)=\prod_{i\in A}c_i$ by the squarefree Euler coefficients. Taking $A$ to be the full set kills all of $Y$ and gives an integer of valuation exactly $d$ on $F_\epsilon$. Thus no partly new form of these signs can agree even on those $2^k$ indices through $t^{d+1}$.

Now omit a single $i$ from $A$. By (1)
$$
                  L_A(G)\equiv \prod_{j\ne i} c_j \pmod {t^d}.
$$
If $d_i>0$ this has exact valuation $d-d_i$. Every packet new at some $q_j$ with $j\ne i$ makes zero contribution. The form $G$ has no fully old part; hence its nonzero contribution comes entirely from packets new at $q_i$ alone. More generally for every $A$ with $\sum_{i\in A}d_i<d$ the corresponding functional has exactly that smaller valuation. These identities give characteristic-zero support and full-index information beyond a congruence of traces at primes away from the level. They do not imply that the original elliptic-curve self reading is nonzero at infinitely many study primes.
