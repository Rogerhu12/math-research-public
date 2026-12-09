# A level-uniform upper estimate for the anticyclotomic torsion resolvents

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\Omega\mathcal O_K$ its marked complex period lattice, and $\psi$ the corresponding Hecke character. At a sufficiently large inert rational prime $p$ set $q=p^2$, $N=p^j$, $j\ge2$, and $G=(\mathcal O_K/N)^\times$. Let $\xi$ be any tame character of $G$ with values in $\mu_6\subset K$. Let $\eta$ be any primitive character of
$$
    D=G/\big((\mathbf Z/N)^\times\mu_{q-1}\big)\simeq\mathbf Z/p^{j-1}.
$$
There is one constant $C$ independent of $p,j,\eta,\xi$ for which
$$
      v_p\!\left(\Omega^{-2}
                 L_K(\bar\psi^2\,\xi\eta,2)\right)
                   \le \frac{\log(C\log(2p))}{\log p}.                 \tag{1}
$$
We use the primitive $L$-function and the identification of $G$ with the linear division Galois group. The bound tends to zero as $p$ increases uniformly in all levels $j$. The entries used below come from the complete $648$-point mark. These finite-order characters belong to the linear division fields. The Kummer character of the affine division field over a linear field is a separate character.

Let $\mathcal A_j$ be the image of the fixed $648$ points of order $90$ under the integer inverse of $N$ in $E[90]$, and write
$$
  F_j(P)=\sum_{A\in\mathcal A_j}x(P+A),\qquad
  R_\theta=\sum_{v\in G}\theta(v)F_j([v]T_j).
$$
Here $T_j$ is the marked primitive generator used in [the elliptic resolvent identities](2026-12-09-the-two-elliptic-resolvent-matrices-on-the-fixed-division-fiber-and-the-integral-period-of-the-artin-quotient.md). That identity on each character gives $\Omega^{-2} L_K^{(90p)}(\bar\psi^2\theta,2)=(90N)^{-2}R_\theta$. It also identifies $R_\theta$ as an algebraic number. There is a positive integer $c$ independent of the parameters for which each $c\,x([v]T_j+A)$ is integral. This follows from good reduction after a fixed local extension at each bad prime and the exact order $90N$ of the point, as shown in [the global denominator estimate](2026-12-09-a-denominator-bound-for-the-rational-artin-value-of-the-fixed-division-point.md). The primitive $L$-values are nonzero at this right critical integer by the usual boundary nonvanishing argument for Hecke characters of nonzero angular type.

## Scalar lines in the complex torsion grid

Identify $\mathcal O_K$ with a rank-two Euclidean lattice using the fixed period shape. For a rank-one direct summand $L$ of $(\mathbf Z/N)^2$ put
$$
 \Lambda_L=\{w\in\mathcal O_K:\ w\bmod N\in L\},\qquad
 \lambda_L=\min_{0\ne w\in\Lambda_L}|w|.
$$
Its covolume is a fixed constant times $N$. The scalar classes $G/(\mathbf Z/N)^\times$ are exactly these projective lines. Fix an old mark and a scalar line. Representatives of the points $[v]T_j+A$ in a bounded fundamental cell have the form $\Omega w/(90N)$, with $w$ small enough that $|w|\le C_0N$, and $w$ nonzero. We can use the closest lattice representative. The reductions of $w$ belong to the fixed scalar line up to one invertible linear change, common to all lines. Indeed $90N A/\Omega$ is a multiple of $N$ in the lattice and $T_j$ is a primitive generator. Distinct points have distinct representatives. This applies to every conjugate of the marked data as well. The bound $|x(z)|\le C_1(1+\operatorname{dist}(z,0)^{-2})$ then applies.

For any plane lattice of covolume comparable with $N$ and shortest length $\lambda$, its disk count up to $R\ge\lambda$ is at most $C_2(1+R/\lambda+R^2/N)$. For example, group points into the parallel lines obtained from an integral basis beginning with a shortest vector. The line separation is comparable with $N/\lambda$ and $\lambda^2\ll N$. Dyadic annuli or partial summation consequently give
$$
            \sum_{\substack{w\in\Lambda_L\\0<|w|\le C_0N}}|w|^{-2}
                  \ll \lambda_L^{-2}+\frac{\log(2N)}{N}.
$$
Summing over the fixed number of old marks, the absolute sum on the scalar line is bounded by
$$
              C_3N^2\left(\lambda_L^{-2}+\frac{\log(2N)}{N}\right).
                                                                    \tag{2}
$$
The bounded part of $x$ contributes $O(N)$ on that line and is included in (2).

In decreasing order the numbers $\lambda_L^{-2}$ have $i$th entry at most $C_4/i$. To prove this, count the lines with $\lambda_L\le R$. A nonzero vector divisible by precisely $p^s$ in the lattice belongs to at most $2p^s$ lines. For $s<j$ this follows by lifting its unique primitive line modulo $p^{j-s}$. For $s\ge j$ the total number of lines is at most $2p^j$. Thus the number of eligible lines is bounded by
$$
    C_5\sum_{p^s\ll R}p^s (R/p^s)^2 \ll R^2.
$$
The disk count for nonzero vectors of the fixed lattice was used on the right. When $R/p^s$ is smaller than its shortest length the summand is empty.

The passage to $D$ puts $k=p+1$ scalar lines in each block, since the Teichmüller subgroup meets the scalar group in $\mu_{p-1}$. For nonnegative entries the sum of the squares of the block sums is maximized by grouping the decreasing rearrangement in successive blocks of $k$. One proof orders the block sums and exchanges a smaller entry in an earlier block with a larger one in a later block; the squared sum can only increase. In the dominating sequence $C_4/i$ the first block sum is $O(\log(2k))$. The $b$th block is $O(1/(b-1))$ for $b\ge2$. The sum of the squared block sums of these entries is therefore $O(\log^2(2p))$. For the constant tail in (2) its squared block norm is
$$
                 O\!\left(\frac{k}{N}\log^2(2N)\right)
                    =O(\log^2(2p)),\qquad N=p^j,\ j\ge2.
$$
These bounds allow arbitrary unit complex phases on the individual entries. In particular, for $b$ in $D$ define the actual twisted entry
$$
                 V_b=\sum_{v\mapsto b}\xi(v)F_j([v]T_j).
$$
It satisfies $\sum_{b\in D}|V_b|^2\le C_6 N^4\log^2(2p)$, also at each complex embedding of the data. No positivity of the original elliptic row is needed.

## Finite Fourier norm and the single primitive character

The $R_{\xi\eta}$ are the Fourier coefficients of $(V_b)$. Parseval on $D$ and the elementary inequality between arithmetic and geometric means show that
$$
 \left(\prod_{\eta\text{ primitive}}|R_{\xi\eta}|\right)^{1/\varphi(p^{j-1})}
       \le \left(\frac{p^{j-1}}{\varphi(p^{j-1})}
                         \sum_{b\in D}|V_b|^2\right)^{1/2}
       \le C_7 N^2\log(2p).                                        \tag{3}
$$
The primitivity assumption makes the fraction on the right bounded uniformly even when $j=2$. Multiplying the fixed $\xi$ by distinct primitive $\eta$ gives precisely one orbit under the Galois action on the wild roots of unity over $K$, with possible scalar phases due to action on the primitive torsion generator. The equality of their finite valuations requires the field and the original mark. Put $V=K(E[N])$. There is one prime over $(p)$ in $V$ and it is totally ramified. All $p^{j-1}$th roots of unity lie in $V$ by the Weil pairing. The fixed character $\xi$ is $K$-valued. Every power automorphism of the wild roots is induced by some $\sigma\in\operatorname{Gal}(V/K)$, since $K\cap\mathbf Q(\mu_{p^{j-1}})=\mathbf Q$. Such $\sigma$ also acts on $T_j$ by a unit. It fixes $F_j$ and changes its Fourier transform by a root of unity times the transform with the conjugate wild character. This proves that all terms in the product in (3) have the same $p$-adic valuation.

Let $W=\prod_{\eta\text{ primitive}} c R_{\xi\eta}\in\mathcal O_V$. For every complex embedding its absolute value is at most $(c C_7N^2\log(2p))^{\varphi(p^{j-1})}$. Indeed the embeddings can permute characters and grid generators and can conjugate the elliptic data, all covered in (2)–(3). Every finite valuation off the unique prime of $V$ above $p$ is nonnegative. Taking the absolute norm of $W$ and using that unique prime gives
$$
                  v_p R_{\xi\eta}\le
                    2j+\frac{\log(c C_7\log(2p))}{\log p}
$$
for each primitive $\eta$ and $p\nmid c$. The factor $(90N)^{-2}$ subtracts $2j$. At $p$ there is no further Euler factor since $\eta$ is primitive and ramified. At each place of $90$ a restored inverse Euler polynomial has nonnegative valuation, since its coefficient is integral and its residue norm is prime to $p$; division by it can only lower this upper bound. This proves (1).

In particular, for large enough $p$ every value in (1) has valuation strictly less than one. This assertion concerns normalized primitive values in the local algebraic closure, where positive fractional valuations occur. It does not assert that these values are units of $\mathbf Z_p$, or estimate the character on $G_{V_j}$ arising from the Kummer translations of $R$.
