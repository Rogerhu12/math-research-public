# R24. The stabilizer projection of the joint second coefficient vector is nonzero for infinitely many admissible study primes

**Status. Proved intermediate result.** There are infinitely many split study primes $p$ with an actual mixed auxiliary $Q$ of R17 for which the projection of one full coefficient vector of R22(5) onto invariants of its dyadic character stabilizer is nonzero. Quantitatively, for all sufficiently large $X$ there are $\gg X/(\log X)^{3/2}$ distinct $Q\le X$ with such a $p>(\log X)^4$. This concerns the coefficient vector after the R22 cancellations; the sum of its values against the specified genus test, together with the other terms of R22(5), has not been proved nonzero.

## Projection and the two Gaussian axes

Use the notation of [R21](R21-full-second-correction-and-nondegenerate-affine-logarithm-kernel.md) and [R22](R22-the-complete-second-joint-scalar-and-its-symmetry.md). Write $a=A+B$, $\delta=a^2-4$, $\alpha_X=\lambda(a_X)$, $u=u_\psi=\psi(h_X)$, $D f(X)=u(X)f(\iota X)$ and
$$
       G_\psi=(2D-a)Ku+2\alpha(au-2)=(2D-a)(Ku-2\alpha u).
$$
Indeed $D^2=1$, $u(\iota X)=u(X)$, $D u=1$, and $\alpha_{\iota X}=\alpha_X$ by R21's adjugate computation. Let $S_\psi\subset\Gamma$ stabilize $\psi$ on the dyadic fibre. Then $t_\psi(Xg)=t_\psi(X)$ for $g\in S_\psi$ by the actual simultaneous covariance in R22(1). Thus the coefficient vector can be replaced inside its pairing by its average $P_\psi G_\psi$ over $S_\psi$.

Here is the exact projection formula. Write $r(X)g=c_g(X)r(Xg)$ modulo $Q$, put $d_g(X)=\lambda(c_g(X))$, $\rho_g=\lambda(\det g)$ and $C_g=\sum_Y u(Y)d_g(Y)$. For $g\in S_\psi$, $u(Xg)=u(X)$ and $(\iota X)g=\iota(Xg)$, by conjugating the canonical norm-$Q$ quaternion to $g^{-1}\beta_Xg$. The rank-one formula gives
$$
 \alpha_{Xg}=\alpha_X+d_g(X)+d_g(\iota X)-\rho_g.
$$
For $X\ne Y$, $K(Xg,Yg)=K(X,Y)+\rho_g-d_g(X)-d_g(Y)$; both diagonal entries are defined as zero. Summing against $u(Y)$ and using $\sum_Yu(Y)=a$ gives, with $V=Ku-2\alpha u$,
$$
 V(Xg)-V(X)=(a+u(X))\rho_g-a\,d_g(X)-2u(X)d_g(\iota X)-C_g.
$$
If $g^r=cI$ projectively, iterating the row cocycle and summing against the invariant $u$ gives $r C_g=a\lambda(c)=ra\rho_g/2$. We may take $r$ prime to $p$; the expression is independent of the rational scalar used to represent $g$. Applying $2D-a$ now yields
$$
 G_\psi(Xg)-G_\psi(X)=\delta(d_g(X)-\rho_g/2).
$$
In particular the precise stabilizer projection is
$$
        P_\psi G_\psi(X)=G_\psi(X)+
        \frac{\delta}{2|S_\psi|}\lambda\!\left(
                 \prod_{g\in S_\psi}c_g(X)^2/\det g\right).             \tag{1}
$$
This derivation explains why detecting mere variation along a group orbit would not establish the assertion.

Choose the nontrivial $\psi$ with kernel $\{0,i\}\subset V_0$. The signed proper coordinate permutations defining $\Gamma$ identify $S_\psi$ with the normalizer of the unoriented $i$-axis. In the auxiliary split model, $i$ is diagonal, so this stabilizer preserves $\{0,\infty\}$, its two eigenrows. The element $j$ sends $x\mapsto-1/x$ and interchanges these axes. It fixes all three dyadic characters since its conjugation only changes coordinate signs.

For $Q=1\bmod8$ let $\beta=s+t i$ be the canonical Gaussian norm-$Q$ generator for one axis, so $s=1\bmod4$, $4\mid t$. The conjugate is the canonical generator for the other axis. Indeed an axis kernel requires $c\pm i e=0\bmod Q$ for the off-diagonal entries of a norm-$Q$ quaternion $s+t i+cj+e k$. Then $Q\mid c^2+e^2$, while $c^2+e^2<Q$ since $s$ is odd, proving the assertion. The labels $h$ are zero on both axes, and $\iota$ interchanges them. At $\infty$ the rank-one formula for $\operatorname{diag}(0,2s)$ gives $a_\infty=-2s$, and $a_0=2s$. Write $T_Q=a_Q(E_1)$ for the old Gaussian elliptic trace. It equals $2s$ up to sign by the good Gaussian CM Euler factor and the primary generator at $Q=1\bmod8$: $s+ti$ or its conjugate is primary as $s=1\bmod4$ and $4\mid t$. Odd-order logarithms disregard the sign. In particular $\alpha_\infty=\alpha_0=\lambda(T_Q)$.

On the two axes $(Ku)(\infty)=(Ku)(0)=0$. The infinity row vanishes entrywise. At zero, pair the nonzero affine $y$ with $-1/y$ under $j$: their logarithms have opposite signs and $u(-1/y)=u(y)$. A fixed point has zero logarithm by the same equality as $p$ is odd. Thus on this whole stabilizer orbit,
$$
       P_\psi G_\psi(\infty)=G_\psi(\infty)=G_\psi(0)
                              =2(a-2)\lambda(T_Q).                     \tag{2}
$$
There is no auxiliary normalization or congruence condition on a fixed Kummer unit in (2).

## A large mixed auxiliary family

Let $L=24\cdot73=1752$ and use the fixed polynomial
$$
             P(x,y)=1+L\big((137x+4)^2+(137y)^2\big).
$$
Iwaniec, *Primes represented by quadratic polynomials in two variables*, Acta Arithmetica 24 (1974), Theorem 1(ii), gives
$$
  \#\{Q\le X:Q\text{ prime},\ Q=P(x,y)\text{ for integers }x,y\}
                 \gg X/(\log X)^{3/2}.                                 \tag{3}
$$
The two partial derivatives are linearly independent. The polynomial is irreducible since its positive definite quadratic leading form has no real linear factor. It represents arbitrarily large odd integers. The leading coefficient is $L137^2$ on each square and the constant is $1+16L$, coprime both to $L$ and to $137$ (its residue there is $85$), giving primitive coefficients. The small discriminant is $\Delta=-4L^2 137^4$, and the great discriminant $D=\Delta$ by substitution in Iwaniec's formula (completing the square leaves constant one). Thus $\Delta$ is nonsquare and $D\ne0$ as required. This is a lower bound for distinct represented primes. [Original article, Theorem 1](https://doi.org/10.4064/aa-24-5-435-459) · [Original first page](https://matwbn.icm.edu.pl/ksiazki/aa/aa24/aa2451.pdf#page=1).

Every such $Q$ is $1\bmod 8$, $1\bmod3$, $1\bmod73$, and $85\bmod137$. Here $85=5\cdot17$ is a nonsquare modulo $137$: $(5/137)=-1$ and $(17/137)=(137/17)=(1/17)=1$. Thus $(137/Q)=-1$ and $(219/Q)=+1$, with $Q$ split in the old reference $k_3$ and inert in the joint field, as required by R17.

## A moving admissible divisor of the trace order

Choose fixed $0<\epsilon<\delta_0<1/4$, and $Y=(\log X)^4$. The following deletions cost $o(X/(\log X)^{3/2})$. We may omit $Q\le\sqrt X$ at the outset.

1. Delete $Q$ with a prime $l>Y$ satisfying $l^2\mid Q-1$. Over all integers the count is at most $\sum_{Y<l\le\sqrt X}(X/l^2+1)\ll X/Y+\sqrt X$.
2. Delete $Q$ with some prime $l>Y$ dividing both $Q-1$ and $t$ for $Q=s^2+t^2$ as above. Such $t$ is nonzero and $|s|,|t|\le\sqrt X$. One must have $s\equiv\pm1\bmod l$ and $t=0\bmod l$. Counting pairs in the box for each $Y<l\le\sqrt X$ costs $\ll\sum_l(\sqrt X/l+1)^2\ll X/Y+\sqrt X\log X$; all primes with this defect are included.
3. Delete $Q$ for which the part of $Q-1$ supported on primes at most $Y$ exceeds $X^\epsilon$, including multiplicities. The number over all $Q\le X$ is at most $X\sum_{d>X^\epsilon,\;P^+(d)\le Y}1/d$. With $\sigma=1/(2\log Y)$ this is at most $X^{1-\epsilon\sigma}\prod_{l\le Y}(1-l^{-1+\sigma})^{-1}$. The product is $\ll Y^C$ for an absolute $C$ by $l^\sigma\le e^{1/2}$ and the harmonic sum (enlarging the constant for the first primes). This bound gives the stated deletion.
4. Delete $Q$ with $\operatorname{ord}_Q(T_Q)\le X^{\delta_0}$. For each possible trace $T$ there are at most $O(X^{2\delta_0})$ such $Q>\sqrt X$. Indeed every one divides $\prod_{1\le j\le X^{\delta_0}}|T^j-1|$ of logarithm $O(X^{2\delta_0}\log X)$, and $2\le |T|\le2\sqrt X$ since $T=\pm2s$ with $s$ nonzero. The order is defined because $Q\nmid s$. Summing over $O(\sqrt X)$ possible traces proves the bound $O(X^{1/2+2\delta_0})$.

For any remaining $Q$ some prime $p>Y$ divides $\operatorname{ord}_Q(T_Q)$, since the order exceeds $X^{\delta_0}$ while the $Y$-smooth part of $Q-1$ is at most $X^\epsilon$. It divides $Q-1$ exactly once. Moreover it is $1\bmod4$: for $Y$ large $p\nmid L$, and $(Q-1)/L$ is a sum of two squares. Every prime $3\bmod4$ in a sum of two squares has even valuation, by descent using the nonsquareness of $-1$. Thus $p$ is a Gaussian split study prime. The deletion in step 2 gives $p\nmid t$. With the reductions of the primary generator at the two split study places of product $Q=1\bmod p$, $z=\pm1$ would make both reductions equal, forcing $2it=0\bmod p$. Hence $z\ne\pm1$ and $a=A+B\ne\pm2$. We have $Q=1\bmod4p$ and the original mixed conditions above. All fixed study and auxiliary exclusions in R17 disappear for sufficiently large $X$ after discarding finitely many $Q$.

Finally $p\parallel Q-1$ and $p\mid\operatorname{ord}_Q(T_Q)$ imply that $T_Q$ is not a $p$th power in $\mathbf F_Q^\times$. Therefore its actual order-$p$ logarithm is nonzero. Formula (2) proves the claimed nonzero stabilizer projection. The selected $p>(\log X)^4$ are unbounded. Unlike a distribution statement for any one fixed $p$, this proof selects the study prime after the auxiliary prime. For comparison, the fixed-power distribution for cubic residues of the trace of $E_1$ is the case treated by Koymans and Vang Uttenthal, *Elliptic curves and spin*, Theorem 1.2 and Corollary 1.3; their result is not needed here. [Published paper](https://doi.org/10.1017/S0305004125000428).

In R22 the specified vectors also satisfy the two orthogonalities (1) there. A nonzero value of $P_\psi G_\psi$ at the axes does not determine its image modulo the span of $1,u_\psi$, or its pairing with the original $t_\psi$. The existence theorem above does not impose the additional old-unit Kummer conditions used in one optional final subfamily of R22 and does not claim any nonzero complete period.