# All but three angular harmonics vanish on every pair of supersingular curves

Let $p>37$, $h=(p-1)/2$, $t=\lfloor p/12\rfloor$, $K=\overline{\mathbf F}_p$. Write $S_k$ for level-one cusp forms over $K$, $H$ for Hasse, and $\mathcal S:\mathcal B\to S_{p-1}$ for the [ramified Shimura map](R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md) on the plus cusp space of weight $p/2$ at level four.

Take $u_1,\ldots,u_t\in K$ satisfying
$$
             \sum_{m=1}^t u_m [q^m]\mathcal S(\psi)=0
                          \quad\text{for every }\psi\in\mathcal B.  \tag{1}
$$
In particular this applies to the functional furnished by any member of the inert first-lift kernel, since the first $t$ coefficients give coordinates and the supersingular pairing there is perfect.

For each supersingular class choose a scalar-Frobenius model with Frobenius $-p$ over $\mathbf F_{p^2}$ and scale its short frame so that $\beta_x=(\partial H)(x)=1$. This is possible by surjectivity of the norm, since the original values are in $\mathbf F_p^\times$ and the frame weight is $p+1$. Write $w_x=|\operatorname{Aut}(x)|$, including the central sign. If $\alpha:E\to Z$ is an isogeny, write $d\alpha$ for the pullback scalar on the chosen invariant differentials.

For any two fixed supersingular curves $E,F$ in these models, put
$$
    \Omega=\{z\in\mathbf F_{p^2}^\times:z^{p+1}=-1\}.
$$
Define a function of $z\in\Omega$ by
$$
 \mathcal N_{E,F}(z)=
 \frac{1}{w_F}\sum_{m=1}^t u_m\sum_Z\frac1{w_Z}
       \sum_{\substack{\alpha:E\to Z,\ \beta:F\to Z\\
               \deg\alpha+\deg\beta=pm,\ p\nmid\deg\alpha\\
               d\beta/d\alpha=z}}
                                      (\deg\alpha)^{-2}.           \tag{2}
$$
The inner sums take actual isogenies and $Z$ runs over the selected models. All kernels, including noncyclic ones, are allowed.

**Theorem (proved).** For every $E,F$ one has
$$
                  \mathcal N_{E,F}(z)=A+Bz^2+Cz^{-2}               \tag{3}
$$
with $A,B,C\in K$ depending on the pair. Equivalently the sums against every $z^{2a}$, $2\le a\le h-1$, vanish. The two first harmonics are determined by operators of smaller indices, as in (12) below. There is no assertion here that the constant is zero.

## 1. The higher input weight

For an integer $e$ with $1\le e\le h-2$ put
$$
                  r=p-1-2e,\qquad k=r+p+1,\qquad j=e-1 .
$$
Thus $4\le r\le p-3$ and $k+2j=2p-2$. Use the usual Rankin–Cohen normalization
$$
      [A,C]_j=\sum_{a=0}^j(-1)^a
              \binom{v+j-1}{j-a}\binom{w+j-1}a
                   \Theta^a A\,\Theta^{j-a}C
$$
in weights $v,w$, where $\Theta=q\,d/dq$. For $G\in S_k$ let
$$
                 A=[G(4\tau),\vartheta]_j,\qquad
                       \vartheta=\sum_{b\in\mathbf Z}q^{b^2}.
$$
This is a plus cusp form of weight $v=2p-3/2$, obtained by reduction of a classical one using an integral lift of $G$ and the bracket formula. In particular its expansion is supported on $0,1$ modulo four.

We claim
$$
                             U_p A\in\mathcal B .                   \tag{4}
$$
As usual $U_p$ takes the coefficients at multiples of $p$, without field conjugation. At a supersingular point use the local coordinate of [the full plus-space test](R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md), writing $H=b y u$, $dz=u^2dy$ in the Serre coordinate $z$. Put $L_v=\partial_v+v(\partial H)/H$, increasing weight by two. The local identity
$$
            [y^a]\big(y^i u^{v+2i}L^i A\big)
                         =(v+a)_i[y^a](u^v A)
$$
with rising factorial follows by successive applications of $y\,d/dy+v+i$ to the expression in parentheses. It suffices through degree $h+2<p-1$, where the integration defining $y$ uses only unit divisors. At $i=p-1$ the multiplier is zero unless $v+a\equiv1\bmod p$, that is $a\equiv h+3\bmod p$. Thus the pole bound is $p-1-(h+3)=h-3$. It follows that
$$
                         H^{h-1}A-H^{h-3}L^{p-1}A
$$
is a cusp form of weight $p^2/2$ with expansion $(U_p A)(q^p)$. Division by $\vartheta^{p^2}$ gives a modular function with zero differential and hence a $p$th power. Multiplying the root function by $\vartheta^p$ and applying Frobenius to coefficients gives a cusp form of weight $p/2$ by orders. Its support has the correct sign since $p\equiv(-1)^h\bmod4$, and all tame plus cusp forms of this weight are in the reduction of the full classical lattice by the full plus-space test. This proves (4).

The discriminant-one Shimura map on $A$ has coefficients
$$
            [q^n]\operatorname{Sh}_1(A)
                   =\sum_{d\mid n}d^{2p-3}[q^{(n/d)^2}] A .
$$
Consequently, by taking $n=pm$, omitting $p\mid d$ and reducing $d^{2p-3}=d^{p-2}$, we obtain
$$
                    U_p\operatorname{Sh}_1(A)=\mathcal S(U_p A).  \tag{5}
$$

## 2. A zero on a full level-one space

For each normalized characteristic-zero cusp eigenform $g$ of weight $k$, H. Xue, [*A Selberg identity for the Shimura lift* (2024), Theorem 1.1](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13151), gives
$$
           \operatorname{Sh}_1([g(4\tau),\vartheta]_j)
               =\frac{\binom{k+j-1}j}{\binom{k+2j-1}{2j}}
                                                    [g,g]_{2j}.
$$
On every positive pair of indices $i,l$ replace the quadratic coefficient product $a_i(g)a_l(g)$ on the right by the linear functional $[q]T_iT_l G$ on the full cusp space. This extends the identity linearly by a characteristic-zero eigenbasis. It then holds on the integral lattice and reduces since the binomial denominators here are units. No eigenbasis after reduction is necessary.

When $i+l=pm$ the derivative factors in the bracket on the right leave $i^{2j}$ times the binomial sum $\binom{2k+4j-2}{2j}$, by $l\equiv-i$. The total scalar is
$$
                c_j=\frac{\binom{2p-3-j}j}{\binom{2p-3}{2j}}
                                      \binom{4p-6}{2j}\ne0
                                                 \quad\text{in }K.  \tag{6}
$$
Indeed $0\le2j\le p-7$ and the upper entries reduce to $p-3-j,p-3,p-6$. All lower entries are smaller than $p$ and within the corresponding reduced bounds. Thus (1), (4) and (5) imply that $[q]\mathcal P G=0$ on all of $S_k$, where
$$
       \mathcal P=\sum_{m=1}^t u_m
                     \sum_{\substack{i+l=pm\\i,l>0}} i^{2j}T_iT_l .
$$
Here and below exponent zero means the constant one, including at multiples of $p$. Since $\mathcal P$ commutes with all Hecke operators, applying the first coefficient test to $T_b G$ shows that every coefficient of $\mathcal P G$ vanishes. Hence
$$
                                   \mathcal P|_{S_k}=0.             \tag{7}
$$

## 3. Descent to every supersingular class

Use the framed supersingular modules $V_r$ of [the complementary bracket theorem, §1](R2119-complementary-rankin-brackets-detected-by-first-lift-cm-traces.md). Their Hecke operator $T_n^{(r)}$ for $p\nmid n$ is $1/n$ times summation over subgroups of order $n$ with the quotient differential normalized to pull back to the given source differential.

Evaluation of $S_k$ maps onto $\beta V_r=V_k$. Here $\beta$ is the nowhere-zero weight-$(p+1)$ function $\partial H$ on this locus. Indeed the kernel is $H S_{r+2}$ by Hasse divisibility, including cusp vanishing. The dimension formula gives
$$
          \dim S_{p+r+1}-\dim S_{r+2}
             =t+\mathbf 1_{p\equiv2\bmod3}\mathbf 1_{6\mid r}
                         +\mathbf 1_{p\equiv3\bmod4}\mathbf 1_{4\mid r}
             =\dim V_r .
$$
Equivalently this follows from the presentation by $\Delta,E_4,E_6$ and interpolation at the allowed elliptic and nonelliptic classes. For $\mathcal E(G)=G|_{\mathscr S}/\beta$, the normalized quotient rule $\beta_C=n\beta$ gives
$$
                 \mathcal E(T_nG)=nT_n^{(r)}\mathcal E(G)
                              \quad(p\nmid n).                     \tag{8}
$$
In (7) terms with $p\mid i,l$ vanish directly if $j>0$. For $j=0$ the space is $S_{2p-2}$, and $T_p=U_p$ there has image in $H S_{p-1}$, by the decomposition (7) of the full plus-space test. Since $m<p$, both $i,l$ in such a term have exact $p$-valuation one. The term factors through $T_p^2$ and its evaluation vanishes. The remaining terms acquire the factor $il\equiv-i^2$ in (8). Hence (7) and surjectivity give
$$
     \boxed{\quad
        \sum_{m=1}^t u_m\!\sum_{\substack{i+l=pm\\i,l>0,\ p\nmid i}}
                     i^{2e}T_i^{(r)} T_l^{(r)}=0
                           \qquad\text{on all of }V_r .
                       \quad}                                     \tag{9}
$$

## 4. The angular sums

Let $d\alpha$ be as in the statement. It belongs to $\mathbf F_{p^2}$ since all homomorphisms between the chosen models descend there by their equal scalar Frobenius. For $p\nmid i=\deg\alpha$ one has $(d\alpha)^{p+1}=i$ by the frame weight of $\beta$ and normalized quotient rule, using $\beta_E=\beta_Z=1$. Thus in (2) the ratio really belongs to $\Omega$. Write $i=\deg\alpha,l=\deg\beta$ and $\gamma=\beta^\dagger\alpha:E\to F$. As $d(\beta^\dagger)=l/(d\beta)$,
$$
                        d\gamma=l/z=-i/z .
$$
The $(E,F)$ entry of $T_i^{(r)}T_l^{(r)}$ sums $(d\gamma)^r/(il)$ over the paths. For fixed successive kernels, the first quotient isomorphism has $w_Z$ choices and the second has $w_F$ choices. Passing from the second isogeny to its dual is a bijection. Thus the entry is obtained using exactly the weights $1/(w_Zw_F)$ in (2). For each path we have
$$
         i^{2e}\frac{(d\gamma)^r}{il}
                 =-i^{-2}z^{-p+1+2e}
                 = i^{-2}z^{2e+2}.                                \tag{10}
$$
If $E$ or $F$ is excluded by its automorphism weight in $V_r$, the corresponding sum vanishes anyway by averaging over precomposition on the relevant source in (2). Indeed the character of an automorphism is its pullback scalar to power $\pm(2e+2)$, trivial precisely when the weight $r$ is allowed because $p+1$ is divisible by the automorphism order at such a supersingular class.

Equation (9) now says that $\sum_{z\in\Omega}\mathcal N_{E,F}(z)z^{2a}=0$ for $2\le a\le h-1$. The function is even by negating one isogeny. On $\Omega/\{\pm1\}$ the coordinate $z^2$ runs over the $h+1$ roots of $X^{h+1}=-1$. The independent characters on this torsor give precisely (3).

## 5. The end harmonics

The same argument in §2 applied to $G\in S_{p-1}$ and $A=G(4\tau)\vartheta$ gives
$$
                 \sum_{m=1}^t u_m\sum_{i+l=pm}T_iT_l=0
                                              \quad\text{on }S_{p-1}.
                                                                    \tag{11}
$$
Here $U_p A\in\mathcal B$ by the full plus-space test. Evaluation identifies $S_{p-1}$ with $V_{p-1}$ by the complementary bracket theorem. Transport the full operator $T_p$ through this identification at this weight only. Isolating the $p$-multiples in (11) gives
$$
     \sum_{z\in\Omega}\mathcal N_{E,F}(z)\,z^2
           =-\left(T_p^2\sum_{m=1}^t u_m
                        \sum_{\substack{a+b=m\\a,b>0}}T_aT_b
             \right)_{E,F} .                                      \tag{12}
$$
Use value coordinates on the chosen frames, assigning a zero matrix entry if an endpoint is excluded by its automorphisms. Indeed (10) still applies with $e=0$, and the excluded sums vanish by the same automorphism argument. Swapping $E,F$ replaces $z$ by $z^{-1}$ and does not change the factor $i^{-2}$ since $l^2=i^2$ modulo $p$. Thus the other end harmonic follows by transposition and the weight ratio $w_E/w_F$, explicitly $\mathcal N_{E,F}(z)=(w_E/w_F)\mathcal N_{F,E}(z^{-1})$.
