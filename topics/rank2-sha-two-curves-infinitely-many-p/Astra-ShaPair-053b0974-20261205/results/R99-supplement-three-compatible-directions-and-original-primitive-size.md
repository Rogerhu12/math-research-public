# Three compatible directions for the archimedean size of the original Gaussian primitives

Fix a sufficiently large good Gaussian split study prime $p$, the place and the original two marked rows of R99. Write $\kappa=1+p$, $N_j=p^{j-1}$, and $G_j=\langle \sigma_j\rangle=\mathbb Z/N_j$, where $\sigma_j$ denotes multiplication by $\kappa$ on the principal angular quotient. We use counting measure. In particular the actual vector is
$$
 w_j(r)=\sum_{\eta\in\mu_{p-1}}W_j(\eta\kappa^r),\qquad
 A_j=\mathbb Z[i][G_j],\quad I_j=\ker(\operatorname{aug}:A_j\longrightarrow\mathbb Z[i]).
$$
The original $W_j$ comes from the two marked theta traces after the Gaussian normalization of R99. Let $B=\max_{w\in\mathscr W}|w|$ for the fixed alphabet of that theorem. Thus $\|w_j\|_\infty\le B(p-1)$. The [bilateral integral primitive theorem](R99-supplement-bilateral-integral-primitives-of-the-original-principal-tree.md) for these same rows, commit `86f03d7da63db9da790886e3a09c6267629175a1` gives $w_j\in I_j^r$ at every level when the actual cross correlation $M_{137}((1+T)^{-1}-1)M_{219}(T)$ has order at least $r$. In particular $r=4$ under the original double-bad hypothesis. We retain the full integral criterion, including its use of the two conjugate Gaussian places.

**Statement.** For each such $p$ there are three elements $\beta_1,\beta_2,\beta_3\in\mathbb Z_p^\times$ fixed throughout its tower. For $j\ge2$ and $1\le h\le3$, define $Q_{j,h}$ by
$$
 \operatorname{aug}Q_{j,h}=0,\qquad
 \prod_{i=1}^h(\sigma_j^{\beta_i}-1)Q_{j,h}=w_j.                 \tag{1}
$$
This solution is unique over $\mathbb Q(i)$. Whenever $r\ge h+1$, it belongs to $I_j$ over $\mathbb Z[i]$. With the choices just specified, its coefficient house satisfies
$$
 \|Q_{j,h}\|_\infty\ \le\
 C B(p-1)\sqrt{N_j}\, \log^h(2N_j)\,j\log^2(j+2) .             \tag{2}
$$
Here $C$ is absolute, also as $p$ varies. The vectors in (1) satisfy the exact Hecke tree with the original Gaussian coefficient. The choice of directions is allowed to depend on $p$ and both original rows. The estimate concerns these mixed primitives. It gives no estimate of this size for three repeated applications of the specific operator $\sigma_j-1$.

**Integral change of direction.** For $j\ge2$ and $\beta\in\mathbb Z_p^\times$, take the integer $1\le b<N_j$ representing $\beta$. On $I_j$ the integral operator $U_b=1+\sigma_j+\cdots+\sigma_j^{b-1}$ has determinant
$$
 \prod_{k=1}^{N_j-1}\frac{\exp(2\pi i b k/N_j)-1}
                              {\exp(2\pi i k/N_j)-1}=1 .        \tag{3}
$$
Indeed $I_j\otimes\mathbb C$ contains precisely the nontrivial characters and multiplication by $b$ permutes them. Thus $U_b$ and its inverse both preserve $I_j$ integrally. Put $Q_{j,h}^{(1)}$ for the trace-zero solution with all exponents equal to 1. If $w_j\in I_j^r$ with $r>h$, the cyclic identity $I_j=(\sigma_j-1)A_j$ gives an integral choice of $Q_{j,h}^{(1)}$ in $I_j$. Invertibility of each difference on $I_j\otimes\mathbb Q(i)$ proves uniqueness and gives
$$
 Q_{j,h}=\left(\prod_{i=1}^h U_{b_i}^{-1}\right)Q_{j,h}^{(1)} .
$$
Reduction of an exponent from level $j+1$ to level $j$ commutes with both the pushforward that sums the $p$ children and the inflation that repeats a parent coefficient at every child. Applying (1) and uniqueness on the augmentation space to the original unstabilized tree gives
$$
 \operatorname{pr}_{j+1,j}Q_{j+1,h}
  =(\bar\pi+\epsilon\pi)Q_{j,h}
      -\epsilon\,\operatorname{Inf}_{j-1,j}Q_{j-1,h}\quad (j\ge2),         \tag{4}
$$
where $\epsilon=\epsilon_{137,p}\epsilon_{219,p}$. The level $j=1$ augmentation space is zero, so $w_1=Q_{1,h}=0$.

**Fourier estimate.** Choose the three directions independently from Haar probability measure on $\mathbb Z_p^\times$. For $N=N_j$, write $\zeta=e^{2\pi i/N}$ and $\widehat w(k)=\sum_{r\bmod N}w_j(r)\zeta^{kr}$. Finite Fourier inversion gives the following deterministic estimate for their joint choice:
$$
 \|Q_{j,h}\|_\infty
 \le \frac{1}{N}\sum_{k=1}^{N-1}|\widehat w(k)|
                        \prod_{i=1}^h |1-\zeta^{\beta_i k}|^{-1}.          \tag{5}
$$
For fixed $k\ne0$ put $L=\operatorname{ord}(\zeta^k)=p^v$. Then $\zeta^{\beta_i k}$ is uniform on the primitive $L$-th roots. With $H_m=\sum_{a=1}^m1/a$ and $|1-e^{2\pi i a/L}|\ge4\min(a,L-a)/L$, its inverse first absolute moment is at most
$$
 \frac{L}{2\varphi(L)} H_{\lfloor L/2\rfloor}\ \le\ C_1\log(2N).
$$
Independence is used across directions at each frequency. No independence of different frequencies or levels enters the argument. Cauchy--Schwarz and Parseval give $\sum_k|\widehat w(k)|\le N(\sum_r|w_j(r)|^2)^{1/2}$. Taking the expectation in (5) therefore yields
$$
 \mathbb E\|Q_{j,h}\|_\infty
   \le (C_1\log(2N))^h\left(\sum_r|w_j(r)|^2\right)^{1/2}
   \le B(p-1)\sqrt{N}(C_1\log(2N))^h .                                  \tag{6}
$$
The same absolute value bounds both embeddings of $\mathbb Z[i]$.

For simultaneous control, take $c>6\sum_{j\ge2}(j\log^2(j+2))^{-1}$. Markov's inequality bounds the probability that any one of the three estimates in (6), multiplied by $c j\log^2(j+2)$, fails at any level by less than $1/2$ after summing over $h,j$. A single triple therefore gives (2) and (4) at all levels with an absolute constant. For almost every triple the same estimates hold with a triple-dependent constant by the first Borel--Cantelli lemma. All three directions belong to the principal angular group at the chosen study prime. No fixed geometric correspondence across different study primes is required or supplied. The factor $\sqrt{N_j}$ in (2) still grows with the conductor, and the estimate alone provides no horizontal nonvanishing.