# Two level-one tests give the entire ramified Shimura image

Use $p>37$ and work over $K=\overline{\mathbf F}_p$. Use level-one cusp spaces $S_j$ and the two level-four plus cusp spaces
$$
              \mathcal A=S^+_{p-1/2}(4),\qquad
              \mathcal B=S^+_{p/2}(4).
$$
As in [the full plus-space test](R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md), $U_p$ takes either space into the other, with no field conjugation on coefficients. Let $\mathcal S:\mathcal B\to S_{p-1}$ be [the ramified Shimura map](R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md) at $p^*=(-1)^{(p-1)/2}p$.

For $j=0,1$ define a linear operator on $F\in S_{p-1-2j}$ by the expansion
$$
       [q^m]D_jF=
          \sum_{0<i<pm} i^{2j}[q]\left(T_i T_{pm-i} F\right)
                         \qquad(m\ge1),                          \tag{1}
$$
with zero constant and $i^0=1$. Here the Hecke action is in the weight of $F$.

**Theorem (proved).** The two operators have values in $S_{p-1}$ and
$$
                 \boxed{\quad\mathcal S(\mathcal B)
                      =D_0(S_{p-1})+D_1(S_{p-3}).\quad}           \tag{2}
$$
No Hecke closure of the sum is required. The inert first-lift kernel thus pairs to zero against both images under the perfect supersingular pairing in the ramified Shimura test. Both spaces on the right can be computed with just $1\le m\le\lfloor p/12\rfloor$. No eigenbasis in characteristic $p$ is needed.

## 1. Two consecutive bracket orders

Use $\vartheta=\sum_{b\in\mathbf Z}q^{b^2}$ and Rankin–Cohen brackets normalized by
$$
    [F,G]_e=\sum_{a=0}^e(-1)^a
           \binom{r+e-1}{e-a}\binom{s+e-1}a
                                  \Theta^a F\,\Theta^{e-a}G
$$
in weights $r,s$, with $\Theta=q\,d/dq$. For $j=0,1$ put
$$
                 V_j(F)=[F(4\tau),\vartheta(\tau)]_j,
                            \qquad F\in S_{p-1-2j}.
$$
These cusp forms are in $\mathcal A$ since their support is in $0,1$ modulo four. In fact
$$
             \mathcal A_0:=\{A\in\mathcal A:[q]A=0\}
                         =V_0(S_{p-1})+V_1(S_{p-3}).              \tag{3}
$$
Write $p=12t+a$ with $a=1,5,7,11$, and put $\delta=0$ in the first two cases and $\delta=1$ in the last two. The level-one dimension formula and the full plus-space test give
$$
       \dim S_{p-1}=t,\qquad \dim S_{p-3}=t-1+\delta,\qquad
                        \dim\mathcal A=2t+\delta .
$$
In each of the two level-one spaces choose forms of leading terms $q^i$ for every $i$ through the dimension, by the triangular basis in $\Delta,E_4,E_6$. For $V_0$ the coefficients at $4i,4i+1$ of the corresponding form are $(1,2)$, and for $V_1$ they are $(-2i,2(p-3)-4i)$, with all preceding coefficients zero. The two rows at every common index are independent. Thus the sum on the right of (3) has dimension $2t-1+\delta$. The coefficient $[q]$ on $\mathcal A$ is nonzero, for example by applying the plus Hecke operator at two to $V_0(F)$ with $[q]F=1$. This proves (3).

## 2. Removing the missing first coefficient

The operator $U_p^2$ on $\mathcal B$ is invertible. It is the reduction of the plus Hecke operator at $p$, by the coefficient formula, and its characteristic polynomial agrees with that of $T_p$ on $S_{p-1}$ by the integral lattice comparison. The latter is invertible by the full plus-space test. In particular $U_p\mathcal A=\mathcal B$.

We prove the stronger assertion $U_p\mathcal A_0=\mathcal B$. Write $\operatorname{Sh}_1$ for the discriminant-one Shimura map on $\mathcal A$, of target $S_{2p-2}$. Recall the two identities
$$
             U_p\operatorname{Sh}_1(A)=\mathcal S(U_p A),\qquad
             \operatorname{Sh}_1(U_p\psi)=H\mathcal S(\psi),       \tag{4}
$$
where $\psi\in\mathcal B$ and $H$ is Hasse. They follow directly on coefficients. Select a normalized characteristic-zero cusp eigenform of weight $p-1$ and denote its reduction at a place over $p$ by $F$. Then
$$
                       \operatorname{Sh}_1(V_0(F))=F^2
$$
by Selberg's identity. Choose $\psi$ with $U_p^2\psi=U_p V_0(F)$. Now $A'=V_0(F)-U_p\psi$ lies in $\ker U_p$ with
$$
                     \operatorname{Sh}_1(A')=F^2-H\mathcal S(\psi)
                                                   \ne0.
$$
Indeed $F$ is a nonzero cusp form of weight $p-1$, so it is nonzero at some supersingular point by Hasse divisibility.

There is an $m<p$ with $[q^m]\operatorname{Sh}_1(A')\ne0$ by the level-one valence bound. Apply the corresponding good plus operator at $m$ to $A'$. The result still lies in $\ker U_p$, since the good coefficient formulas at primes $\ell\ne p$ use only indices with unchanged divisibility by $p$, also at two by the coefficient description in the ramified Shimura test. Its first coefficient is $[q^m]\operatorname{Sh}_1(A')$ by Shimura equivariance. Thus $\ker U_p$ supplies the missing first coefficient, proving $U_p\mathcal A_0=\mathcal B$.

## 3. Integral descent of the diagonal operation

For a normalized characteristic-zero eigenform $f$ of weight $r$ and $r+2e=p-1$, use H. Xue, [*A Selberg identity for the Shimura lift* (2024), Theorem 1.1, (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/blms.13151),
$$
     \operatorname{Sh}_1([f(4\tau),\vartheta]_e)
                  =\frac{\binom{r+e-1}e}{\binom{r+2e-1}{2e}}
                                                  [f,f]_{2e}.     \tag{5}
$$
The order-zero case is the identity used in §2. For $e=0,1$, apply (5) on a characteristic-zero cusp eigenbasis. For each $i,j>0$ the operation $a_i(f)a_j(f)$ on a normalized eigenform extends linearly to the integral operation $F\mapsto [q](T_iT_j F)$ on all cusp forms of that weight. Consequently the coefficient formula obtained by this substitution in (5) holds on the full lattice and can be reduced, even if a particular eigenbasis does not remain a basis.

At $e=0$ the first equation of (4) therefore gives $\mathcal S(U_pV_0(F))=D_0F$. At $e=1$ put $r=p-3$. In the coefficient at $pm$ on the right of (5), the derivative factors for a pair of indices $i,pm-i$ are congruent to $i,-i$. Thus the multiplier of $i^2$ is
$$
        \frac{r}{\binom{r+1}2}
               \sum_{a=0}^2\binom{r+1}{2-a}\binom{r+1}a
                    =\frac{2}{r+1}\binom{2r+2}2
                    \equiv-10\pmod p .
$$
This gives $\mathcal S(U_pV_1(F))=-10D_1F$. By (3) and §2 these two equalities prove (2).
