# An exact ternary representation test for three elliptic factors with the original marking

**Theorem (proved).** Keep the notation of the [ordinary product test](R2119-an-inert-cm-test-for-every-ordinary-product-reduction-of-the-actual-quartics.md), including $n=2p$, $r\ge5$, $q\nmid2p$ of good ordinary reduction, and $\Delta$ the discriminant of $\mathcal O=\operatorname{End}(\widetilde E)$ over the algebraic closure. Suppose Frobenius is a three-cycle on the nonzero points of $\widetilde E[2]$. For $|\Delta|\ge n$, the reduction of the indicated principal polarization is geometrically a product of **three** polarized elliptic curves if and only if both tests hold.

1. The algebra $\mathcal O/p\mathcal O$ on $\widetilde E[p]$ equals the actual marked Cartan algebra $\mathbf F_p[u]$.
2. For primitive integral two-dimensional columns $w_i$ and positive pairwise coprime **odd** integers $d_i$ one has
$$
       M=\sum_{i=1}^3 d_i w_i w_i^t,\qquad
       m_1=\det(w_2,w_3),\quad m_2=\det(w_3,w_1),\quad m_3=\det(w_1,w_2),
$$
$$
       m_1m_2m_3\ne0,\qquad D=d_1d_2d_3=|\Delta|\,a^2
                                     \quad(a\in\mathbf Z_{>0}).       \tag{1}
$$

The reverse implication needs no lower bound on $|\Delta|$. In the indicated range a triple product forces
$$
                       |\Delta|\le\frac12(2p/3)^{3/2}.              \tag{2}
$$
The independent-row alternative in the ordinary product test can also be sharpened to $|\Delta|<2p$ without the three-cycle assumption.

## 1. Determinant bound on one row

Write $E_0=\widetilde E$ and use the graph column $\mathbf k$, the actual map $U$, and the three-coordinate quotient $\pi$ from the ordinary product test. For a polarized elliptic projection composed with $\pi$ let $f_1,f_2,h$ be its three elliptic maps. Write $S$ for the binary degree Gram matrix and $l=\deg h$. We have
$$
             \operatorname{tr}(M^{-1}S)=1-l/n,\qquad 0<l<n.
$$
If $f_1,f_2$ are rationally independent, $f_1^* f_2$ is nonscalar and its order has absolute discriminant $4\det S$. This follows from norm $\deg f_1\deg f_2$ and trace $2(f_1,f_2)$. The arithmetic-geometric mean on $M^{-1/2}S M^{-1/2}$ gives
$$
                   |\Delta|\le4\det S\le n(1-l/n)^2<n .            \tag{3}
$$
This proves the claimed sharpening.

## 2. Necessity and parity

For a triple product and $|\Delta|\ge n$ write the three rows as
$$
                  (w_{i1}g_i,w_{i2}g_i,h_i): E_0^3\to D_i ,
$$
where each $D_i$ is an elliptic factor, $g_i:E_0\to D_i$ is an isogeny of degree $d_i$ and $w_i$ is primitive. This is possible by (3) and the strict inequalities for $l$. The pullback polarization has matrix $\operatorname{diag}(M,n)$, hence
$$
        M=\sum_i d_i w_iw_i^t,\qquad \sum_i w_i g_i^* h_i=0,\qquad
                      n=\sum_i d_j d_k m_i^2 ,                     \tag{4}
$$
with $(i,j,k)$ cyclic in the last sum, by Cauchy–Binet. The $m_i$ are relatively prime as a set because $n$ is squarefree. They generate the integral relation on the columns $w_i$. Thus $g_i^*h_i=m_i\alpha$ with one $\alpha\in\mathcal O$ by Bézout. None of the $m_i$ vanish since both maps are isogenies. Putting $L_i=w_i^t\operatorname{adj}(M)w_i$, one has
$$
         \deg h_i=n-d_i L_i=d_jd_k m_i^2,\qquad d_i<n/r<p .        \tag{5}
$$
The middle identity follows by expanding $L_i=\sum_{j\ne i}d_j\det(w_i,w_j)^2$. Therefore $\operatorname{Norm}\alpha=D$, and the dependent-row proof of the ordinary product test gives $\operatorname{Tr}\alpha=0$. That test also gives the first condition in the theorem, and $q$ splits in the Cartan sign field.

In this split situation the map $\pi$ is defined over $\mathbf F_q$ after identifying the original twist factor with $E_0$. Every geometric endomorphism of the quotient is rational over $\mathbf F_q$: in the rational endomorphism algebra of the cube Frobenius is central by ordinarity, and one transports this equality by the isogeny. In particular all three polarized projections, understood as idempotents with the indicated images, are rational. So the maps $g_i$ are defined over $\mathbf F_q$ by Bézout. If $d_i$ were even, its kernel on two-torsion would be nonzero and stable. The three-cycle would force the entire $E_0[2]$ into the kernel, hence $4\mid d_i$. This is impossible in (4): two such indices make the sum divisible by four, and with just one the sum modulo four is an odd number times a square, never $2$. Thus all are odd. A prime dividing two $d_i$ would divide $n$, hence be $p$, contrary to (5).

The characteristic polynomial of Frobenius is irreducible modulo two, so $\mathcal O/2\mathcal O=\mathbf F_4$, in particular $\Delta$ is odd. Trace-zero elements of an order of odd discriminant are exactly $\mathbf Z\sqrt{\Delta}$, giving (1). By (4) the number of odd minors is even. All three even is impossible, so exactly one is even. Hence
$$
              n^3\ge27 D^2 (m_1m_2m_3)^2\ge108 D^2 ,
$$
which proves (2).

## 3. Reverse construction at both primes of the graph

Assume the two tests. The identities (4) for determinants and (5) for the positive integers $d_jd_k m_i^2$ follow from the matrix identity, without using any elliptic projections. In particular $p\nmid D$. Take $\alpha=a\sqrt{\Delta}\in\mathcal O$, up to a common sign. Its norm is $D$ and trace zero. Split the kernel of $\alpha$ into its three parts of orders $d_i$, using pairwise coprimality, as finite group schemes (this also works in characteristic dividing $D$). Let $g_i:E_0\to D_i$ be quotient by that part. Then $\alpha=b_i g_i$ for some isogeny $b_i$. Since $\alpha^*=-\alpha$, we may take $h_i=-m_i b_i^*$ to get
$$
                  g_i^*h_i=m_i\alpha,\qquad \deg h_i=d_jd_k m_i^2.
$$
The three rows of §2 now give a homomorphism to the product of the $D_i$ whose product polarization pulls back to $\operatorname{diag}(M,n)$. Indeed the off-diagonal column vanishes by $\sum m_i w_i=0$ and the final entry is (4).

It remains to check that this map kills the **given** graph, since equal degrees alone would not suffice. In reduced coordinates
$$
               \operatorname{adj}(M)\equiv A_0\mathbf k\mathbf k^t\bmod n ,
$$
where $A_0$ is the first diagonal entry in the original coordinates of (2) of the exact spectrum. This identity follows in those coordinates and transforms by inverse congruence under the binary change of basis. Here $A_0\equiv1\bmod2$ and $A_0\delta\equiv1\bmod p$, with $u^2=\delta I$. As $g_i^*$ is invertible on $n$-torsion, the required conditions are
$$
             d_i(w_i^t\mathbf k)I+m_i\alpha U=0
                            \quad\text{on } E_0[n]\text{ for all }i .       \tag{6}
$$
At two $\alpha$ reduces to one, since it has trace zero and odd norm in $\mathbf F_4$. From $d_jd_k m_i^2=n-d_i L_i$ and the adjugate identity one has $m_i\equiv w_i^t\mathbf k\bmod2$. This proves (6) there since $U_2=I$.

Modulo $p$ the columns $w_i$ span dimension two since the minors have gcd one. The coefficients $d_i w_i^t\mathbf k$ form a relation because $M\mathbf k=0\bmod p$. Write them as $\mu m_i$ with one scalar $\mu$. Multiplying (5) by $d_i$ gives
$$
              D m_i^2\equiv -A_0 \mu^2 m_i^2\bmod p,
                    \qquad \mu^2=-\delta D\bmod p .
$$
By the marked-algebra hypothesis $\alpha$ modulo $p$ lies on the trace-zero line generated by $u$. Therefore $\alpha u$ is scalar with square $-\delta D$. Choose the common sign of $\alpha$ so this scalar is $-\mu$, changing all $h_i$ together. This proves (6) at $p$ as well. The constructed map has degree $n^2$ by its pullback polarization, and the graph has order $n^2$. Thus it descends to an isomorphism of the actual polarized quotient with the product. This proves sufficiency and the theorem.
