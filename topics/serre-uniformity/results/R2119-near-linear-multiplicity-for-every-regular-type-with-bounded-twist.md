# Almost linear multiplicity for exact types and bounded twists, with a uniform growing-twist bound

**Theorem (proved).** Let $n=MR$, the regular principal pairs at $M$, depth-zero cuspidal types at $R$ (including the sign if $2\mid R$), and primitive quadratic twist $\omega$ of conductor $D$ be as in [the near-quadratic first moment](R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level.md). Thus $n$ is squarefree, $M$ odd, $(n,D)\mid 2$ and the twisted root number is positive. There are absolute $c>0,C>1$ such that for all sufficiently large $n$ and
$$
                 D\le c n^2/(C^{\omega_0(n)}\log^4(2n)),
$$
where $\omega_0$ counts prime divisors, the number of distinct complex normalized weight-two newforms $g$ of exact level $n^2$, trivial character and **all** the prescribed types with $L(g\otimes\omega,1)\ne0$ is
$$
                  \gg_\epsilon\max(1,n^{1-\epsilon}/D).
$$
Both sets of primes can vary, including the cases $R=1$ and $M=1$. This is a bound on individual systems before taking any additional coefficient conjugates.

## 1. Vector norms

Use the space in [the prescribed-type theorem, §1](R2119-rank-zero-with-any-prescribed-regular-types-at-squarefree-level.md) and the near-quadratic first moment. Write $\alpha$ for a product of one member of each principal pair, $\pi$ for the product of the prescribed finite projective cuspidal types. On $\Gamma_0(M)$ take vector cusp forms of weight two and representation $\alpha^{-2}(d)\pi(\gamma\bmod R)$, with unit frequency vectors $v_j$ chosen so $v=\sum_j v_j$ is fixed by the full split diagonal. Then $\|v\|^2=\dim\pi=\varphi(R)$ and, with $e(x)=\exp(2\pi i x)$,
$$
    F(z)=\sum_{(m,R)=1} a_m e(mz/R)v_{m\bmod R},
    \qquad h_F(z)=\langle F(Rz),v\rangle.
$$
The contraction, linear in the first slot, is injective by the expansion. Its image is spanned by normalized scalar newforms $h$ of level $MR^2$, character $\alpha^{-2}$ and the prescribed cuspidal types, with $g=h\otimes\alpha$ giving the required systems. Indeed the forward inclusion, including the determinant-twist issue, is exactly §1 cited above. Conversely the principal-congruence invariants at $R$ of each such newform supply the finite types, and evaluation of the intertwiner at the split-diagonal fixed vector gives the scaled newvector. Equivalently take all translates of this scaled scalar vector at the finite factors, identify the packet with the prescribed projective representation and take its coordinate functions, using the invariant pairing. The representation is self-dual there and the split-diagonal line is unique, so the contraction recovers the original scalar up to a nonzero constant. Twisting by $\alpha$ is injective on systems by twisting back as representations.

Write $F_h$ for the lift with $a_1=1$. Use unnormalized Petersson measure throughout. For $\Gamma'=\Gamma_0(M)\cap\Gamma_{\rm diag}(R)$, where the second group is diagonal modulo $R$, one has
$$
         [\Gamma_0(M):\Gamma']\langle F_1,F_2\rangle
                    =R^2\langle h_{F_1},h_{F_2}\rangle_{MR^2}.       \tag{1}
$$
Indeed conjugation by $\operatorname{diag}(1,R)$ takes $\Gamma'$ to $\Gamma_0(MR^2)$, with weight-two slash taking $h(z)$ to $R^{-1}h(z/R)$. The integral of the contraction on $\Gamma'$ uses the average of the operators $\pi(\gamma)vv^*\pi(\gamma)^{-1}$ over cosets, up to replacing $\gamma$ by its inverse with the corresponding side of the cosets. The extra character has modulus one. The reduction of $\Gamma_0(M)$ surjects onto the special linear group modulo $R$ by CRT. Its projective image times the full split diagonal is the full projective product. Since $v$ is fixed by that diagonal, the average equals the full-group average, hence is the identity by Schur's lemma and trace.

Consequently the lifts are mutually orthogonal, even in case of reducible special-linear restriction. The index is $\prod_{s\mid R}s(s+1)=R^{2+o(1)}$, and
$$
                         \|F_h\|^2\gg_\epsilon MR^2 n^{-\epsilon}.   \tag{2}
$$
Here the normalized weight-two scalar newform bound $\|h\|^2_{N}\gg_\delta N^{1-\delta}$ at $N=MR^2$ follows from J. Hoffstein and P. Lockhart, [*Coefficients of Maass forms and the Siegel zero* (1994), Corollary 0.3 and the holomorphic-weight remark on p. 164](https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf#page=5). The character is allowed, their measure is divided by the volume (p. 161), and returning to the unnormalized integral multiplies the squared norm by the volume $\gg N$. The weight is fixed and ineffective constants suffice.

## 2. A strip for a variable level

Put $Q=nD$ when the conductors are coprime and $Q=nD/2$ otherwise. The central functional on this space is
$$
 \mathscr L(F)=2\sum_{(m,n)=1}a_m\alpha(m)\omega(m)m^{-1}
                                         \exp(-2\pi m/Q).
$$
This follows on the basis by §3 of the near-quadratic first moment. Take $y_0=c/(MD)$ with a sufficiently small absolute $c$. The covering multiplicity of the width-one strip at this height on $\Gamma_0(M)\backslash\mathfrak H$ is $O(1+D)$, absolutely. In fact for any $z=x+iy$, possible translates, modulo integer translations and sign, are indexed by primitive lower rows $(c_0,d_0)$ with $M\mid c_0$ and $|c_0z+d_0|^2\le y/y_0$. These give vectors in the disk of radius $y_0^{-1/2}$ of the real plane through $(c_0,d_0)\mapsto ((c_0x+d_0)/\sqrt y,c_0\sqrt y)$, in a lattice of covolume $M$. A disk of radius $T$ in a planar lattice of covolume $M$ has $O(1+T^2/M)$ primitive vectors: if it meets only one direction there are at most two; otherwise a shortest-vector basis with transversal spacing $M/\ell$, $\ell$ the shortest length, gives $O((1+T\ell/M)(1+T/\ell))=O(1+T^2/M)$ in the two-direction case. Integer primitivity implies primitivity in this lattice. This proves the multiplicity bound.

Integrate $\|F(z)\|^2\,dx\,dy$ on $0\le x<1$, $y\ge y_0$. Frequencies with different labels are orthogonal as vectors. Equal labels have integral frequency differences, so Parseval and this covering bound give
$$
        \frac R{4\pi}\sum_{(m,R)=1}|a_m|^2m^{-1}e^{-4\pi m y_0/R}
                                  \ll D\|F\|^2 .
$$
Since $y_0/R\le 1/(2Q)$, Cauchy–Schwarz yields
$$
      \sum_h\frac{|L(g\otimes\omega,1)|^2}{\|F_h\|^2}
                =\|\mathscr L\|^2\ll D\log(2Q)/R.                    \tag{3}
$$

## 3. Multiplicity

The vector Poincaré series $P$ used in the first moment has seed $e(z/R)v_1$. Unfolding gives $\langle F,P\rangle=Ra_1(F)/(4\pi)$, first with the usual auxiliary height power and then at its limit, since the unfolded integral for this coefficient converges there. The diagonal dominance in the near-quadratic first moment gives $|\mathscr L(P)|\gg1$ uniformly on decreasing $c$ if necessary. Expansion on the orthogonal basis thus gives
$$
 \left|\sum_h\frac{L(g\otimes\omega,1)}{\|F_h\|^2}\right|\gg R^{-1}.
$$
By (3) the sum of $\|F_h\|^{-2}$ over nonvanishing terms is $\gg 1/(RD\log(2Q))$. Apply (2) with a smaller exponent and use $MR=n$ to get the claimed lower bound. At least one term is nonzero by the first moment itself. $\square$
