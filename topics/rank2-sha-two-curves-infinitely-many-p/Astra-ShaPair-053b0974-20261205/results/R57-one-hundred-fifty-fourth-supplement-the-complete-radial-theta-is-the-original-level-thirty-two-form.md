# The complete radial theta series is the original level-32 form times its physical angular reading

**已证明的中间结论；两个原目标均未完成。**

Use the complete radial binary theta series $\mathcal S$ of R57.152, with exactly its two fixed lattices, old residue test, nonunit components, punctured auxiliary cone, and $J:\mathbf F_q^\times\to R=\mathbf Z/p^a$, for odd $p^a\mid q-1$. Put $d=219$. Write $f_{32}(X)=\sum_{k\ge1}a_k X^k$ for the normalized weight-two newform of $E_1:y^2=x^3-x$. The entire series satisfies

$$

                       \mathcal S(X)=J(B_q)f_{32}(X^{dq})\quad\text{over }R.          \tag{1}

$$

This applies to the actual radial series before any Hecke projection. It includes both the auxiliary-prime Euler recursion and the odd primes dividing $d$.

### The dyadic distribution in each residue line

For any odd triple $n$, let $c(n)\in(\mathbf Z/2)^2$ be the sum of the axis labels indexed by $(2/n_i)=-1$, as in R57.151. Put $w_h(n)=4{\bf1}_{c(n)=h}-1$ and $w=w_0$. For each positive odd $k$, among the complete triples of norm $d k^2$, each of the 32 coordinate triples modulo 8 compatible with that norm modulo 16 occurs equally often. Indeed the Tunnell calculation of R57.152 shows that the sum of $w$ is zero, giving exactly one quarter of the points at colour zero. Permutation of coordinates carries the other three colours transitively. The three bits $((n_i^2-1)/8\bmod2)_i$ have a fixed total parity modulo two, so each colour specifies their full triple. Independent sign changes on the odd entries give each of the eight residue triples with those bits, with equal multiplicities.

Fix $k_0$ odd with $q\nmid k_0$. Among the $q$-primitive triples of norm $d k_0^2 q^{2t}$, $t\ge1$, the same uniform distribution modulo 8 holds **on each projective image line modulo $q$**. For $t=1$ apply the unique Smith inverse in R57.151 to the normalized representative for that image. It takes the whole preceding anisotropic shell; the map $R_\beta n=\beta^\dagger n\beta$ is invertible modulo 8 and carries the 32 allowed residues bijectively onto the new set, since it scales the norm by $q^2$. Inductively the preceding shell is $q$-primitive, and one takes all image lines except $\ker M(\beta)$, as in R57.152. Each such fibre is uniform, and the same bijection of residue classes applies. In particular for every odd-norm quaternion $\alpha$ with integral coordinates, the sum of $w(R_\alpha n)$ on any of the complete individual fibres is zero: its odd determinant gives a bijection between the two allowed sets of residues modulo 8.

For $j$ odd let $U_j$ be the sum over all $q$-primitive $n$ of norm $d q^2 j^2$ of $w(n)J(r(n))$, where $r(n)=m_0\cdot n$, $m_0=(-5,5,-13)$. These readings are units before applying $J$ since $m_0$ is anisotropic on the residue lines. Let $c_j=[X^{dqj}]\mathcal S$. The common-cone formula and ideal splitting multiplicities of R57.152 give

$$

                  2c_j=\sum_{s\mid j,\ q\nmid s}\chi_{-219}(s)U_{j/s}.              \tag{2}

$$

Indeed the zero vectors on either binary leg are excluded by the punctured cone. Its condition is $q\nmid r$, hence all the divisors in R57.152 (5) are prime to $q$. In passing to $U_{j/s}$ from the half-shell, $J(A)=J(-r/2)$, and scaling the triple by $s$ adds $J(s)$. All constant contributions vanish by the zero total of $w$. Opposite orientations give the same reading since $J(-1)=0$. There are no coefficients outside these $dqj$, $j$ odd.

### Hecke away from the auxiliary prime

For each odd prime $l$ use one integral Hamilton representative $\alpha=A+v_1i+v_2j+v_3k$ for each norm-$l$ line. For $l\equiv1\pmod4$ take the original $A\equiv1\pmod4$ and all $v_i$ even. For $l\equiv3\pmod4$ take $A$ even and $v_i$ odd modulo the common sign. There are $l+1$ representatives in either set. Jacobi's four-square count is $8(l+1)$ on norm $l$; there is one distinguished odd coordinate in the first case and one distinguished even coordinate in the second, giving the stated count by permutation and sign. If two prescribed matrices have the same image at $l$, their quotient on the domain is an integral norm-one quaternion: its only possible denominator is $l$, and the rank-one image condition clears it. The integral norm-one units are $\pm1,\pm i,\pm j,\pm k$; preserving the distinguished scalar coordinate leaves only the common sign. Thus the images are a complete list, as are the kernels by adjunction.

For any odd triple $n$, one has the **integer identity**

$$

                          \sum_{\alpha}w(R_\alpha n)=a_l w(n).                       \tag{3}

$$

For $l\equiv1\pmod4$, the R57.151 calculation modulo 8 is valid without a restriction on $l\pmod8$: $R_\alpha n-ln\equiv4((v/2)\times(1,1,1))\pmod8$. Hence $c(R_\alpha n)=c(n)+h_\alpha$, where $h_\alpha$ is the axis sum of the bits of $v/2$. The three nonzero-label counts in the $\alpha$-set are equal by permutation. The sum is therefore an integer $\lambda_l w(n)$. To identify its scalar directly, sum at the test norm $n\cdot n=3$ where the total of $w$ is 24. At norm $3l^2$ primitive outputs at $l$ occur once by the same Smith inverse argument. Each nonprimitive output $ln_1$ occurs $1+(-3/l)$ times, since its inverse is integral exactly when the line at $l$ is preserved by $M(n_1)$. Therefore the eigenvalue is the $T(l^2)$-eigenvalue on Tunnell's $g\theta_2$ at index 3: its coefficients at indices $3$ and $3l^2$ are one twelfth the two weighted sums, by R57.152. Theorem 2 of Tunnell identifies this eigenvalue with $a_l$.

For $l\equiv3\pmod4$ all $v_i$ and $n_i$ are odd. Direct multiplication gives $(R_\alpha n)_j\equiv -l n_j+2v_j\sum_k v_k n_k\pmod8$ since $v\times n$ has even entries and $A$ is even. Set $s_j=\chi_{-4}(v_jn_j)\in\{1,-1\}$. Then $\sum v_jn_j\equiv-s_1s_2s_3\pmod4$, and

$$

 (R_\alpha n)_j n_j\equiv-l-2s_k s_t\pmod8,\qquad\{j,k,t\}=\{1,2,3\}.

$$

Applying the quadratic character at 8 shows that
$(2/(R_\alpha n)_j)= (2/n_j)\,c_l s_k s_t$ for a sign $c_l$ independent of $j$. In every pair term of $w(R_\alpha n)$ the dependence on $v$ is therefore through $\chi_{-4}(v_j v_k)$ for distinct $j,k$. Changing the sign of $v_j$ permutes the representatives modulo common sign and reverses this contribution. The sum is zero, which is $a_l=0$ for the Gaussian CM curve at these inert primes. This proves (3).

Now take $l\ne q$. On a fixed projective residue line at $q$, the ratio $r(R_\alpha n)/r(n)$ is constant and nonzero modulo $q$: both functionals are linear on the one-dimensional space of nilpotent matrices with that image, and $M(\alpha)$ is invertible there. Its angular contribution disappears after summing $w(R_\alpha n)$ on that fibre. Thus summing (3) against $J(r(n))$ gives the same result as reading $J(r(R_\alpha n))$ on every output of every $\alpha$. Primitive outputs at $l$ have one inverse. For an output $ln_1$, its multiplicity is the number of lines invariant under $M(n_1)$ modulo $l$: it is $1+(-d q^2j^2/l)$ for a nonzero reduction and $l+1$ for a zero reduction. These counts include $l=3,73$. Scaling by $l$ leaves $w$ unchanged; all extra constant $J(l)$ terms vanish by the zero weighted totals at the appropriate smaller shells. This yields

$$

        a_l U_j=U_{lj}+\left(\frac{-d q^2j^2}{l}\right) U_j + l U_{j/l},

$$

with the last term zero when necessary. Convolution (2) cancels the middle symbol in the usual integral recurrence: for $l\nmid j_0$, the series of $U_{l^e j_0}$ has factor $(1-\chi_{-219}(l)T)/(1-a_lT+lT^2)$; the $l$-power part in (2) has factor $(1-\chi_{-219}(l)T)^{-1}$. This argument holds for any $v_q(j_0)$.

### The auxiliary-prime recursion

Fix odd $k_0$ prime to $q$. For the $q$-primitive shell of norm $d k_0^2q^{2t}$, $t\ge1$, put $x_t=U_{q^{t-1}k_0}$. Keep a second sum $y_t$ with $w_{h(C)}(n)$ in place of $w(n)$, where $C$ is the reduction image of $M(n)$ and $h(C)$ is the actual normalized quaternion label of that line at $q$. In particular the kernel and image of a single normalized norm-$q$ representative have the same label, as follows by taking its adjoint; we do not identify the two lines.

For an output $R_\beta n$ to remain primitive, the unique representative with $\ker M(\beta)=C$ must be omitted. For every other representative the quotient $r(R_\beta n)/r(n)$ is again a nonzero function of the input line alone. The angular error vanishes on the entire fibre before the next sum, using the uniform distribution proved above, both for the shifted and the unshifted weights. With $c=c(n)$, the first output weight is $4{\bf1}_{c+h_\beta=0}-1$. Its sum over the allowed representatives is $a_q w(n)-w_{h(C)}(n)$, by (3) and the omitted representative. The second output weight is exactly $w(n)$ since the output image is $\operatorname{im}M(\beta)$ and its label is $h_\beta$. There are $q$ allowed representatives; the Smith inverse counts each output exactly once. Thus

$$

                       x_{t+1}=a_qx_t-y_t,\qquad y_{t+1}=q x_t .                    \tag{4}

$$


The actual entry at the first layer is $y_1=0$ for every such $k_0$. For the preceding unreduced triple $m$ of norm $d k_0^2$, each of the $q+1$ representatives is allowed. After applying the output image label its weight is $w(m)$ for every representative. The rank-one formula at $q$ reads

$$

             r(R_\beta m)=c_\beta W_m(\ker M(\beta))\pmod q ,

$$

where $c_\beta$ is nonzero and independent of $m$; for example factor $M(\beta)M(m)\operatorname{adj}M(\beta)$ into the common nilpotent image matrix times the source determinant. The trace against the fixed $m_0$ is nonzero on this image. In any fixed affine coordinate on the split matrix space, take line generators $(v,1)^t$ and $(1,0)^t$. Write $W_m(v,1)=A(v-u)(v-u^q)$ with $u\notin\mathbf F_q$. The value at infinity is $A\ne0$. Then

$$

     \prod_{C\in\mathbf P^1(\mathbf F_q)}W_m(C)
         =-A^{q+1}(u-u^q)^2=-\operatorname{disc}(W_m)=4d k_0^2\pmod q.

$$

Here $A^{q+1}=A^2$ and the discriminant of $\det(v,M(m)v)$ is $\operatorname{tr}(M(m))^2-4\det M(m)$. Other fixed line generators multiply this product by a scalar independent of $m$. The total angular reading over $\beta$ is consequently independent of $m$; its sum weighted by $w(m)$ is zero by R57.152. This proves the initial assertion. Equation (4) now gives $x_t=a_{q^{t-1}}x_1$, where the usual good-prime coefficients satisfy $a_{q^{j+1}}=a_q a_{q^j}-q a_{q^{j-1}}$.

The divisors in (2) are prime to $q$, so the same recursion gives $c_{q^v k_0}=a_{q^v}c_{k_0}$. The away-from-$q$ recursions give $c_{k_0}=a_{k_0}c_1$. The level-32 form has zero even-index coefficients (the curve has additive reduction at 2), and $c_1=J(B_q)$ with its original normalization. These facts prove (1) at every coefficient.

As a check at $q=157$, take $J(5)=1$ over $\mathbf F_{13}$. The original $B_q=75$ has $J(B_q)=6\ne0$. Independently enumerating the preceding integral ternary shells and every allowed norm-$q$ output gives coefficients $0,1,0,10,12,3$ at $k=3,5,7,13,17,73$, respectively; at $k=25$ it gives $((-2)^2-5)6\pmod{13}$. The actual two first-layer sums divided by two are $(6,0)$ on 15168 triples; on 2381376 primitive second-layer triples they are $(2,6)$, as required by (4).

Together with R57.152 the identity determines the full two series: the complete Lang theta is the explicit old Eisenstein series difference multiplied by its original Lang sum, and the complete radial theta is the fixed cuspidal series in (1). For example at good prime 7 the latter has eigenvalue zero, whereas the ordinary Eisenstein trace has eigenvalue eight. Thus applying a Hecke-equivariant Eisenstein functional to this radial theta cannot recover the coefficient $J(B_q)$ at large study primes. Equation (1) retains that coefficient in its actual first term; it leaves the required comparison with the fixed original Miller reading open.


## Sources and exact computation receipt

The complete physical theta series, its boundary convention, ideal-splitting multiplicities and full old Tunnell vanishing are [R57.152](R57-one-hundred-fifty-second-supplement-the-two-complete-readings-in-one-integral-binary-theta-convolution.md), commit 67251e2b381c6858c90a8c0b8a1047b7a5f8e2a9. Its shell and normalization are R57.151. The Hecke eigenvalue used to identify the scalar in (3) is J. B. Tunnell, [A classical Diophantine problem and modular forms of weight 3/2](https://sites.math.rutgers.edu/~zeilberg/EM22/JT1983.pdf), Inventiones Mathematicae72(1983),323–334, Theorem2. The established R71 Eisenstein obstruction is cited after the new positive identity (1); it is not re-proved as a separate research result.

Root read the full proof, including both congruence classes of odd Hecke primes and the two auxiliary-prime coordinates, then ran [the accompanying script](../scripts/r154-radial-hecke-and-auxiliary-recursion.mjs) at 2026-12-09 02:56:06 UTC. For q=157 and the study coordinate modulo13, it retained the nonzero original value J(75)=6. The six displayed prime-index coefficients, the 25-index recursion, the first 15168 rows and the second 2381376 rows all agreed, with respective coordinate pairs (6,0) and (2,6). The second layer is generated by all allowed representatives from the first layer, using the bijection proved in the text; the script does not claim an independent direct enumeration of that much larger integer sphere. These finite checks verify the marked identities and do not supply infinitely many successful study primes.
