# R57.446. The moment equals a difference of two canonically signed period ratios to third precision

For every sufficiently large $p\equiv1\bmod4$, set
$$
 \chi=(-30003/p),\qquad L=p-\chi,\qquad
 s=\begin{cases}p-1&\chi=1,\\2(p-1)&\chi=-1,\end{cases}
 \qquad N=2s,\qquad a=a_p(\theta_K(\psi^{2s+1})).
$$
Put $r=1,137$ for the donor and original labels, respectively. We use a conductor-one ideal character $\rho_L$ of $F$, of angular exponent $L$, defined below with the $p$-adic embedding fixed. For $k=0,\pm L$ set
$$
         \xi_{r,k}=\tau_r\rho_L^{k/L}.
$$
For the single representation of $\theta_K(\psi^{2s+1})$, use its common finite vector of R443, and take the toric period $P_{r,k}$ with character $\xi_{r,k}$ as in R428, with infinity covector of the matching weight. Let
$$
 E_{r,k}=
 \begin{cases}
 a-p^s(\xi_{r,k}(\mathfrak p)+\xi_{r,k}(\mathfrak p)^{-1})
                         &\chi=1,\quad\mathfrak p\mid p\text{ in }F,\\
 a&\chi=-1,
 \end{cases}
 \qquad
 R_k=\frac{E_{137,k}}{E_{1,k}}\,\frac{P_{137,k}}{P_{1,k}}.
$$
These are signed ratios of actual periods, independent of the normalization of each weight covector. All denominators are nonzero. We prove
$$
  R_{-L}=R_L,\qquad R_L-R_0\in p^2\mathbf Z_p,\qquad
        Q_p\ne0\ \Longleftrightarrow\ v_p(R_L-R_0)=2 .                \tag{1}
$$
The implication to both usual residual groups in R441 follows. Squaring the period ratios gives precisely the primitive complex center ratios at their respective angular weights. In particular one may not independently choose the signs of the two square roots in (1).

## 1. The compensating ideal character

For ideals prime to $p$ take
$$
       c(\mathfrak b)=\langle b_F(\mathfrak b)\rangle^{1/40},\qquad
       \rho_L(\mathfrak b)=c(\mathfrak b)^L ,
$$
using principal units at the chosen embedding. These are multiplicative and algebraic because the fortieth powers are algebraic. On a principal ideal prime to $p$, $\rho_L((z))=(z/\bar z)^L$, since $L$ kills the local residue group of the conjugate ratio. This specifies a unique extension to all fractional ideals with that principal formula: multiply by a principal ideal to avoid $p$ and divide by its known value. It is unramified at every finite place, trivial on rational ideals, and complex absolute values are one by taking fortieth powers. For inert $F$ the $c$'s have norm one. At the forty chosen representatives
$$
    c(\mathfrak a_b)\equiv
     \begin{cases}1-pL_p(\mathfrak a_b)&\chi=1,\\
                   1+p\omega L_p(\mathfrak a_b)&\chi=-1
     \end{cases}\pmod {p^2}
$$
by raising to $L$ and using R441's definition. Thus these are available as the exact $c_b$'s in R444 and R445. When $40\mid L$, the character differs from $b_F^{L/40}$ only by an unramified ideal class character. In particular no assertion of a fixed trivial finite phase at all primes is needed.

## 2. Precisely which periods

Write $\Phi$ for the original degree-$s$ harmonic form with the scaling of R443–445. On the binary model use the covector $l_i$ taking coefficient $X^{N-i}Y^i$ in the eigenbasis of $F$, with $i=s-k$. This is the ordinary split basis of R444 or the two conjugate linear forms of R445. For $\theta\in F^\times$ it satisfies
$$
           l_i(\theta\Phi)=(\bar\theta/\theta)^k l_i(\Phi),
$$
by $\det^s P(g^{-1}v)$ in the model prior to the norm adjustment. Hence the following formula is independent of ideal representatives:
$$
           P_{r,k}=\sum_b \xi_{r,k}(\mathfrak a_b)\,l_i(\Phi(g_b)).
$$
Changing eigenbasis over the local splitting field only rescales the covector. One may equally use algebraic eigenbases and a rational generator for the finite vector when reading ratios over the complex numbers.

Let $C_{b,i}$ be exactly the three coefficients in R444 or R445, including the indicated Hecke and horizontal factors. Set
$$
       W_{r,k}=\sum_b\tau_r(\mathfrak a_b)c_b^s
                               (N_F\mathfrak a_b)^{-s} C_{b,i}.
$$
Then
$$
                   W_{r,k}=\frac{E_{r,k}}{\binom Ni}P_{r,k}.         \tag{2}
$$
Indeed at $g_b$ the integral frame contributes $(N_F\mathfrak a_b)^s$ and the remaining phase is $c_b^{s-i}$. In the split case the horizontal frame $\operatorname{diag}(p,1)$ contributes $(N_F\mathfrak a_b)^s p^s p^{-i}$ before multiplication by $p^i$ in R444 (3), and similarly for the other prime. Reindexing each of the resulting sums translates by the corresponding prime in the ideal class group, giving precisely the two characters in (2).

All the row weights $c_b^s (N_F\mathfrak a_b)^{-s}$ are one modulo $p$, since $p-1\mid s$. Also $E_{r,k}$ is a unit. For $k=0$ or inert $p$ this is ordinarity. For split $p,\ |k|=p-1$, write the chosen prime as $(z)\mathfrak b$ with $\mathfrak b$ prime to $p$. Exactly one of the two horizontal terms is a unit and its reduction is $\tau_r(\mathfrak p)$, since $c(\mathfrak b)\equiv1$ and the local unit left after removing the valuation from $z/\bar z$ is raised to $p-1$. Thus $E_{r,k}\equiv a_p(E_1)-\tau_r(\mathfrak p)\ne0\bmod p$.

The normalizer $j-k_{\rm Ham}$ in the quaternion notation of R441 (that is, the difference of the second and third Hamilton imaginary units) is rational, conjugates $F$ and is a unit of the maximal order at all odd primes. At 2 its right action preserves the chosen line. Applying this normalizer on the left and changing the summation variable to its conjugate therefore relates $P_{r,k}$ to $P_{r,-k}$ by a nonzero scalar independent of $r$, as in R428 §2. This argument uses only the exchange of the covector lines, not an identification of the bases across weights. Complex conjugation in the rational harmonic model has the same effect up to a common scalar because the character values have absolute value one. Thus the period ratios are real and unchanged under $k\mapsto-k$, and $E_{r,k}$ has the same symmetry. Waldspurger as in R428 §1 gives the stated square identity. That local computation applies also at angular exponent zero (the two-dimensional induction may be reducible), and for every intermediate torus weight since it occurs in the degree-$s$ harmonic representation. The finite characters here are unramified and trivial on rational ideals.

## 3. Absolute scale at the donor and subtraction

Write $a_0=a_p(E_1)$ and $m=N/(p-1)$. The expansions of R444 (4) and R445 §2 give, independently of the selected index,
$$
      C_{b,i}\equiv \sum_y H_{g_b h_y,0}
          \equiv\alpha_m\sum_y
           \left(\phi(g_b)-\frac{a_0}{p+1}\phi(g_bh_y)\right)\pmod p ,
$$
where $y$ runs through the nonhorizontal directions. The second equality uses the backward line at infinity in each parent frame and R444 §1. The inert unit factors all reduce to one. Summing as in R441 (2), with $\lambda_r$ as there, gives
$$
  W_{r,k}\equiv \alpha_m\left((p-\chi)-
                \frac{a_0}{p+1}(a_0-2\lambda_r)\right) T_0(r)\pmod p .
$$
The multiplier in parentheses at label 1 reduces to $-(a_0-1)^2$ for split and $1-a_0^2$ for inert. Thus $W_{1,k}$ is a unit and $W_{137,k}\in p\mathcal O$ for all three indices, by R441. Here $\mathcal O$ is the valuation ring of the local unramified splitting field. This also proves the absolute unit assertion for the donor period divided by its binomial. The ratios $R_k$ lie in $\mathbf Z_p$: in the inert case local conjugation swaps the two coordinates and inverts $c_b$, interchanging opposite period ratios, which are equal.

Put $D_r=W_{r,L}+W_{r,-L}-2W_{r,0}$. By R444–445 the difference is already divisible by $p^2$ at each maximal class, so the extra row weights, independent of the index and congruent to one, leave the residue of the quotient unchanged. Thus
$$
       D_1\in p^2\mathcal O,\qquad
       D_{137}/p^2\equiv
              -\alpha_m\,\frac{\omega^2 L^2}{\binom{p-1}2}Q_p\bmod p
$$
with $\omega$ as in R441. By (2) and the symmetry, exactly
$$
       D_{137}-R_L D_1=2W_{1,0}(R_L-R_0).
$$
The subtracted term has valuation at least three. This proves (1). The two ratios involve a varying weight and an ideal character selected by the local embedding. The calculation does not establish nonvanishing of their difference modulo $p^3$ at unbounded primes.
