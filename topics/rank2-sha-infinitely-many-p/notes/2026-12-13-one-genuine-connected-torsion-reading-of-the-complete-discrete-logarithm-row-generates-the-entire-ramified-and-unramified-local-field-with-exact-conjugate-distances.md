# One genuine connected torsion reading of the complete discrete logarithm row generates the entire ramified and unramified local field with exact conjugate distances

Take a sufficiently large ordinary study prime $p$, $n\ge1$, $m=p^n$, and a conductor $q$ from the [integral sixth-jet theorem](2026-12-13-one-split-conductor-gives-integral-normal-sixth-jets-at-arbitrarily-many-ordinary-study-primes-and-the-exact-valuation-of-the-genuine-angular-translation.md). Choose one split study place, a generator $\pi$ of its ideal, and a primitive connected point $T$ of order $\pi^b$ for $b\ge1$. Normalize $v(p)=1$ and put $e=\varphi(p^b)$. Denote the degree-$m$ unramified angular field by $L$ and the connected Lubin–Tate torsion field by $D_b$. The residue degree of $L$ is $m$, and $D_b$ is totally ramified of degree $e$. The six geometric units act on $D_b$ and $e>6$.

Use the actual doubly primitive labels $S_{a,d}$ at $q$ and the surjection $l:\mathbf F_q^\times\to\mathbf Z/m$. For $j$ represented in $\{0,\ldots,m-1\}$ define
$$
 B_j(Z)=\sum_{l(a/d)=j}G(Z+S_{a,d}),\quad
 F(Z)=\sum_{j=0}^{m-1}j B_j(Z),\quad \alpha=F(T).
$$
Thus $\alpha$ is a complete integer-weighted angular sum at primitive mixed $\pi^bq$-torsion on the original curve. Then
$$
             K_{\mathfrak p}(\alpha)=L D_b^{\mu_6}.                    \tag{1}
$$
The value $F(O)$ need not be adjoined. The full unramified degree in (1) persists for arbitrarily large $n$ although the reduction of the coefficient row $j\mapsto j$ only depends on $j\bmod p$. In addition
$$
 v(\alpha)=
    \begin{cases}0&F(O)\text{ a unit},\\6/e&F(O)\text{ a nonunit},\end{cases}
 \qquad
 \mathcal O_L[\alpha]=\mathcal O_{L D_b^{\mu_6}}.                     \tag{2}
$$
The primitive trace at $b=1$ recovers the complete original row at $O$ by an invertible integral operator, as described below.

## The genuine conjugate distances

Parametrize a conjugate by $(k,h)$, where the Frobenius power shifts the angular labels by $k\bmod m$, and $h\in (\mathbf Z/p^b)^\times/\mu_6$ acts on $T$. A generator shift exists since Frobenius has full order in the angular field. In the following list all distances are $v((k,h)\alpha-\alpha)$. In formulas involving $v_p(k)$ choose any lift when $k\ne0\bmod m$.

* For $h=1$ and $k\ne0$ the distance is $v_p(k)+6/e$.
* If the residue of $h$ modulo $p$ is outside $\mu_6$, the distance is $6/e$ for every $k$.
* If $h$ is nontrivial and has representative $h\equiv1\bmod p^s$, $s=v_p(h-1)\in[1,b-1]$, the distance is $6/e$ for $p\nmid k$ and $(p^s+5)/e$ for $p\mid k$, including $k=0$.

To prove this, put $F_{\bf1}(Z)=\sum_j B_j(Z)$. The old distribution and the original equality $G(O)=0$ give $F_{\bf1}(O)=0$, by inclusion-exclusion on the axes. The integral sixth-jet theorem gives
$$
  F(Z)=F(O)+C t^6+O(t^{12}),\quad
  F_{\bf1}(Z)=C_1t^6+O(t^{12}),\qquad C,C_1\in\mathcal O_L^\times,   \tag{3}
$$
where $t=-x/y$, the coefficients in both remainders are integral and only powers of $t^6$ occur. A primitive connected point has $v(t(T))=1/e$. Thus $F(T)-F(O)$ has valuation $6/e$. It belongs to $L D_b^{\mu_6}$ by the unit invariance of the angular labels and of $G$, and is a uniformizer there. A uniformizer generates the ring of integers in this totally ramified extension over $L$, by the Eisenstein polynomial or the distinct residue classes of the valuations of its powers. This proves (2).

For a pure angular shift, subtract the two integer rows. Up to an overall sign the difference is $k$ times the constant row minus $m$ times an indicator of a cyclic interval of labels. Every interval value is integral at $T$. The first term has valuation $v_p(k)+6/e<n$ for any nonzero shift, proving the first distance. At $O$ the first term is zero, so **every** angular displacement of $F(O)$ belongs to $p^n\mathcal O_L$.

For a pure wild $h$ as in the third case, formal subtraction gives
$$
 v(t([h]T)-t(T))=v(t([h-1]T))=p^s/e.
$$
Indeed formal subtraction differs from ordinary parameter subtraction by an integral unit. Since $p^s/e>1/e$, the linear term of $t([h]T)^6-t(T)^6$ has strictly smaller valuation than the remaining terms and gives $(p^s+5)/e$. The higher differences in (3) have larger valuation, by factoring a difference of two powers. This number is strictly between $6/e$ and $1$ for all the indicated $s$ at sufficiently large $p$. The ultrametric inequality with the pure angular displacement proves the third case, with invariance of valuation under every conjugate.

For the remaining tame case write $\sigma$ for the shift by $k$. A cancellation at valuation $6/e$ would require $\bar C=\bar h^6\sigma\bar C$ in the residue field, since the angular displacement of $F(O)$ is divisible by $p^n$ and $t([h]T)/t(T)$ reduces to $\bar h$. The residue automorphism $\sigma$ has $p$-power order while $\bar h^6\in\mathbf F_p^\times$. Iteration forces $\bar h^6=1$, contrary to the case assumption. Thus every nonidentity conjugate differs from $\alpha$ as claimed, proving (1).

## Trace back to the original unshifted row

Take the full vector $\mathbf B(Z)=(B_j(Z))_j$. Multiplication of the $q$-labels by $\pi$ shifts their ratios by one fixed angular translation, giving an invertible permutation operator $R$ on the row indexing. Choose its orientation so the connected distribution has the form
$$
     \sum_{V\in A[\pi]}\mathbf B(Z+V)=
                           \psi((\pi))R\mathbf B([\pi]Z).
$$
This is exactly the old completed-zeta distribution, with $\pi/t(\pi)=\psi((\pi))$. When $Z=O$ all angular translates are Galois translates over the study base, so $R$ also acts on the integer row reading $F(O)$ by the corresponding field automorphism of $L$. Write $a=\psi((\pi))$ with $v(a)=1$. Removing the parent layer gives the identity on the genuine primitive orbit
$$
 6\operatorname{Tr}_{L D_b^{\mu_6}/L}F(T)
          =a^{b-1}R^{b-1}(aR-1)F(O).                                 \tag{4}
$$
Indeed the full trace from $L D_b$ enumerates all primitive connected points, each element of the $\mu_6$-orbit giving the same value. The inclusion-exclusion expression for this orbit is $(aR)^b-(aR)^{b-1}$. At $b=1$ equation (4) recovers $F(O)$ by the operator $-6\sum_{j\ge0}a^jR^j$ applied to the trace. It is integral and invertible. The same formula applies to every integral angular row. Formulas (1)–(4) hold regardless of the unshifted value. In particular a nonzero primitive mixed reading with the full field in (1) is compatible with zero primitive trace, so the infinitude of finite usual primary groups is still open.
