# R57.449. An exact logarithmic square test on the weight-two tree

Take any sufficiently large $p\equiv1\bmod4$, using both splitting types in $F$. Keep $\alpha,\mu_b,V,u_b,I_r,J$ of R448 and $\delta=\tau_{137}$. Define
$$
          \mathscr H_p=
          \sum_b\delta(\mathfrak a_b)\int_V
                     \left(\frac{\log u_b(z)}{p\omega}\right)^2 d\mu_b
                              \ \in\mathbf Z_p                         \tag{1}
$$
with $\omega=1$ or $\sqrt{-30003}$ as in R441. The logarithms are divisible by $p$, and in the inert case have trace zero, so the assertion of integrality holds. Our test is
$$
 \boxed{\quad \mathscr H_p\ne0\quad\Longrightarrow\quad
     \mathrm{Sha}(E_{137}/\mathbf Q)[p^\infty],\
     \mathrm{Sha}(E_{219}/\mathbf Q)[p^\infty]\ \text{both finite}.\quad}
$$
It is enough that $\mathscr H_p$ be nonzero at **any** precision. More precisely, if it is nonzero then
$$
    \sum_{e=137,219}\operatorname{length}_{\mathbf Z_p}
         \mathrm{Sha}(E_e/\mathbf Q)[p^\infty]\le 2v_p(\mathscr H_p).
                                                                    \tag{2}
$$
The ground-point implication here does not assume nondegeneracy of a height pairing.

## 1. A valuation comparison including zero values

Write $S$ for the direct sum of the two usual $p^\infty$-Selmer groups on the ground. Take $B=48\cdot 40$ as in R423. Over the unramified coefficient DVR use the matrix of R424 on label 137, specialized to ground first angular parameter and to the transverse variable $x\in\mathbf Z_p$ corresponding to the ideal character $\rho_L^x$ of R446 (on prime-to-$p$ ideals), via norm to $F$. Denote this matrix by $A(x)$, with the conjugations of R424. This variable is defined because the avatar of $\rho_L$ factors through the pro-$p$ ring tower: on principal ideals its formula is $(z/\bar z)^L$, trivial on rational ideals and principal-unit valued on local units. Its value on the ideal class representatives is also in $1+p\mathcal O$. The character thus gives a continuous power with that range. Equivalently use the $B$-th power, then take the unique principal-unit $B$-th root. Indeed
$$
                \rho_L^{40}=b_F^L
$$
on ideals since $b_F$ has residue of order dividing $L$. The norm pullback varies on the full group of R424, and the specialization is analytic as in R430 §1. At $x=0$ its cokernel is the scalar extension of $S^\vee$ by R441 §3.

We claim, with infinite valuations allowed,
$$
                      v_p\det A(x)=2v_p J(x).                        \tag{3}
$$
First take $x>0$ divisible by $B$, so that $k=Lx$ gives exactly the powers of $b_F$ in R423. Set $s=B(p-1)p^a$ and let $a$ tend to infinity. Eventually $s>k$, and the matching conditions of R424 at depth one hold. At each such pair the specialization of the same full matrix to $(s,k)$ has determinant valuation $2v_p R_k$ in the degree $2s$ convention.

Indeed the label 1 determinant is a unit by the ground residual calculation in R441. In the quotient of the two determinants the Katz interpolation periods cancel; all residual local multipliers are units by R425 §3, since the finite conductors agree, the two weights are interior, and the embeddings, discriminants and period frames are fixed. The quotient of complex centers equals the square of the signed period quotient by R428 and R446 §2. This quotient is defined since the normalized donor is a unit by R447; the horizontal multipliers are also units. If the target center vanishes, both its interpolated value and its toric period are zero by the same formulas. The determinant comparison in R424 is an identity up to a unit in the full power series ring before specialization, so this case is included.

As $a$ increases the full character converges to the one defining $A(x)$: the first angular powers are trivial on the residual part and tend to one on the principal units. The signed quotients converge to $J(x)$ by R448. Equality of the absolute values passes to the limit and then from this dense set of $x$'s to all of $\mathbf Z_p$. This proves (3).

## 2. Keeping the entire finite part

Write $c=\operatorname{corank}S$, and $e_i>0$ for the elementary exponents of $S/S_{\rm div}$. For $x\ne0$, put $d=1+v_p(x)$. The character defining $A(x)$ is congruent to the ground character modulo $p^d$. Thus its cokernel reduced to depth $d$ has length $cd+\sum_i\min(e_i,d)$. Taking the determinant valuation and applying (3) gives
$$
              2v_pJ(x)\ \ge\ cd+\sum_i\min(e_i,d).                  \tag{4}
$$
As usual this includes zero determinant. If the germ is nonzero, its order is even by R448 and is at least $c/2$ by (4). In particular a failure of finiteness at either curve forces order at least four, including the identically zero possibility.

Since $J(0)=J'(0)=0$, bounded integration of the exponential series gives
$$
              [x^2]J(x)=\frac{p^2\omega^2}{2I_1(0)}\,\mathscr H_p .
$$
Thus nonzero (1) forces $c\le4$; the two rational ranks give equality, precisely finiteness of both usual primaries by Kummer. For $x=p^{d-1}$ and all sufficiently large $d$, the left side in (4) is then $4d+2v_p(\mathscr H_p)$. The finite quotient of $S$ is exactly the two finite Sha groups, so (4) proves (2).

Finally
$$
                        \mathscr H_p\equiv\alpha^{-2}Q_p\bmod p.
$$
On each depth-two cylinder in $V$, $\log u_b/(p\omega)\bmod p$ is R442's class logarithm by the principal correction and R446 §1. In the measure the parent term sums to zero modulo $p$ against its square, since on the $p$ children these values run over $\mathbf F_p$. The constant shift in $\phi$ cancels for the same reason. This proves the congruence and recovers R441. No assertion about nonvanishing of (1) for infinitely many $p$ has been made.
