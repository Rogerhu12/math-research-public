# R128 supplement: the second digit of the original common scalar at 233

**Status: an exact finite calibration.** Let $c_{233,2}\in\mathbf Z/233^2\mathbf Z$ denote the original common comparison scalar at this finite precision, in the normalization
$$
 j_{Q,2}(\mathcal B_{\mathrm{Im},Q})
       =c_{233,2}\,\xi_Q\,j_{Q,2}(Z_Q).
 \tag{1}
$$
Then
$$
                    c_{233,2}=40717=1/4\pmod{54289}.                 \tag{2}
$$
It reduces to the already registered $175\bmod233$. This adds one digit at an already successful study prime. It does not supply infinitely many study primes or prove the identity $c_p=1/4$ as $p$ varies.

## Fixed-prime applicability at exactly the required depth

We use the actual finite-depth comparison in [R129](R129-the-entire-split-primary-part-of-the-original-angular-product.md), with the original ordinary quotient and marked points. Its hypotheses at $p=233,m=233^2$ have already been verified in private R390, section “Physical height and applicability at the two study primes”: [immutable source](https://github.com/Rogerhu12/math-research/blob/3311b13a9544f5d1b3c8a0f8aeebfff95ccca2f0/topics/bsd-rank-two-sha-finite/Astra-Sha2-95751727-20261202/results/R390-original-angular-two-digit-comparison.md), blob a717acf0dde78b24ff681118ec39276525a94e06.

That section uses R389's two saturated original Mordell–Weil axes and whole-primary calculation, the rank-zero reference $E_1$, all the fixed old unit indices, the nonanomalous roots $-26,26$, and the actual division prime
$\ell=178502231=8\cdot3\cdot137\cdot233^2-1$.
It checks a primitive marked local row, the two distinct graph eigenspaces, the degree-correcting eigenvalue 8 and the integral finite-flat bound $1<232$. It explicitly verifies the original R118/R129 quotient and period-lift criteria at this finite precision, without an unspecified large-prime exclusion or a denominator of a chosen Hecke eigenvector. Its effective marked tests give uniqueness of the common scalar. Root and the independent reviewer read the complete relevant section against these claims.

Thus (1) is available for the nonsingular auxiliary fibre below. We require only this depth-two statement; no unproved extension of the fixed-233 verification to every higher depth is used. The earlier source's study-side height has valuation one, so its derivative modulo $233^2$ supplied only the scalar modulo 233. A new primitive tame fibre supplies the additional digit here.

## The original auxiliary fibre and point

Put
$$
 p=233,\quad m=54289,\quad Q=8686241=160m+1,\quad i_Q=1839141.
$$
Trial division through $\lfloor\sqrt Q\rfloor$ proves that $Q$ is prime. The checker verifies $i_Q^2=-1\bmod Q$, with $i_Q$ the smaller positive square root, and
$$
 \pi=1705+2404i,\qquad \pi\bmod(Q,i-i_Q)=0,\qquad
 (Q/137)=1.
$$
The original old sign and the elliptic group order are
$$
 \xi_Q=\left(\frac{1705+37\cdot2404}{137}\right)=-1,\qquad
 N=\#E_{137}(\mathbf F_Q)=Q+1-3410=8682832,\quad 233\nmid N.
$$
Retain the exact original points
$$
 P=(-3136/25,77112/125),\quad
 P'=(-38025/289,2151240/4913),\quad T=[i]P',
 \quad c=\frac{1073-840i}{1073+840i}.
$$
The marked generalized-Jacobian coordinate is
$$
 Z_Q=c^N\,\frac{f_{N,P}(T)}{f_{N,P}(-T)},\qquad
 \operatorname{div}(f_{N,P})=N([P]-[O]).
 \tag{3}
$$
Every displayed denominator and every denominator used by the checker is tested before inversion.

## The complete outgoing angular logarithm

The [checker](../scripts/the-second-digit-of-the-original-scalar-at-233.mjs) uses the unchanged original [R108 certificate](../scripts/brandt137-certificate.mjs), immutable blob e3e66d78e0f00218e54be153288b3a7fe2c8f5e2. It reconstructs the same primitive 142-dimensional signed Hamilton vector and verifies that source hash. Only the enumeration of the large auxiliary sphere is reorganized; neither the vector nor any old mark is altered.

Here is the exact multiplicity calculation behind that reorganization. For an integral quaternion $\alpha=a+bi+cj+dij$ of norm $Q$, the first split column at $Q$ is
$$
                  (A,C)=(a+i_Qb,-c+i_Qd).
$$
On a nonaxis line its outgoing angle in R108 is $A/C$, not the inverse. Let $h_\alpha$ be the imaginary component of the original signed value evaluated on $\bar\alpha$. It depends only on the image line, by the original left-unit invariance. Two norm-$Q$ integral quaternions with the same image differ by an integral norm-one right unit: their matrices satisfy $\bar\alpha\beta=0\bmod Q$, so $\alpha^{-1}\beta=\bar\alpha\beta/Q$ is integral of norm one. There are exactly eight such units, $\{\pm1,\pm i,\pm j,\pm ij\}$. Jacobi's four-square formula gives $8(Q+1)$ integral norm-$Q$ quaternions. Hence every projective line has exactly eight representatives. Removing the two axes leaves $8(Q-1)$ representatives.

The four slopes in each $\mu_4$-orbit have the same signed Hamilton value; $j_{Q,2}$ kills $\mu_4$. The original angular exponent is twice that value. Therefore the exact identity is
$$
 16j_{Q,2}(\mathcal B_{\mathrm{Im},Q})
   =\sum_{\substack{a^2+b^2+c^2+d^2=Q\\ A C\ne0}}
      h_\alpha\bigl(j_{Q,2}(A)-j_{Q,2}(C)\bigr)\pmod m.
 \tag{4}
$$
The factor is $8\cdot4/2=16$, and is invertible modulo $m$. This also fixes the outgoing orientation.

The checker stores nonnegative two-square pairs by their norms and expands all signs, counting a zero coordinate once. Its cache for the old signed value is exactly the original dyadic coordinate modulo 4 and the original first column
$(a-37b,c-37d)\bmod137$ of $\bar\alpha$. The same quadratic sign in R108's old-line action is retained. This is a finite rearrangement of (4). The complete nonaxis count is $69489920$, and the signed augmentation is zero.

The primitive generator of $\mathbf F_Q^\times$ found and checked by the code is 3; its order is verified using the prime factors $2,5,233$ of $Q-1$. In its logarithm modulo $m$, (4) gives
$$
 j_3(\mathcal B_{\mathrm{Im},Q})=41288,\qquad
                 \mathcal B_{\mathrm{Im},Q}^{160}=2534126.
 \tag{5}
$$
Only the indicated primary projection of the angular product is needed. No full-field product identity is claimed.

## Two independent marked-coordinate evaluations

Binary Miller addition and doubling computes the ratio in (3). Vertical-line factors cancel at $T,-T$, whose $x$-coordinates agree, and the final accumulated point is checked to be $[N]P=O$. Independently, the complete R113 quartic-slope formula enumerates every slope in $\mathbf F_Q$, with its exact quadratic sign; the two exceptional slopes are restored using the signed tangent leading terms. These evaluations agree:
$$
 \frac{f_{N,P}(T)}{f_{N,P}(-T)}=3138386,\qquad
                       Z_Q=6693937.
$$
They are independent of the quaternion enumeration. Raising to the tame complement gives
$$
 z=Z_Q^{160}=2865268,\qquad z^{54289}=1,\qquad z^{233}\ne1.
$$
Thus this is a primitive coordinate at the full required depth. Exact multiplication in the group of order $54289$ yields
$$
                    2534126=z^{13572}.
$$
Use (1), the sign $\xi_Q=-1$, and the unit logarithm of $Z_Q$. They give
$$
 c_{233,2}=-13572=40717\pmod{54289},\qquad
                       4\cdot40717\equiv1\pmod{54289},
$$
which proves (2).

## Reproducibility and scope

Run the checker with Node, supplying the original R108 certificate as its optional sole file argument. Its default is that certificate in the same scripts directory. The immutable checker blob is a46a082132bac050470ce9ee295130088cbc7c81. It verifies every value above, primality, all old signs, the complete enumeration count and augmentation, the independent quartic and Miller evaluations, exact primary order and the discrete logarithm.

All field products and total signed sums are bounded below $2^{53}$; the packed pair coordinates fit in their specified integer arrays. Thus the Number arithmetic here is exact integer arithmetic. The author executed the full checker natively. Root and the dedicated global reviewer independently executed the same complete arithmetic in V8, changing only Node imports, file input and assertion plumbing, and first verified the original certificate and checker blob hashes. Root's execution took 28565 ms; no native execution by root is claimed for this check. Reproducible raw output is not committed.

This calculation preserves the original points, the old character and the original finite-level common comparison. The source first digit at 233 and all fixed-prime applicability checks retain their prior credit. The result is limited to the displayed precision at this one prime.
