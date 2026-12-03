# R21 — The same original Kronecker pivot under a genuine elliptic translation

**Status: proved intermediate result; the usual-primary infinitude target remains unproved.**

All germs below are based on one fixed smooth algebraic source curve over one fixed number field, in a fixed algebraic local parameter. The actual quartic transport from $A:y^2=x^3-5x$ to $E_1$ is the one in [R17](R17-actual-two-map-weighted-kronecker-minors-in-an-algebraic-coordinate.md): choose $a_5^4=5$ and use $(x,y)\mapsto(x/a_5^2,y/a_5^3)$, whose pullback on invariant differentials is multiplication by $a_5$. Fixed denominator clearing is allowed once, independently of $N,m,p$.

Use the unprojected positive-row minor $\Delta_{N,d}$ of #52 R4. Its rows are $k=1,\ldots,N$, and its fixed first independent columns are $0\le j_1<\cdots<j_N$. Let $b$ be the original number of tame marks and put
$$
           e_N=\sum_{s=1}^N(j_s-(s-1))\le b(N+1)+N.
$$
Fix a genuine algebraic based elliptic map $P(t)$ to the actual Kronecker target $E_1$ in the original normalization (with the fixed quartic transport specified above). Its formal invariant logarithm is $z(t)=\log_{\omega_1}P(t)$, of contact $a\ge1$. Use the actual augmented columns $g_l(u)=\sum_{k\ge0}h_{k,l}u^k/k!$ of R70. Define
$$
             Z_N(t)=\det\big(g_{j_s}^{(k)}(z(t))\big)_
                                      {1\le k,s\le N},\qquad
             A_{N,m}=[t^m]Z_N(t).
$$
Then $Z_N(0)=\Delta_{N,d}\ne0$ exactly. The derivatives here are in the elliptic additive variable **before** substitution of $z(t)$. The following estimates refer throughout to this same germ and its coefficients. All good-prime exceptions can be fixed independently of $N,m$.

* At every ordinary split place, every $A_{N,m}$ has valuation at least $B_p(N)=2\sum_{i=0}^{N-1}v_p(i!)$, including $m=0$.
* At an inert good place the maximum denominator exponent of all $A_{N,m}$ for $m\le n$ is at most
  $$
                    E_p(n,e_N)=\sum_{r\ge1}
                               \min\{e_N,\lfloor n/(ap^r)\rfloor\}.
  $$
  With weights summing to one at each rational prime, the total upper cost is
  $$
                 \sum_{i=1}^{e_N}\psi_{\mathrm{inert}}(n/(ai))
                     \ll (n/a)\log(2+\min(e_N,n/a)),
  $$
  where $\psi_{\mathrm{inert}}(x)=\sum_{p^r\le x,\ p\equiv3\pmod4}\log p$.
* At each complex embedding,
  $$
               \log|A_{N,m}|\le\tfrac12 N^2\log N+O(N^2+m).
  $$
  Every fixed exceptional finite place costs $O_v(N^2+m)$. The constants may depend on the fixed original row and on $P$.
  
Consequently for every **nonzero** $A_{N,m}$, taking $n=m$, the nonnegative excesses of its split valuations over $B_p(N)$ and its inert valuations over $-E_p(m,e_N)$ have total weighted logarithmic sum $O(N^2+m\log(2+\min(N,m)))$. The bound is quadratic for $m\ll N^2/\log(2+N)$. It includes increasing $N,m$ simultaneously. A separate nonzero coefficient or family with a genuine Selmer-dependent lower bound on these same excesses is necessary for an arithmetic application.

## Cancellation on the true exterior power

Write $\alpha=-2d(1+i)$. By [the original R70, (4)](../../Astra-TwoSha-421b40c0-20261203/results/R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md) and the integral geometric realization in [R5](R5-inert-kronecker-block-and-its-exact-rank.md), one can work on $E_1^\natural$ at the formal point projecting to $P'=[\bar\alpha]^{-1}P(t)$. If $H_l$ are the functions of #52 R5, let $\Pi_r$ be averaging with coefficients $\epsilon^{-r}/4$ under the true fourth-root action $[\epsilon]^*$. The full fixed function is
$$
     G_l=\alpha^{l+1}\sum_{r+l\ \mathrm{even}} C_{r+l}^{-1}\Pi_r H_l,
                 \qquad C_j=-2id(1+i^{-1-j}),
$$
where $r$ runs over residues modulo four. Its horizontal value at additive argument $z/\bar\alpha$ is $g_l(z)$. The vertical coordinate $U$ transforms by $\epsilon^{-1}$. Since $\partial_UH_l=lH_{l-1}$, we have $\partial_U\Pi_r H_l=l\Pi_{r+1}H_{l-1}$. Relabeling $r+1$ retains $r+l$ in $C_{r+l}$, so the actual full columns satisfy
$$
                       \partial_U G_l=\alpha l G_{l-1}.
$$
For $l=0$ the derivative is zero. The horizontal invariant derivation $\mathcal D=D_E-x\partial_U$, $D_E=d/\omega_1$, commutes with $\partial_U$. The functions whose determinant is restricted to the horizontal section are $\bar\alpha^{-k}\mathcal D^kG_{j_s}$. Applying $\partial_U^h$ to the determinant lowers the sum of the column indices by $h$, by the product rule and the full-column relation; every nonzero term must retain $N$ distinct nonnegative indices because the row operators are identical on each column. Thus all terms vanish for $h>e_N$. The determinant has fiber degree at most $e_N$, also in the chart $W=U-1/t_E$ regular at the origin. This reasoning works for any common list of horizontal differential row orders; the bounds stated here use the original consecutive positive orders.

R5 constructs **all** $H_l$ integrally on one fixed open containing that entire fiber. Shrink the base open to avoid all the rotated marks, still independently of $l$. The fixed markings, true fourth-root actions and fixed $\alpha,C_0,C_2$ only exclude finitely many places. The horizontal derivation is integral there near the origin: in the regular chart its vertical component times $\omega_E$ is $-x\omega_E-d(1/t_E)$, regular and integral by cancellation of the double pole, and the invariant base field is integral. All the displayed determinant functions are therefore regular integral functions near the identity fiber, uniformly in $N$. As polynomials in $W$ their coefficient germs on the base are integral, since on a trivialization of the affine-line torsor the coordinate ring is the polynomial ring of the base. Restriction of the fixed quasi-isogeny $[\bar\alpha]^{-1}$ uses its unique integral formal inverse at these places.

On the horizontal leaf in an algebraic base uniformizer $s$, write $W(s)=\sum_{j\ge1}w_j s^j$. Since $dW$ is integral, $jw_j$ is integral in every degree. An occurrence of $w_j$ whose valuation is at most $-r$ therefore has $j\ge p^r$. The substituted base parameter $s(P'(t))$ has order $a$ and unit leading coefficient at all these places. In any contribution through degree $n$, the number of fiber factors costing at least $r$ valuation units is therefore at most both $e_N$ and $\lfloor n/(ap^r)\rfloor$. This proves the stated inert bound uniformly, with no small-prime asymptotic or fixed-$N$ limit. Summing the integer minimum by its successive indicators gives the $\psi_{\mathrm{inert}}$ formula; Chebyshev's bound gives its uniform estimate. If $1\le e_N=o(n/a)$, the prime number theorem gives the sharper total upper bound $(1/2+o(1))(n/a)\sum_{i\le e_N}1/i$.

## The ordinary measure of the shifted positive rows

At a good split place use the actual additive measure $\nu$ of #52 R2 (2). The normalization of #14 R68's full-grid supplement is $\iota^*\omega=\Omega d\log Q$, $\lambda_p\in\mathbf Z_p^\times$. Thus with $A=-\lambda_p/\Omega,\ B=1/\Omega$,
$$
               h_{k,l}=A^k B^l\int x^ky^l\,d\nu(x,y)
                        \quad(k>0,\ l\ge0).
$$
Let $Q(t)=1+\iota^{-1}(P(t))\in1+t\mathcal O_v[[t]]$, in the same multiplicative parameter. Each coefficient of $Q(t)^{-\lambda_p x}$ is a continuous integral function on $\mathbf Z_p$: indeed $-\lambda_p x\in\mathbf Z_p$ and the finitely many relevant binomial polynomials are integral-valued. Since $\log Q(t)=z(t)/\Omega$, coefficientwise formal expansion yields
$$
      g_l^{(k)}(z(t))
          =A^kB^l\int x^ky^l Q(t)^{-\lambda_p x}
                                                \,d\nu(x,y),\qquad k\ge1.
$$
Every moment used has positive first exponent $k+h$, even for the constant coefficient of the shifted germ; R2's subtracted zero axis is harmless. For each fixed finite $t$-jet this is an integral measure with values in the truncated integral series ring, obtained by weighting the original measure. Approximate its finitely many moment integrals by finite atomic values, coefficientwise. Cauchy–Binet expresses its determinant as a sum of weights times two alternants on one subset of atoms. Each is divisible by the Vandermonde, which at any integral list of length $N$ is divisible by $\prod_{i<N}i!$, as proved in R4. The bound survives the limit and the row and column unit scalars. Reversing the split embedding uses the same R4 normalization at that place. This proves the original split lower bound for every translated coefficient.

## Complex and exceptional heights

At a complex embedding the underlying original unaugmented array is a scalar sign times the chosen array or its conjugate, since $S_{k,l,d}\in\sqrt d\,\mathbf Q(i)$. Use the corresponding R70 entire kernel
$$
                  K(u,v)=(\sigma(u)/u)A_0(v)F(u,v),\qquad A_0(0)=1.
$$
This is $u$ times R70's entire pole-cleared kernel and has the same quadratic exponential growth bound after adjustment of its constant. Choose a fixed closed complex $t$-disk on which $z(t)$ is bounded and small and $\sigma(z(t))/z(t)$ stays nonzero. Translation $K(u+z(t),v)$ has the same separate-radius bound uniformly on this disk. If $C_{r,s}(t)$ are its ordinary coefficients in $u,v$, Cauchy's estimate with radii of order $\sqrt{r\vee1},\sqrt{s\vee1}$ gives
$$
    \log|C_{r,s}(t)|
       \le -\tfrac12\bigl(r\log(r\vee1)+s\log(s\vee1)\bigr)
                                                   +O(r+s+1).
$$
Recover $F(u+z(t),v)$ by multiplication by the two separate inverse germs $(u+z(t))/\sigma(u+z(t))$ and $A_0(v)^{-1}$. Their Taylor coefficients satisfy a fixed exponential bound, uniformly for these $t$. Cauchy–Binet for the two triangular convolutions in the normalized coefficient matrix only uses two increasing lists $r_i\le i$, $s_i\le j_i$, $1\le i\le N$. Their sum deficits relative to these two target lists are at most $N,e_N$ respectively because each increasing list has sum at least $N(N-1)/2$. Both inverse triangular minors have log size $O(N^2)$, as do all counting and determinant-expansion errors: there are at most exponentially many subsets of the $O(N)$ allowed positions, and at most $N!$ permutations per determinant. All the indices are $O(N)$ by R4. The drop from $\sum i\log i+\sum j_i\log(j_i\vee1)$ to the analogous sum on $r_i,s_i$ is $O((N+e_N)\log(2+N))$, by the mean value bound. Finally multiply the entire selected normalized determinant by $\prod i!j_i!$. Stirling's formula and the R4 index bound give $\log|Z_N(t)|\le \tfrac12N^2\log N+O(N^2)$ uniformly on this disk. All $k>0$, so derivatives of $F(u+z(t),v)$ coincide with those of the augmented kernel. Another Cauchy estimate in $t$ proves the stated archimedean bound.

At each fixed exceptional nonarchimedean place, the fixed algebraic map, its logarithm, and the original bivariate kernel have positive local radii. For the latter, R69's raw estimate $v(S_{k,l,d})\ge-C_v(1+k+l)$ still gives positive radii upon division by $k!l!$. Shrink a fixed $t$-disk and both kernel disks so that $F(u+z(t),v)$ is bounded there. Cauchy's estimate for its normalized coefficients costs $O_v(k+l+1)$; returning to the raw derivatives can only improve the absolute value at a finite place. Determinant expansion and extraction of the $m$-th $t$-coefficient give $v(A_{N,m})\ge-O_v(N^2+m)$. The product formula and R4's prime sum of $B_p(N)$ now give the asserted same-coefficient excess budget.

This argument proves neither the nonvanishing of a prescribed positive $A_{N,m}$ nor any excess inferred from a secondary linear form alone. The nonzero constant coefficient remains the actual original pivot. The original usual-primary infinitude question remains open.

## A single moving row with the original pivot as its nonzero slope

Fix $1\le k\le N$. In the original $N$-row pivot matrix replace only row $k$, in its original position, by
$(g_{j_s}(u)-g_{j_s}(0))_{s=1}^N$; keep the other raw rows $h_{i,j_s}$ unchanged. Call the determinant $E_{N,k}(u)$. Direct expansion of the replacing row gives
$$
                  E_{N,k}(u)=\Delta_{N,d}\frac{u^k}{k!}
                                    +\sum_{r>N}e_{N,k,r}\frac{u^r}{r!}.
$$
Indeed every other row $r\le N,\ r\ne k$, repeats a retained row, whereas row $k$ restores the original matrix. Each raw coefficient $e_{N,k,r}$ is the characteristic-zero determinant with that row replaced by the original $r$-th row. It is integral at every good place, **uniformly in all three indices**, by the raw integrality of R69. For $k=1$, write $E_N=E_{N,1}$; then $E_N'(0)=\Delta_{N,d}\ne0$ for every $N$. The parity of the original array kills all even powers for this choice: in a nonzero determinant term the summed row and column indices have the same parity; the nonzero constant pivot already fixes that parity.

Every coefficient of $E_{N,k}(z(t))$ has the same good inert upper payment above with $e_N$ replaced by $j_N=O(N)$. Indeed this function is a linear combination of the $G_{j_s}$ plus a constant, with cofactor and constant coefficients integral at the good inert places. For the constants $g_l(0)=h_{0,l}=D_E^l f_d(0)$, R5 also gives integrality uniformly in $l$. At a split place the positive fixed rows have the R2 measures as above; the replacing row has integrands $y^{j_s}(Q(t)^{-\lambda_p x}-1)$ after the column scalings. The constant subtraction makes this exact using only positive first moments. On any finite atomic approximation, with selected atom set of size $N$, the $y$-alternant retains its entire Vandermonde. In the $x$-determinant expand along the exceptional row, so that every term still has the Vandermonde of its $N-1$ common, distinct positive monomial rows. The integral exceptional weights cost nothing. Therefore every coefficient retains $B_p(N)-v_p((N-1)!)$. Summed over the split primes that loss is $O(N\log(2+N))$.

At complex places expand along the replacing row. Each cofactor is a raw R4-type determinant of size $N-1$ with the two original index lists minus one index apiece. Both lists still have $O(N)$ total deficit from $0,\ldots,N-2$ and largest index $O(N)$, so the preceding pole-clearing Cauchy–Binet estimate gives $\tfrac12N^2\log N+O(N^2)$ for the cofactors. The moving entry has logarithmic norm $O(N\log(2+N))$ on a fixed small source disk, by the ordinary two-variable Cauchy bound applied in the second variable on a fixed disk and then restoring $j_s!$. This is absorbed in $O(N^2)$. The finitely many exceptional places and extraction of each coefficient are handled by the same fixed-disk argument as before. Thus the quadratic budget in the stated moving-index range also holds for each nonzero coefficient of the actual one-row replacement, after the explicitly stated ordinary loss.

There is a direct statement about the registered original second functional when $P$ is an actual R6 numerator with $z(t)=\lambda J(t)$. Here is the exact extension of the original secondary functional to centered analytic inputs. Fix a sufficiently large inert prime, put $M=p+1$, and use the original radial parameter $x$, first node $x_*$, and $\Phi=pX^{-M}$. For any centered input $B$ on a strict enlargement of the first disk write $V_B=P_M B$, $A_B=V_B(x_*)$, and define
$$
 \mathcal T_p(B)=W_B(x_*),\qquad W_B(0)=0,\qquad
 dW_B=(V_B-A_B)d\log\Phi-A_B\,dx/x.
$$
This is the regularization of [the original R67 secondary primitive](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-original-inert-slope-as-a-second-primitive-at-the-torsion-heegner-projection.md). Since $d\log\Phi=M\,dx/(x-x_*)-dx/x+$ a regular form, both the pole at $x_*$ and the residues at zero cancel. On the original numerator $A_J=0$, so $\mathcal T_p(J)=K_J(*)$ with the original normalization. The functional is bounded for the Gauss norm on any fixed strict enlargement of the first disk which stays before the next shell. Indeed the finite tame projector and evaluation at $x_*$ are bounded. Division of $V_B-A_B$ by $x-x_*$ and of $V_B$ by $x$ is bounded on a smaller strict disk, by the coefficient identity for the difference of powers. Multiplication by the regular coefficient is bounded; integration to a still smaller strict disk is bounded because $\sup_{n\ge1}|n|_p^{-1}(R_1/R_2)^n<\infty$ for $R_1<R_2$. Evaluation at $x_*$ is again bounded. These nested radii can all be chosen beyond the original first disk.

At this fixed inert prime apply this original bounded $\mathcal T_p$ on such a smaller strict enlargement. If $h$ is a sufficiently large integer, the preceding uniform integrality and Legendre's bound $v_p(r!)\le r/(p-1)$ give
$$
 v_p\left(\mathcal T_p\big(E_N(p^h\lambda J)\big)
                      -p^h\lambda\Delta_{N,d}K_J(*)\right)
                \ \ge\ (N+1)(h-C_p)-C_p'
$$
with constants independent of $N,h$ once the local disk is fixed. In fact if $\|\lambda J\|\le p^{b_p}$, one can take $C_p=b_p+1/(p-1)$; the bounded-functional norm supplies $C_p'$. The input is evaluated on the actual elliptic multiplication $[p^h]P$. Without this multiplication, on a strict source disk of valuation radius $v<1/(p+1)$ close to $1/(p+1)$, the algebraic target parameter has Gauss valuation $av$. When $av>1/(p-1)$ its logarithm has the same norm: its linear term is a unit and all higher coefficients cost at most $v_p(r)$. For the actual fourth-contact map this gives
$$
 \liminf_{N\to\infty}\frac1N v_p\left(
       \mathcal T_p(E_N(\lambda J))-\lambda\Delta_{N,d} K_J(*)\right)
                      \ \ge\ \frac4{p+1}-\frac1{p-1}.
$$
Approach the first radius only after the fixed-disk bound for $N\to\infty$. Thus a vanishing original secondary makes an actual determinant with a local functional in one row small to increasing precision. The other rows and the nonzero first slope remain those of the same original pivot. In contrast, R17's algebraic row replacements lead to numbers that are a fixed algebraic derivative coefficient times $\Delta_{N,d}$; their slope weights and their product formula apply to those numbers. Here the integral height bounds concern coefficients of $E_N(z(t))$. The local value $\mathcal T_p(E_N(\lambda J))$ involves $p$-dependent moments, and the argument does not identify it with one of those fixed algebraic coefficients.
