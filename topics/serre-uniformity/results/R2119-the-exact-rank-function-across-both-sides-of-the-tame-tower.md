# Exact rank functions on the two sides of the tame tower

Keep $n=\ell^a\mid p+1$, $\ell\ge5$, the integral source, $K,L_j,B_j,c,\sigma,r$ and the presentation of [the paired class theorem](R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower.md). Put
$$
 C_j=\operatorname{Cl}(L_j)_\ell,\qquad
 m_j=(\ell^j-1)/2,\qquad r_\ell(X)=\dim_{\mathbf F_\ell}X/\ell X.
$$
Superscripts on $C_j$ are the signs for $c$. Identify $C_j^+$ with $\operatorname{Cl}(B_j)_\ell$ by extension.

**Theorem (proved).** For every $0\le j\le a$ there is an exact sequence
$$
 0\longrightarrow \operatorname{Cl}(K)_\ell
    \xrightarrow{\rm extension} C_j^-
    \xrightarrow{\sigma-\sigma^{-1}} C_j^+
    \longrightarrow0 .                                                    \tag{1}
$$
There are $r$ integers $1\le t_i\le m_a+1$, independent of $j$, with
$$
  r_\ell(C_j^+)=\sum_i\min(t_i,m_j),\qquad
  r_\ell(C_j^-)=\sum_i\min(t_i,m_j+1).                                   \tag{2}
$$
Moreover, with $d_j=m_j-m_{j-1}$,
$$
   v_\ell\big(h(B_j)/h(B_{j-1})\big)
                 \ \ge\ \sum_i\min(t_i,d_j)\qquad (1\le j\le a).        \tag{3}
$$
Thus on the plus side any new jump in rank requires retained lengths above the preceding threshold, and the rank excess of the minus side at $j$ counts exactly the lengths above $m_j$.

## Proof

Put $R_j=\mathbf Z_\ell[\langle\sigma\rangle/(\sigma^{\ell^j})]$, using the same letter for the image of the generator. Write $R_j^\pm$ for the two signs of ring inversion and set $Y=\sigma+\sigma^{-1}-2$. For $i\ge1$ let $Q_i$ be the minimal polynomial over $\mathbf Q_\ell$ of $\zeta_{\ell^i}+\zeta_{\ell^i}^{-1}-2$. This is an Eisenstein polynomial of degree $d_i$: its root is $(\zeta_{\ell^i}-1)^2/\zeta_{\ell^i}$, of absolute $\ell$-adic valuation $1/d_i$, and belongs to the degree-$d_i$ real cyclotomic subfield. Put $F_j(Y)=\prod_{i=1}^j Q_i(Y)$ with $F_0=1$. The two integral lattices are
$$
 R_j^+\simeq\mathbf Z_\ell[Y]/(YF_j),\qquad
 R_j^-\simeq(\sigma-\sigma^{-1})\cdot\mathbf Z_\ell[Y]/(F_j).         \tag{4}
$$
The second formula denotes a cyclic module with the indicated generator. Indeed $1$ and $\sigma^h+\sigma^{-h}$ for $1\le h\le m_j$ are a basis of the first lattice and are monic polynomials of degrees $0,\ldots,m_j$ in $Y$. The differences $\sigma^h-\sigma^{-h}$ for $1\le h\le m_j$ are a basis of the second lattice, each the generator times a monic polynomial of degree $h-1$. This follows by the two-term Chebyshev recurrence. The relations in (4) hold on every rational character, proving them integrally by torsion freeness.

In the free presentation of the paired class theorem $c$ is minus inversion. Its square matrix $P$ has entries in $R_a^+$. Choose a single polynomial lift $P(Y)$ over $\mathbf Z_\ell$ using (4). On $C_j^-$ we therefore use the cokernel of this matrix modulo $YF_j$, and on $C_j^+$ its cokernel modulo $F_j$. Multiplication by $\sigma-\sigma^{-1}$ is precisely the surjective reduction between the two presentations. Its kernel inside $C_j^-$ consists of rotation invariants since $\sigma^2$ generates the same group. These are exactly the extended classes from $K$ by [angular descent, (1)](R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes.md), all of minus sign. This proves (1) without a splitting assumption.

Modulo $\ell$ the two defining polynomials become $Y^{m_j+1}$ and $Y^{m_j}$. Take Smith form of $\bar P$ over $\mathbf F_\ell[[Y]]$ and let $t_i$ be the valuations of the diagonal entries truncated at $m_a+1$, with zero entries assigned that endpoint. Each is positive by minimality of $P$. Reduction of the row and column operations modulo the indicated powers of $Y$ proves (2), including the trivial plus group at $j=0$.

Finally the exact increment on the left of (3) is the length over the integers of the local real cyclotomic field at level $j$ of the cokernel of $P$ evaluated at the root of $Q_j$, by the determinant calculation of the paired class theorem. The residue degree is one. Reducing this cokernel modulo $\ell$ gives the same matrix over $\mathbf F_\ell[Y]/(Y^{d_j})$, of cokernel dimension $\sum_i\min(t_i,d_j)$. This proves (3).
