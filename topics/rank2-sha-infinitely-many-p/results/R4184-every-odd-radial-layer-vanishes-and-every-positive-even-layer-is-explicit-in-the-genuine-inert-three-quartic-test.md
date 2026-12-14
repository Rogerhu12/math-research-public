# R4184 — Every odd radial layer vanishes and every positive even layer is explicit in the genuine inert-three quartic test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-every-odd-radial-layer-vanishes-and-every-positive-even-layer-is-explicit-in-the-genuine-inert-three-quartic-test.md)。以下保留全部证明正文。

# Every odd radial layer vanishes and every positive even layer is explicit in the genuine inert-three quartic test

Use the actual inert-three component of the [Gaussian $E_{-39}$ triple](../notes/2026-12-14-a-genuine-inert-three-quartic-half-and-one-split-colour-put-the-rank-two-minus-thirty-nine-curve-on-the-same-level-thirty-two-projector.md). Let $q=3$, $F=\mathbf Q_3$, $K_3/F$ the unramified quadratic extension, and let $\delta$ be its unramified quadratic character. In unitary normalization write the spherical representation of $E_1$ as $B(\chi,\nu)$ with $\nu=\chi\delta$, $\chi\nu=1$ and $\chi(3)=\pm i$. Let $f_0(1)=1$ be its spherical section and let $W_g,W_h$ be the normalized Whittaker newvectors of the two auxiliary forms. For $r\ge0$ define
$$
 f_r=\rho(\operatorname{diag}(3^{-r},1))f_0,\qquad
 A_r=\Psi(W_g,W_h,f_r)
$$
using the additive character of conductor zero and the integral of [Hsieh, §§5.2, 6.5](https://www.math.ntu.edu.tw/~mlhsieh/research/TRIPLE3.pdf). Then
$$
       A_{2m+1}=0\quad(m\ge0),\qquad A_{2m}=(-1/3)^m\quad(m\ge1).         \tag{1}
$$
The assertion includes every finite wild specialization on the crossed study slice. At an inert auxiliary prime these specializations twist the two weight-one representations by opposite unramified characters: a local unramified character on $K_3$ extends across its norm after choosing a square root on a rational uniformizer. The twist and its inverse cancel inside the Whittaker integral, and both preserve the normalization at the identity.

## The sign in the functional equation

Let $\epsilon=\chi_{-3}|_{F^\times}$ and write $\epsilon_K$ for pullback by norm. The tensor of the two weight-one Weil parameters is
$$
        W=\epsilon\oplus\epsilon\delta\oplus
             \operatorname{Ind}_{W_{K_3}}^{W_F}\tau,\qquad
                 \tau=\epsilon_K\kappa
$$
up to replacing $\kappa=\kappa_{-351}$ by its inverse. The last induced representation is unaffected by that replacement. The character $\tau$ has tame order four, $\tau(3)=1$, and is trivial on $\mathbf F_3^\times$. Here $\kappa$ is trivial on rational ideles, including at the rational uniformizer of this inert place. All conductor exponents in $W$ add to four and $L(W,s)=1$.

For the first two characters the product of the central epsilon factors is $-\epsilon(-1)=+1$: twisting the conductor-one $\epsilon$ by $\delta$ changes the sign, and the square of its root number is $\epsilon(-1)$. The induction constant for $K_3/F$ is one with this additive character. On $\mathbf F_9$ the trace-zero nonzero fibre is $i\mathbf F_3^\times$. The sum of $\tau^{-1}$ on it is $2\tau(i)$ and on each of the two other fibres it is $-\tau(i)$, by rational scaling and total sum zero. Consequently its Gauss sum is $3\tau(i)=-3$: $i$ has order four and a primitive quartic character of $\mathbf F_9^\times$ takes the value $-1$ on it. Thus $\varepsilon(1/2,W)=-1$. Twisting by $\chi$ multiplies it by a fourth power of $\chi(3)$, which is one. The same calculation applies to the dual, and the local gamma factor at the centre is $-1$.

The functional equation at the end of the proof of Hsieh, Corollary 5.2, gives
$$
  \Psi_{\nu,\chi}(W_g,W_h,M^*(\chi,\nu)f)
   = \omega_h(-1)\,\gamma(1/2,W\otimes\chi)\,
                                    \Psi_{\chi,\nu}(W_g,W_h,f).
$$
In this notation $\omega_h$ is the central character of the second Whittaker input. Its value on $-1$ is $-1$, since the inducing character has odd exponent on $\mathbf F_9^\times$, and the unramified quadratic discriminant character is trivial on units. Thus the complete multiplier is $+1$. The normalized intertwiner sends $f_0$ to the spherical vector with value one in the exchanged model: in the Godement normalization the ratio is $L(1,\nu\chi^{-1})/L(1,\chi\nu^{-1})=1$, since both characters equal $\delta$. Equivariance therefore gives $A_r$ unchanged on interchanging $\chi,\nu$.

There is another intertwining operation on sections, multiplication by $\delta(\det)$. This exchanges the same two inducing characters, fixes the spherical section in the new model, and sends the $r$th translate to $(-1)^r$ times the exchanged translate. Twisting by $\delta$ fixes the irreducible unramified-quadratic induction of $g$. Its Whittaker model is unique and the normalized newvector is preserved: as functions $\delta(\det g')W_g(g')=W_g(g')$ for all $g'$. Thus the integral with the multiply-twisted section equals that with the original section. Combining the two operations proves $A_r=(-1)^rA_r$.

## The nonzero cap values

Write $|3|=1/3$. The cap computation in Hsieh, Proposition 6.10, uses $r=c^*=2$. The same computation for every $r\ge2$ gives
$$
 A_r-\nu(3)^{-1}|3|^{1/2}A_{r-1}
    =\frac{\zeta_3(2)}{\zeta_3(1)L(1,\chi\nu^{-1})}
                                     \chi(3)^{-r}|3|^{r/2}.                \tag{2}
$$
Indeed $f_r-\nu(3)^{-1}|3|^{1/2} f_{r-1}$ is the section supported in $B\,U_0(3^r)$, with value $\chi|\,\cdot\,|^{1/2}(3^{-r})/L(1,\chi\nu^{-1})$ at the identity. These statements follow by the same two Iwasawa decompositions as in the displayed new-section calculation in that proposition. In the integral over the opposite unipotent parameter the surviving group is $3^r\mathbf Z_3$. As $r\ge2$, both newvectors are invariant under its lower unipotents. This gives its volume $|3|^r$. The remaining Whittaker integral is one, because both standard local $L$-functions are one: the normalized essential vectors have value one on the unit torus and vanish on diagonal elements of other valuations. This gives (2). Finally $\chi\nu^{-1}=\delta$ makes the fixed zeta prefactor one. Equation (1) follows since the preceding odd layer has already been shown to vanish.

In particular the two choices of the Hsieh auxiliary root give exactly the same projected radial contribution at three. At each finite ordinary character the $U_3$ term is zero in the projected global trilinear period and the $U_9$ term has nonzero local factor. This follows by the local test-vector realization of Hsieh, (3.20)–(3.22), or by changing the root sign there and using (1). These finite specializations give the same identities of bounded crossed power series. The global first derivative still includes the split-thirteen colour and the other global factors of the original triple.
