# The dyadic saving in the joint angular defect

Use the two comparison rows, the integer $\mathcal I$ and $n=(p-1)/2$ of [the simultaneous saturation bound](R2119-many-saturated-odd-angles-in-the-two-cm-comparison-rows.md).

**Theorem (proved).** The number of odd $3\le j\le p-2$ with both local and global saturation at the actual integral source is at least
$$
          \left(\tfrac12\log(4\pi^2/\sqrt{D_0})-o(1)\right)p/\log p.
$$
In particular one can take $1.49p/\log p$ for all sufficiently large $p$ in either comparison row.

**Proof.** There is also a uniform contribution at $2$. Write $n=(p-1)/2$, choose a primitive root $g$ modulo $p$, and represent one member of each opposite residue pair by the least positive residues $a_i$ of $g^i$, $0\le i<n$. Then
$$
       p B_{1,\chi}=2\sum_{i=0}^{n-1}a_i\chi(g)^i
                                  -\frac{2p}{1-\chi(g)}.
$$
Thus every $(1-\chi(g)) p B_{1,\chi}$ belongs to $2\mathcal O$ in the character field. Since $\prod_{\chi\ {\rm odd}}(1-\chi(g))=2$ by $X^n+1$, the first product contributes at least $n-1$ to the $2$-valuation. For $\epsilon\nu$ with nontrivial even $\nu$ choose representatives $a$ of opposite residue pairs modulo $pD_0$ by requiring $a\equiv1\bmod D_0$. They reduce to every nonzero residue modulo $p$ once, so their $\nu(a)$ sum to zero. Thus
$$
       B_{1,\epsilon\nu}=\frac{2}{pD_0}\sum_{a\ {\rm chosen}}a\nu(a)
                         =\frac2p\sum_{a\ {\rm chosen}}\frac{a-1}{D_0}\nu(a).
$$
Each term of the second product therefore contributes at least one to the $2$-valuation. Hence $2^{2n-2}$ divides $\mathcal I$.

By (7) and the final estimate of the simultaneous saturation bound,
$$
 \log|\mathcal I/2^{2n-2}|
       \le n\log p+n\log(\sqrt{D_0}/(4\pi^2))+o(p).
$$
The quotient is a nonzero integer with the same $p$-valuation as $\mathcal I$. Each failure among the $n-1$ tests contributes at least one to that valuation. Subtraction gives the assertion.
