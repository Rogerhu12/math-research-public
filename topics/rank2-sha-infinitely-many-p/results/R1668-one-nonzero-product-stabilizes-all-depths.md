# R1668 — One nonzero product stabilizes all depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-nonzero-derivative-stabilizes-the-content-at-all-depths-and-tests-every-initial-conductor.md)。以下保留全部证明正文。

# One nonzero derivative stabilizes the content at all depths and tests every initial conductor

**Proved.** Use [the fixed-depth content formula](../notes/2026-12-10-the-full-derivative-content-at-each-depth-and-the-normalized-length-formula.md) and its notation. There is a **single** $c\in\mathbf Z_{\ge0}\cup\{\infty\}$ such that
$$
                       \nu(M)=\min(M,c)\qquad(M\ge1).                \tag{1}
$$
In fact if a single first-derivative product at any precision is nonzero, $c$ is finite and equals the common valuation at that precision. The possibility of a finite detected minimum later increasing is eliminated. Thus in the original length formula
$$
             v_p(\gamma_p)=c+\sum_{i=1}^k a_i ,
$$
the term $c$ is infinite exactly if **every** product is zero at **every** precision. A single nonzero product, at a depth and size depending on $p$, makes the converse $\gamma_p=0\Rightarrow\Sha(E/\mathbf Q)[p^\infty]\text{ infinite}$ valid at this $p$.

## Changing the required depth after division

Suppose $\nu(M)<M$. Divide the whole system at precision $M$ by the common block $\nu(M)$ and reduce to the residual system. On the set of primes deep to $M$ there is a nonzero tuple of size $d-1$ by the normalized formula. Given any $B\ge M$ we may replace the members one at a time by primes deep to $B$. Indeed at each replacement we need only detect the present positive class, the negative line on removing the chosen prime, and the old negative point. These are residual $V$-classes over $F$, including the new classes obtained **after division**. Their nonzero evaluations can be arranged with the stronger depth condition by the same central scalar and independent translation argument. The replacement proof uses only comparisons in the divided residual system at the original fixed precision $M$.

At the resulting tuple, the **undivided** class at precision $M$ has exact valuation $\nu(M)$, as witnessed already at precision $\nu(M)+1$. The actual class of the same tuple at precision $B$ reduces to it, so $\nu(B)\le\nu(M)$. The reverse inequality follows from compatibility. This proves (1), taking the first $M$ with $\nu(M)<M$ if one exists, since the preceding depth gives $\nu(M)\ge M-1$. In particular an extra uniform bound beyond a single detected product, suggested as a potential difficulty in the fixed-depth note, is unnecessary.

## Every positive direction, and a fixed prime

For $M>c$ the divided residual terminal tuples with primes deep to $M$ realize **every line** of the original $S$, even after excluding any finite set of primes. To avoid the excluded primes replace them first, as above. Given a target line $X_0$, suppose the current nonzero line is $X\ne X_0$. Replace a prime not yet assigned a new row. Prescribe the new positive row in $X_0^\perp\subset S^\vee$ nonzero on $X$ and independent of the earlier assigned rows. This avoids at most two proper subspaces of the hyperplane until $d-1$ rows have been assigned. The required negative detections are independent; they still only require avoiding proper hyperplanes. The new tuple remains nonzero. Stop if its line is $X_0$. Otherwise after $d-1$ replacements the joint kernel is $X_0$, so it must then have been attained. This proof uses strictness of every nonzero tuple of that size in the **divided** system.

Fix any eligible prime $i$ deep to $M$ with nonzero original finite row $L_i$. Exclude it from the preceding choices and take a terminal line on which $L_i$ is nonzero. Adding $i$ gives a nonzero divided residual derivative by the local comparison. Thus the minimum valuation, even restricted to tuples containing $i$, equals $c$ and is attained by size $d$ or less. This argument does not require replacing a prime by the preassigned $i$ with both evaluations already specified.

At $M=1$ the newly assigned primes may all be taken to satisfy $p\parallel\ell+1$ and the splitting at the fixed bad and study places as in the flag, by the same auxiliary radical and cyclotomic prescription (make these choices also when first clearing an arbitrary initial tuple). Thus for **each** retained initial conductor $i$, the [single-ring identity](../notes/2026-12-10-an-exact-content-identity-for-all-the-mixed-derivatives-of-one-initial-heegner-trace.md) gives
$$
 \begin{aligned}
    c=0
      &\quad\Longleftrightarrow\quad \rho_i=0\\
      &\quad\Longleftrightarrow\quad
           2 b_i=\operatorname{length}_{\mathcal O}\Sha(H_i/F)[p^\infty].
 \end{aligned}
$$
Indeed if $c=0$ the tuple just constructed has a nonzero ordinary residual product containing $i$; its restriction is the cyclic Kummer class of the corresponding integral mixed derivative in the fixed old lattice, hence $\rho_i=0$. Conversely a single $\rho_i=0$ gives a nonzero ordinary residual product. Equality at **one** initial conductor therefore gives it at every retained one. This proves no equality of the positive values of $\rho_i$ with $c$, since the uniformizers and the allowed depths are different.
