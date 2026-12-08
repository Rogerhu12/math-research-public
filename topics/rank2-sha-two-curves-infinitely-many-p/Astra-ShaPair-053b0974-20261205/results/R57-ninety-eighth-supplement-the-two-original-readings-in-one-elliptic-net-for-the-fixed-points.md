# The two original finite-field readings in an elliptic net for the same fixed points

Take $E:y^2=x^3-219^2x$, $P=(-144,1980)$ and $Q=(507,10296)$. Write $\gamma=1+i$, with $[i](x,y)=(-x,iy)$. For variable elliptic points $U,V$ use the four inputs
$$
                  S(U,V)=(U,iU,V,iV)
$$
of the normalized elliptic net $\Psi$ of Stange. We use Definition 3.1, Lemma 3.5, Proposition 4.3 and Theorem 4.6 of [Elliptic nets and elliptic curves](https://arxiv.org/pdf/0710.1316). Write $W_S(v)=\Psi_v(S)$, with integer row indices. In particular $\Psi_{e_i}=\Psi_{e_i+e_j}=1$ for $i\ne j$. We use the same model and normalization at both evaluations.

Let $q$ be an original good auxiliary prime on the subray $q=5\bmod8$. Use the original four colours and the normalized representatives $\beta=a+bi+cj+ek$ of the $q+1$ norm-$q$ ideals, with $a=1\bmod4$ and $b,c,e$ even. Their old label is $h(\beta)=(b/2,c/2,e/2)\bmod(2,\langle(1,1,1)\rangle)$ in the order $0,i,j,k$. For each of the 48 quaternions $J=A_1i+Bj+Ck$ in the prescribed orientation $A_1>0$ put $e_{J,h}=4\mathbf1_{c(J)=h}-1$. Define
$$
 k_0=0,\quad k_i=-1920,\quad k_j=3840,\quad k_k=-1920,\qquad
 K_q=\sum_\beta k_{h(\beta)}(a^2-b^2+c^2-e^2).                         \tag{1}
$$
Our square matrix for $\beta$ has rows $(a+bi,-c-ei)$ and $(c-ei,a-bi)$. If a Gaussian row has entries $u+vi,w+xi$, its integer row means $(u,v,w,x)$. Denote the two integer rows of $\gamma J\beta$ by $v_{\beta J},v'_{\beta J}$. Put $z=(U,V)$ and $t=y/x$. Keep the actual determinant
$$
       d_{\beta J}(z)=
       t((\beta z)_1)t((J\beta z)_2)-t((\beta z)_2)t((J\beta z)_1).
$$

The whole original four-colour function on the marked square is
$$
 H_q(z)=(4x(U)x(V))^{K_q}
        \prod_{\beta,J}
         \left(d_{\beta J}(z)\,W_{S(U,V)}(v_{\beta J})
                                 W_{S(U,V)}(v'_{\beta J})\right)^{e_{J,h(\beta)}} .
                                                                          \tag{2}
$$
Here $H_q(z)=\prod_\beta G_{h(\beta)}(\beta\rho(z))$ uses the rigidified unsquared Hurwitz sections. Equation (2) is an identity of rational functions. On the physical curve $219s^2=3(r^2-1)(2r^2+1)(r^2+2)$ substitute its two actual elliptic maps for $U,V$. The leading value of the complete expression at either Weierstrass point $r^2=-2$ after reduction is $\mathcal B_q$, of order zero. At $(r,s)=(13/5,396/125)$ the two inputs are $P,Q$ and $4x(P)x(Q)=-292032$. At any collision one takes the order and leading coefficient of the complete rational expression along this curve. The definitions of the curve and the two markings are those of the original theta-pencil construction.

## The theta factors before the change of variables

On the square the old bundle is $\mathcal O(D_E)\boxtimes\mathcal O(D_E)$ with $D_E=[O]+[(0,0)]=[\gamma]^*[O]$. Let $\sigma$ denote the Weierstrass sigma function of the square period lattice with its model differential. In analytic coordinates $(u,v)$ take $\Theta_H=\sigma(\gamma u)\sigma(\gamma v)$ for this product divisor. The original two sections are represented by $t(U)\Theta_H,t(V)\Theta_H$. Pulling back the old determinant by $\beta$ gives $d_{\beta J}\Theta_H(\beta z)\Theta_H(J\beta z)$. For fixed $\beta$, the factor $\Theta_H(\beta z)$ disappears in the colour product.

Here the characteristic of the theta bundle introduces no $J$-dependent constant. On a square lattice $\sigma(iu)=i\sigma(u)$, the quasi-period map satisfies $\eta(\omega)=c\bar\omega$ for one constant $c$, and the sign of $\sigma$ at translation by $\gamma\omega$ is $(-1)^{a+b}$ if $\omega/\Omega=a+bi$. These follow from the sigma transformation law, its normalization at zero, and invariance of the lattice under $i$. A Gaussian integral matrix $M$ with $M^\dagger M=nI$ multiplies the Hermitian exponential in the product multiplier by $n$. The sign is also raised to $n$: modulo $1+i$ the sum of the two coordinates is the sum of their squares, so the norm identity gives exactly that parity. The identity of the analytic frames at the origin is the rigidified comparison. Any choice of a common identity frame in the pullback from the old surface contributes the same scalar for each $J$ of this fixed norm and disappears. Thus it suffices to express the remaining product of the $\Theta_H(J\beta z)$ in standard net coordinates.

## The full colour cancellation

For a row $(m_1,\ldots,m_4)$ and analytic inputs $z_l$, Definition 3.1 is
$$
 \sigma\left(\sum m_l z_l\right)=
 \Psi_m\,\prod_l\sigma(z_l)^{\,2m_l^2-\sum_jm_lm_j}
            \prod_{l<j}\sigma(z_l+z_j)^{m_lm_j}.                         \tag{3}
$$
First use inputs $\gamma S=(\gamma U,i\gamma U,\gamma V,i\gamma V)$ and the two integer rows of $J\beta$. Their two numerators give exactly $\Theta_H(J\beta z)$. All normalization exponents of their weighted product are determined by the sum of their row Gram matrices.

For clarity, the original finite colour test gives the following three ordered absolute triples $(A_1,|B|,|C|)$ in each colour. Each listed triple contributes all four sign choices of $B,C$.
$$
\begin{array}{c|ccc}
 0&(5,13,5)&(5,5,13)&(13,5,5)\\
 i&(11,7,7)&(13,7,1)&(13,1,7)\\
 j&(1,13,7)&(7,13,1)&(7,11,7)\\
 k&(1,7,13)&(7,7,11)&(7,1,13).
\end{array}
$$
This table is obtained by substituting the 48 triples into the original test (1) of [the four-colour computation](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md), whose finite code has the same four ordered labels. Thus every mixed moment $A_1B,A_1C,BC$ sums to zero in each colour. The weighted moments of $(A_1^2,B^2,C^2)$ for $h=0$ are zero; for $h=i,j,k$ they are respectively $(3840,-1920,-1920),(-1920,3840,-1920),(-1920,-1920,3840)$. The rows of $J$ are $(0,A_1,-B,-C)$ and $(B,-C,0,-A_1)$. Consequently their weighted Gram sum is exactly $k_h D$, where $D=\operatorname{diag}(1,-1,1,-1)$.

Right multiplication of these rows by the integer matrix with rows
$$
       (a,b,-c,-e),\quad(-b,a,e,-c),\quad
       (c,-e,a,-b),\quad(e,c,b,a)
$$
gives the rows of $J\beta$. In the transformed Gram matrix the off-diagonal entries are sums of products of two different coordinates among $a,b,c,e$. Independent changes of the signs of $b,c,e$ preserve the chosen generator conditions and its colour. These entries therefore sum to zero over all the actual generators. The diagonal is $(a^2-b^2+c^2-e^2)D$ times $k_h$. The full weighted Gram matrix in (3) is $K_qD$. In particular every two-input exponent in (3) vanishes. For the single-input terms the remaining ratio is $i^{-2K_q}=1$, since $\sigma(iu)=i\sigma(u)$ and $K_q$ is even. This proves the two-row formula with inputs $\gamma S$ and indices given by the rows of $J\beta$ without taking a square.

Finally use Proposition 4.3 of Stange to change the inputs from $\gamma S$ to $S$ itself. The rows of this fixed transformation are $(1,1),(-1,1)$ on each of the two diagonal blocks. For either block the two required net values are $1$ and $x(U)-x(iU)=2x(U)$, and on the second block $1$ and $2x(V)$. The signs follow from $\Psi_{(-1,1)}(U,iU)=x(U)-x(iU)$. The exponents in the transformation rule are once again $K_qD$, so the only factor on passing to the transformed indices is $(4x(U)x(V))^{K_q}$ with the sign of the exponent in (2). The transformed rows are precisely those of $\gamma J\beta$. This proves (2). For $q=1069$, for example, the four counts are $(248,274,274,274)$ and (1) gives $97873920$, congruent to $264\bmod1068$.

The derivation was in characteristic zero. Net polynomials and their divisors are algebraic in the model and have the good-reduction property in Theorem 4.6. Equivalently (3) first gives the algebraic identities on the universal open set of distinct input points, and Proposition 4.3 preserves these as rational functions. At the indicated auxiliary primes the Gaussian endomorphisms and the rigidified bundles have good models. Each nonzero Gaussian row composed with the two elliptic maps of the physical genus-two curve remains a nonconstant morphism: their pushforward from its Jacobian is an isogeny of degree four. At either of the two Weierstrass markings the nonzero initial of every old determinant follows from the nonrational tangent and the original nonsplit quadratics. Thus the total restrictions and their leading values in (2) use the same physical curve as the unsquared geometric formula.

## The generalized-Jacobian value at the rational marking

Write the chosen primary Gaussian auxiliary generator as $\pi=a+bi$ in the convention $\operatorname{Fr}_q=-\pi$ on the reduction of $E$; the letters $a,b$ in this paragraph refer only to $\pi$. Put $n=q-1$ and $m=-2b$. Then
$$
             n+mi=(\pi+1)(\bar\pi-1),\qquad nQ+m\,iQ=O
$$
in the reduction. Define $C_q=f(P)/f(-P)$ with
$$
     \operatorname{div}(f)=n[Q]+m[iQ]-(n+m)[O].
$$
All the following evaluations are defined outside the fixed primes of coincidence among $O,\pm P,\pm Q,\pm iQ$. Those exceptions are finite, as is seen from the displayed coordinates in characteristic zero. In the very same normalized four-input net one has
$$
 C_q=-363^{-2b}\,
  \frac{ W_{S(P,Q)}(1,0,q-1,-2b)}
       { W_{S(P,Q)}(-1,0,q-1,-2b)} \qquad\text{in }\mathbf F_q^\times .  \tag{4}
$$

Indeed set $g(Z)=\Psi_{(1,n,m)}(Z,Q,iQ)$. Applying the divisor formula of Theorem 4.6 in the variable $Z$ gives
$$
       \operatorname{div}(g)=(n+m)[O]-n[-Q]-m[-iQ].
$$
The term from the sum map is $[O]$ because $nQ+m\,iQ=O$; its multiplicity is one because $Z$ enters with coefficient one. All divisors from constant input coordinates and their pair have disjoint support from this input line or are immaterial scalar factors. In particular the restriction defines a nonzero rational function, and $f$ is proportional to $1/g(-Z)$. Therefore $C_q=g(P)/g(-P)$.

For arbitrary points on the dense universal domain, negating just the first input in (3), using oddness of $\sigma$ and the two-point addition identity of Lemma 3.5, gives exactly
$$
 \Psi_{(1,n,m)}(-U,V,W)=(-1)^{1-n-m}
    (x(U)-x(V))^{-n}(x(U)-x(W))^{-m}\Psi_{(-1,n,m)}(U,V,W).
$$
This identity reduces on the same good locus. Here $n,m$ are even, $(x(P)-x(Q))^n=1$ in $\mathbf F_q^\times$, and $x(P)-x(iQ)=x(P)+x(Q)=363$. Inserting the redundant zero index for the input $iP$ gives (4), including its sign. Neither net value in (4) is zero: the images of its sum maps are $P$ and $-P$, respectively, and the listed inputs are outside the fixed diagonals and antidiagonals.

The isogeny-normalized extension of division polynomials also accounts for the two-torsion correction at $1+i$. See Stange, [Division polynomials for arbitrary isogenies](https://doi.org/10.1007/s40993-026-00741-2), Theorems 3.3 and 8.2 and the Gaussian example in Section 7.1. Formula (2) uses the older normalized point net and integral change of variables throughout.

Thus the proposed formula $\mathcal B_q=C_q^{12}$ compares the value at $r^2=-2$ of (2) with the twelfth power of (4) at $(13/5,396/125)$. Both are expressed in one algebraic net with the original curve, rational basis, CM multiplication and finite-field normalization. The equality of these evaluations, even on a set of positive upper density of auxiliary primes, remains open.


## Exact sources within this session

The fixed maps, marked curve and Poincaré graph divisors are in [supplement 91](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md). The complete unsquared theta pencil, rigidification and physical leading value used in (2) are in [supplement 93](R57-ninety-third-supplement-a-theta-pencil-on-the-hurwitz-surface-for-the-complete-original-product.md). The normalized Miller comparison is in [supplement 94](R57-ninety-fourth-supplement-a-normalized-miller-function-on-the-marked-genus-two-curve-for-the-original-219-pair.md).

For the published elliptic-net statements, the definitive version is Katherine E. Stange, *Elliptic nets and elliptic curves*, Algebra & Number Theory 5 (2011), 197–229, [journal PDF](https://msp.org/ant/2011/5-2/ant-v5-n2-p03-p.pdf), Definition 3.1, Lemma 3.5, Proposition 4.3 and Theorem 4.6. The 2026 arbitrary-isogeny result is cited only for its stated normalization scope; no assertion comparing the two evaluations in this note is imported from it.
