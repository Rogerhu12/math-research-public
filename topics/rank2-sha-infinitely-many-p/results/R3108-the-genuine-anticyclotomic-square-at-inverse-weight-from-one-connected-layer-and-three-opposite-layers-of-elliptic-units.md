# R3108 — The genuine anticyclotomic square at inverse weight from one connected layer and three opposite layers of elliptic units

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-genuine-anticyclotomic-square-at-inverse-weight-from-one-connected-layer-and-three-opposite-layers-of-elliptic-units.md)。以下保留全部证明正文。

# The genuine anticyclotomic square at inverse weight from one connected layer and three opposite layers of elliptic units

Use the ordinary strongly marked prime $p$ of $A=E_{225}$ over $K=\mathbf Q(\sqrt{-3})$, the physical measure $\mathcal C(X,Y)$ of [the two division directions](../notes/2026-12-13-unit-mu-and-an-effective-finite-level-for-the-genuine-opposite-ordinary-ray-at-fixed-connected-inverse-weight.md), and the genuine point quotient $Q(X)$ of [the anticyclotomic Katz comparison](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). Work in the completed unramified integers $I$, set $\gamma=1+p$ and $z=\gamma^{-1}-1$, and take positive Fourier moments on the opposite division label. Then
$$
                   \mathcal C(X,X)=U(X)Q(X)^2,\qquad U\in I[[X]]^\times.
                                                                         \tag{1}
$$
Here the same weight in the two **physical** variables gives opposite exponents on the two **Hecke** slots. In particular the simultaneous inverse weight, with no opposite finite twist, actually reads the square of the unramified inverse-weight point.

For $n\ge1$ take $Q_n$ a compatible generator of the opposite $\bar{\mathfrak p}^n$-division and $T$ a generator of the connected $\mathfrak p$-division, as in the physical construction. Write
$$
  L(bQ_n)=w^{-1}e_\theta\{\log_p F_1(T+bQ_n)+\omega\log_p F_2(T+bQ_n)\},
  \qquad c=\theta(\bar\pi).
$$
The projector acts on $T$ alone. Here $\pi=\psi_A(\mathfrak p)$, $\bar\pi=\psi_A(\bar{\mathfrak p})$, $w=e_\theta(-x/y)(T)$, and $\omega$ is the old cube root. Put
$$
  V_n=c^{-n}\sum_{b\in(\mathbf Z/p^n)^\times}\langle b\rangle^{-1} L(bQ_n)
                  \pmod {p^n I}.                                        \tag{2}
$$
Any unit lifts defining the weights give the same residue. There is one fixed $p$-adic unit $u$, independent of $n$, such that $V_n\equiv uQ(z)^2\bmod p^n$. Thus $V_2=0$, and $V_3\ne0$ if and only if the original anticyclotomic Katz lambda invariant is two. In this case the entire usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite. The elliptic functions $F_1,F_2$ and the old modulus $f=90$ are fixed, the connected depth is one, and the opposite depth in this first informative test is three. The compatible infinite sequence has finite even valuation by the holomorphic inverse-weight point theorem.

## Calibrating the two physical moments

Choose the period lattice $\Omega\mathcal O_K$ for $dz=dx/(2y)$ and $Q_n=\Omega/\bar\pi^n$ in the complex uniformization. Choose the same CM curve, homology generator and ordinary Igusa isomorphism in the Katz measure, so its periods are $\Omega$ and $\Omega_p$, the latter given by $\log_A(\iota(u))=\Omega_p\log(1+u)$. This is the elliptic period convention of [Bannai and Kobayashi, section 3.1](https://arxiv.org/pdf/math/0610163). A change of compatible opposite generator translates the physical measure by one opposite unit. A change of multiplicative Igusa generator scales its moment by the corresponding connected group element. Both changes give units in (1).

The marked function is $G=f^{-1}\sum_{d\bmod f}t(d) E_1^*(Z+\Omega d/f)$, with $t$ extended by zero off units and $\psi_A((m))=m/t(m)$. Take $k>1$ divisible by $p-1$, and let $\nu$ be a nontrivial pure wild opposite character of exact conductor $\bar{\mathfrak p}^n$. Put $\widetilde\nu((m))=\nu(m\bmod\bar{\mathfrak p}^n)$ on prime-to-conductor ideals. Since $\nu$ kills $\mu_6$, this is independent of the generator. At the physical point $X=\gamma^k-1$, $Y=\nu(\gamma)-1$, the true connected unit moments use
$$
 \Omega_p^k\left(D^kG(bQ_n)-\frac{\pi^{k+1}}pD^kG(\pi bQ_n)\right),
 \qquad D=d/dz .
$$
Indeed the additive moment over $p\mathbf Z_p$ is the average of the connected torsion translates. Their norm relation is $\sum_{T'\in A[\pi]}G(Z+T')=\pi G(\pi Z)$, giving the displayed derivative factor. The opposite transition scalar at this weight is $\bar\pi^{k+1}$.

The absolutely convergent lattice derivative has coefficient $k!$, since $k$ is even. Write its lattice numerator as $m=f b+\bar\pi^n d+f\bar\pi^n a$ with $a\in\mathcal O_K$. The primitive pair $(b,d)$ and $a$ run through all $m$ prime to $f\bar{\mathfrak p}$, with $t(d)=t(m)$ and $\nu(b)=\nu(f)^{-1}\widetilde\nu((m))$. The contribution from generators of each ideal has multiplicity six. Since $6\mid k$, $t(m)^{k+1}=t(m)$. The power $\bar\pi^{n(k+1)}$ from the lattice denominator cancels exactly against the opposite transition scalar. The result, including the connected deletion, is
$$
  6\,\frac{\Omega_p^k k! f^k}{\Omega^{k+1}}\,
   \nu(f)^{-1}
   \left(1-\frac{\pi^{k+1}}{p\widetilde\nu(\mathfrak p)}\right)
                 L(0,\psi_A^{-k-1}\widetilde\nu).                       \tag{3}
$$
Here $\widetilde\nu(\mathfrak p)=\nu(\pi)$. There is no removal at the opposite prime in the primitive $L$-value, since its character is ramified there. Summing the opposite tame trace uses the full unnormalized sum of the masses; using the average instead only changes a constant unit.

Let $\mathcal K(X,Y)$ be the Katz measure on the branch $\psi_A^{-1}$ with the physical choice of principal-unit ideal characters. At the above classical-finite tuple its test character is $\psi_A^{-k-1}\widetilde\nu$, so the two variable exponents on ideals are $-x,+y$ at the connected and opposite places respectively. In [Hsieh, (4.16) and Proposition 4.9](https://arxiv.org/pdf/1112.1574) this type has parameter $k+1$ and raising index zero. The CM-type prime is unramified in the finite character; its local epsilon factor at zero is one with the conductor-zero additive character. The argument $2\vartheta$ is a unit at these primes, so it introduces no local weight. After restoring the connected $L(0)$ factor the remaining Euler factor is exactly the parentheses in (3). The opposite ramified prime contributes no Gauss factor. There is no split old-prime factor. Consequently Katz's moment equals (3) divided by $f^k\nu(f)^{-1}$ times a unit scalar independent of $k,\nu,n$: the remaining period difference is one power of $\Omega_p$, the old finite constants and the unit-index and field constants. This comparison uses the same differential and both of its periods before varying $k$.

Consequently, in the bounded two-variable measure algebra,
$$
       \mathcal C(X,Y)=u_0\,[\langle f\rangle](X)
                    [\langle f\rangle](Y)^{-1}\,\mathcal K(X,Y) ,
                      \qquad u_0\in I^\times .                          \tag{4}
$$
Here $[a](X)=(1+X)^{\log_p(a)/\log_p\gamma}$. For completeness, at each nontrivial finite $\nu$, varying $k$ gives equality as a series in $X$ by uniqueness. Each coefficient of the remaining difference in $Y$ vanishes on infinitely many finite characters. A nonzero bounded series over the complete unramified discrete valuation ring has, after removal of a power of $p$, finite Weierstrass degree and only finitely many such zeros. This proves (4), also at the imprimitive finite character. The rational integer $f$ has the same image in both rational local coordinates, hence its two translates cancel on the physical diagonal. On this diagonal (4) becomes $\mathcal C(X,X)=u_0\mathcal K_A^-(X)$, with anticyclotomic character $\langle\psi_B/\bar\psi_B\rangle^{-x}$ in the arithmetic progression and coordinate fixed in the cited square comparison. Formula (1) follows since $\mathcal K_C^-(X)$ is an integral unit. In particular all assertions about orders and valuations are independent of the old period scalar and of allowed translations.

## Recovering the inverse point at finite levels

At $X=z$ the opposite mass at $b\bmod p^n$ is $c^{-n}L(bQ_n)$ times one fixed unit by the connected first-layer integration formula. At $Y=z$, its weight $\langle b\rangle^{-1}$ varies by a multiple of $p^n$ inside each such class. Integration against the bounded opposite measure proves (2) with the stated common unit. Since $Q(0)=0$ and $\mu(Q)=0$, $v_pQ(z)=1$ precisely when the linear coefficient is a unit, equivalently $\lambda(Q)=1$. Indeed $z/p$ is a unit and all higher powers are divisible by $p^2$. The integral square identity then proves the level-three dichotomy. Characteristic-zero nonvanishing of $Q(z)$ comes from the true inverse-weight holomorphic point construction. No occurrence of the nonzero level-three case for infinitely many distinct study primes is established here.
