# R1907 — One Eisenstein norm sum with twelve lifts per pair and a positive proportion in every row

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-one-eisenstein-norm-sum-with-twelve-lifts-per-pair-and-a-positive-proportion-in-every-row.md)。以下保留全部证明正文。

# One Eisenstein norm sum with twelve lifts per pair and a positive proportion in every row

Take $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\omega]$, $\omega^2+\omega+1=0$, $N(a)=a\bar a$. For distinct large inert rational primes $q,r$ put $m=qr$. Use $C_t=(\mathcal O/t)^\times/\mathbf F_t^\times$ for $t=q,r$, written additively, with $[a]_t$ denoting the residue class in this group. The two fixed bounded integer rows $b_{EE},b_{ER}$ and tensors $W_{AB}$ are those of [the two-type calculation](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md).

There is one fixed modulus $M$ supported on $2,3,5$ and there are fixed bounded integer functions $\Phi_{AB}$ on $(\mathcal O/M)^2$ specified below such that
$$
 \boxed{\displaystyle
       \sum_{\substack{a,b\in\mathcal O\\N(a)+N(b)=m}}
          \Phi_{AB}(a,b)[ab]_q\otimes[ab]_r
                       =48\,W_{AB}\in C_q\otimes C_r .}             \tag{1}
$$
No coprimality conditions or exclusions of axes are needed. In particular this is an integer quaternary equation with fixed left hand side form
$$
           x^2-xy+y^2+u^2-uv+v^2=qr .
$$
On the clusters with $\gcd(q+1,r+1)=24n$ in that calculation, (1) vanishes **in the entire group** under failure of the target, once the least prime factor of $n$ is sufficiently large. Its nonvanishing is equivalent to $24W_{AB}\ne0$, since $n$ is odd. We also show that in the diagonal table **every single row and every single column** has a positive proportion of strictly positive entries and a positive proportion of strictly negative entries, with a common lower bound for large primes.

## 1. A fixed alphabet and all the lifts

Use the same definite algebra $B=K+jK$ with $j^2=-1$, $jc=\bar c j$. Write elements as $\alpha=a+bj$. The order $\mathscr R=\mathcal O+\mathcal O j$ is maximal: the determinant in absolute value of the trace form is $3^2$ by the two orthogonal copies, so its reduced discriminant is the algebra discriminant $3$. Reduced norm is $N(a)+N(b)$. The order is Euclidean on either side since the covering radius of the Eisenstein lattice is $1/\sqrt3$, giving a nearest-element norm at most $2/3$. In particular every right ideal is principal, by dividing by a nonzero element of smallest norm on the appropriate side. The units are the six Eisenstein units and their multiples by $j$.

At the old primes use exactly the original finite automorphic row, with the old test vectors included in the function. At other primes use the right $\mathscr R_t^\times$-fixed vector. For a residue $\alpha$ of norm prime to $30$, let its input be the adele with components $\alpha^{-1}$ at $2,3,5$ and one elsewhere. Evaluate the cleared rational diagonal row on this input. For the crossed row use the original signed integer trace (1) of [the crossed period](../notes/2026-12-08-two-inert-auxiliary-primes-and-one-mixed-residue-symbol-for-the-rank-two-curve-with-coefficient-225.md), with the norm branch given by $\chi_{-8}(N\alpha)$. These prescriptions define $\Phi$ on the residues that occur, with zero allowed on unused residues. Take $M$ divisible by eight and sufficiently deep for the three fixed compact open stabilizers, so right invariance makes the prescription a function of reduction modulo $M$. All values and the denominator clearing are fixed in advance. In the diagonal case multiplication of $(a,b)$ by a common old local unit of $\mathcal O$ leaves the value unchanged, by the full old torus invariance after inversion.

An ordered pair of first-neighbor lines at $q,r$ specifies a unique integral right ideal: at each new prime the matrices have image in that line, and elsewhere use the full order. The ideal has index $m^2$. Its generator $\alpha$ has norm $m$ by the determinant of left multiplication, and there are exactly twelve generators. Conversely every solution in (1) gives such an ideal, since the local elementary divisors have valuations $0,1$. The two lines are the images of the local matrices. The adele equal to $\alpha$ at $q,r$ and one elsewhere represents those two neighbors. Left multiplication by the global $\alpha^{-1}$ and right multiplication by units at the other good places identify its evaluation with the old input defining $\Phi$. In particular the value agrees on all twelve lifts.

## 2. The product of the two Eisenstein coordinates

For $t=q,r$, both $a,b$ are units modulo $t$. Otherwise $t$ inert and the norm equation force both divisible by $t$, contradicting $t^2\nmid m$. Choose $s_t\in\mathbf F_{t^2}^\times$ with norm $-1$. Use a split matrix model in which multiplication by $K$ is the usual field action and $j$ acts by $X\mapsto s_t\bar X$. If $U$ generates the image line of $X\mapsto aX+b s_t\bar X$, then
$$
               U/\bar U=a/(\bar b\bar s_t)=s_t b/\bar a .
$$
This follows by comparing the two coefficients with those of the conjugate map. It identifies the exact line by Hilbert 90. In particular the map from the shell to
$$
       \{z\in(\mathcal O/m)^\times:z\bar z=-1\},\qquad z=b/\bar a
$$
is twelve-to-one. Equivalently each lattice $b\equiv z\bar a\bmod m$ is a principal right ideal with norm form isometric to $m$ times the original form. Its twelve shortest nonzero vectors are precisely these solutions.

In additive circle notation the same equality gives
$$
                          2[U]_t=[s_t]_t+[ab]_t .
$$
Weights in (1) thus use twice the original label up to a fixed translation at each prime. No division by two is used. The two zero marginals remove all translation terms after summation, and the twelve lifts give the multiplier $12\cdot4$. Use the marking convention in which the line is acted on by multiplication. Simultaneously reversing both labels leaves the tensor unchanged. This proves (1).

## 3. Which norm component contains the diagonal row

We supply the sign check needed for the positivity assertion. Write $f$ for the diagonal rational automorphic vector of [the diagonal comparison](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md). It is nonzero and invariant by the full old tori. For any good inert $l$ its entire single-neighbor table at the base vanishes.

Indeed its Fourier characters on $C_l$ must be trivial on the image of $\mathcal O^\times$: a global unit acting at $l$ can be transported to the other places where it fixes the vector. These characters are exactly the ring class characters of conductor dividing $l$ since the maximal order has class number one. For the trivial character the table sum is zero by $a_l(E)=0$. For a nontrivial character $\xi$ the unitary CM character of $E$ twisted by $\xi$ has sign $-1$, including when $\xi$ has even order. Here are the details for the latter qualification.

The original sign is $+1$. At the new inert place the conductor-one normalized Gauss sum on the quotient is $\xi(\sqrt{-3})$ or its inverse, which coincide. This follows by summing the nonzero points on each rational line with the trace additive character: the trace-zero line gives $l-1$ and the other lines give $-1$. The uniformizer value of the original unitary character is $-1$. At the old inert places the unramified twist values on rational uniformizers are one. At the ramified place over three, the conductor exponent of the CM character is four (the ideal $(90)$), and the different exponent is one. The unramified twist multiplier in the epsilon factor is therefore the fifth power, up to inversion, of the character on the ramified uniformizer. By the global product relation at $\sqrt{-3}$ this is the inverse of the new trace-zero line value, since both have square one. Thus the two signs from that line cancel, leaving the local change $-1$. The twists are conjugate self-dual, so the central value vanishes. The same toric period identity used in the diagonal comparison now kills the Fourier evaluation. This argument needs no nonzero local test integral for the implication from central vanishing to zero period. Fourier inversion proves the claim.

Use a fixed finite double quotient $\mathcal Y$ for $f$ modulo center. At the old primes take the full local tori times sufficiently small principal subgroups normalized by them, and elsewhere the maximal units. Such subgroups exist by compactness of the tori modulo center, or by intersecting their conjugates of a compact open subgroup. Use the probability mass $\mu$ from inverse stabilizer sizes. The norm character $\chi_K\circ\operatorname{nrd}$ is well defined and its signs partition the set into $\mathcal Y^+,\mathcal Y^-$. There are precisely two one-dimensional systems: a norm character must be quadratic by the center, unramified away from three because the old unramified quadratic tori have surjective norm on units, and trivial on the local norm group at three. Thus only $1,\chi_K$ occur and both are allowed. Both signs have mass $1/2$ by character orthogonality.

At any inert good prime $l$, for a function $H$ on the fixed set the ordinary adjacency satisfies
$$
       (T_l H)(x)=2(l+1)\sum_{y\in\mathcal Y^{-\operatorname{sign}(x)}}
                          \mu(y)H(y)+O_{\mathcal Y}(\sqrt l\,\|H\|_2).
                                                                    \tag{2}
$$
This is the two-character projection with the Jacquet–Langlands and Deligne bound on its complement. Apply (2) to $|f|^2$ at the identity. The left side is zero for every such $l$ by the single-neighbor calculation. Letting $l$ grow proves $f|_{\mathcal Y^-}=0$. Since $f\ne0$, it is nonzero somewhere on the positive part. Applying (2) to $f$ at a negative vertex and using $T_l f=0$ shows its positive-part mean is zero. Hence it has both signs there.

## 4. Every individual marginal has substantial support

Fix any first line at $q$. Its old class lies in $\mathcal Y^-$. The $r$-neighbors of this class with multiplicity give precisely the column of the two-prime table with that line fixed. Apply (2) to the indicators of $f>0$ and $f<0$. Their two proportions are
$$
              2\mu(f>0)+O_{\mathcal Y}(r^{-1/2}),\qquad
              2\mu(f<0)+O_{\mathcal Y}(r^{-1/2})
$$
uniformly in $q$ and its line. Both main terms are positive. The same argument interchanges $q,r$. Thus the bounded alphabet used in (1) has substantial support even after one of the two residue directions is prescribed. The two prescribed logarithm weights and the complete summation in (1) are still essential.
