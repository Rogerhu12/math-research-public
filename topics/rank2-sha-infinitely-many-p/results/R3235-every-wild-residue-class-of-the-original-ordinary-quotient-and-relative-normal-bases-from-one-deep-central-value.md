# R3235 — Every wild residue class of the original ordinary quotient and relative normal bases from one deep central value

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-wild-residue-class-of-the-original-ordinary-quotient-and-relative-normal-bases-from-one-deep-central-value.md)。以下保留全部证明正文。

# Every wild residue class of the original ordinary quotient and relative normal bases from one deep central value

Fix a sufficiently large split prime $p$ on the old strong ray for $A=E_{225}$ and $C=E_{25}$. Let $Q(T)=J_B(T,0)/J_C(T,0)$ be the genuine ordinary point quotient in the native anticyclotomic variable. Over $\mathbf C_p(X,\log X)$ the family
$$
                    Q(\xi X^k-1),\qquad
        k\in\mathbf Z_{>0},\quad \xi\in\mu_{p^\infty},                \tag{1}
$$
is algebraically independent for distinct pairs $(k,\xi)$. In particular, at each fixed depth the restrictions of the actual quotient measure to **all** residue classes of $\mathbf Z_p$ have algebraically independent Mellin transforms. For a fixed integer $d\ge1$ and all sufficiently large $h$ the actual primitive central quotient $Q(\zeta_{p^h}-1)$ is a normal basis generator of
$$
      L(\mu_{p^h})/L(\mu_{p^{h-d}}),                                   \tag{2}
$$
where $L$ is the completed unramified coefficient field. Its stabilizer in the full $p$-Sylow subgroup of $\operatorname{Gal}(L(\mu_{p^h})/L)$ is eventually trivial.

The [distinct positive-weight theorem](../notes/2026-12-13-distinct-polynomial-weights-of-the-original-hermite-quotient-and-the-genuine-ordinary-point-function-satisfy-no-algebraic-recurrence.md) gives the different slopes with trivial wild translate. The [inert physical ratio](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md) has an earlier same-slope finite-translation theorem. Here the ratio is the original **ordinary** one, both studied curves occur in its square, and the auxiliary Frobenius classes distinguish the finite translates even within each fixed slope. The assertions are in characteristic zero.

## Simultaneous global specializations

Fix a finite list $(k_i,\xi_i)$ from (1), and let $\chi_i$ be the finite anticyclotomic character corresponding to $\xi_i$ under the native generator $\gamma=1+p$. A simultaneous inversion of all ideal characters just permutes the allowed characters. For sufficiently divisible positive $n$, on one progression $M\mid n$ with $p-1\mid M$ and the old exponents absorbed, put
$$
                Y_i(n)=Q(\xi_i\gamma^{k_i n}-1)^2.
$$
These are algebraic numbers. In the chosen CM type they are the ratios, up to the common fixed nonzero constant, of the primitive central Hecke values of the two characters
$$
           \psi_D(\psi_D/\bar\psi_D)^{k_i n}\chi_i,\qquad D=A,C,
$$
in algebraic weight-one normalization, or the corresponding unitary central values after dividing by the square root of the ideal norm. Indeed use the [identity of the original square with the quotient of the two Katz series](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md) and primitive Katz interpolation. The sixth-power divisibility makes the angular power common to $A,C$. The local inducing characters at the split study pair agree in the two rows. Thus at a ramified $\chi_i$ the local epsilon, the conductor power and the additive character cancel in the ratio, and at the trivial character both ordinary Euler factors cancel. The fixed old places are nonsplit, and the odd-order anticyclotomic character unramified there is trivial on their Frobenius. The common infinity type and the use of the same period pair cancel all weight-dependent period and gamma powers. These are the local factors of [Hsieh, (4.16) and Proposition 4.9](https://arxiv.org/pdf/1112.1574). The reference Katz branch is a unit. The numerator in each row is nonzero at all but finitely many such $n$: its bounded series is nonzero, and the translated parametrization on $n\in\mathbf Z_p$ is a nonconstant analytic map into its disk. The resulting nonzero restricted analytic function has only finitely many zeros.

Choose now a variable large split auxiliary $\ell=\pi\bar\pi$ prime to $Mp$ and the conductors. Fix the embedding at $(\pi)$ and write $z=\pi/\bar\pi$ so $v_\pi(z)=1$. Choose the prime generator in an old ray with fixed distinct $\eta_D=\psi_D((\pi))/\pi\in\mu_6$; such a ray exists since $A/C$ is the nontrivial cubic twist. We may independently prescribe the class $c$ of $(\pi)$ in the finite anticyclotomic group through which all the $\chi_i$ factor. Indeed one prescribes the ratio of the two unit components at the split $p$ by CRT and the old generator class separately; the old and $p$-power moduli are coprime, and the class number of $K=\mathbf Q(\sqrt{-3})$ is one. The prime ideal theorem on each resulting fixed ray gives $\gg_{c,p}H/\log H$ degree-one prime generators of norm in $(H,2H]$. Write $\rho_i=\chi_i(c)$ for this choice.

At the auxiliary prime, with the tame weight class fixed, there is a meromorphic function of the $\ell$-adic weight, regular near every sample used below, such that
$$
       Y_i(n)=Z_{\ell,i}(n)
                 \left(\frac{1-\eta_C\rho_i z^{k_i n}/\bar\pi}
                            {1-\eta_A\rho_i z^{k_i n}/\bar\pi}\right)^2.       \tag{3}
$$
To check the factors, at $\pi$ the divided Frobenius value of the weight character equals $\eta_D\rho_i z^{k_i n}/\bar\pi$. The inverse value at $\bar\pi$ agrees with it by conjugate self-duality. Ordinary interpolation in the auxiliary variable gives the square of one minus that value. The two fixed prime-to-$\ell$ twists here are permitted branches of the same Katz measure construction, with $p$ in the fixed tame modulus for nontrivial $\chi_i$; common local factors cancel between $A,C$. For a trivial $\chi_i$ take its primitive prime-to-$\ell$ modulus instead. The denominator at each sample is nonzero, by the study-prime reference and the nonzero auxiliary Euler factors; the latter also follows from $|z|=1$ and $|\bar\pi|=\sqrt\ell$ at the complex place. This proves (3), allowing the common simultaneous inversion of the finite character convention. In particular the same global $Y_i(n)$ can be used as the auxiliary prime varies.

## Removing the auxiliary Euler term

Suppose a polynomial $F$ over $\overline{\mathbf Q}$ satisfies
$$
                F(n,\gamma^n,Y_1(n),\ldots,Y_m(n))=0
$$
on the tail of the fixed progression. Fix a sufficiently large sample $n_0$ there, so all the $Y_i(n_0)$ are nonzero. For a chosen auxiliary prime fix the residue of $n$ modulo $\ell-1$ at $n_0$. On a small $\ell$-adic ball about $n_0$ the other factors in (3) and the coefficient arguments extend analytically, since $\gamma$ is an $\ell$-unit after excluding finitely many primes. Replace $z^n$ in (3) by one indeterminate $U$, then clear denominators. The resulting polynomial in $U$ with analytic coefficients on the ball vanishes identically. Indeed for every point of the ball choose positive $n$ tending to it $\ell$-adically and to infinity at the real place, still in the prescribed progression and residue class. This is possible since $\ell\nmid M(\ell-1)$. At the original substituted values $U=z^n$ one has $U\to0$. Taking limits gives vanishing of the constant coefficient throughout the ball; division by $U$ and induction eliminate all coefficients. At $n_0$, normalize each rational expression to its actual value $Y_i=Y_i(n_0)$ at $U_0=z^{n_0}$. The resulting identity in $U$ now has algebraic coefficients and can be read at the complex place.

Take its logarithmic parameter derivative $U\,d/dU$ at $U_0$. With $F_i=\partial F/\partial Y_i$ evaluated at $(n_0,\gamma^{n_0},Y_1,\ldots,Y_m)$, this gives
$$
 0=\sum_i 2 k_iY_i F_i
       \left(\frac{\eta_A\rho_i U_0^{k_i}}{\bar\pi-\eta_A\rho_i U_0^{k_i}}
            -\frac{\eta_C\rho_i U_0^{k_i}}{\bar\pi-\eta_C\rho_i U_0^{k_i}}
       \right).
$$
The $Y_i,F_i$ do not depend on $\pi$. Multiply by $\bar\pi$ and use $|U_0|=1$ and $\eta_A\ne\eta_C$. The fixed polynomial
$$
      H_c(Z)=\sum_i k_iY_i F_i\,\chi_i(c)\,Z^{k_i n_0}
$$
has $|H_c(\pi/\bar\pi)|=O_{n_0,p,F}(\ell^{-1/2})$ on every prime generator of the chosen ray. This forces $H_c$ identically zero: if its degree is $D>0$, its values of this size on the circle lie within $O(H^{-1/(2D)})$ of one of its roots at norms $(H,2H]$. The corresponding finitely many sectors for $\pi$ contain $O(H^{1-1/(2D)}+\sqrt H+1)$ lattice points by an area and boundary estimate, contradicting the ray prime count. A nonzero constant is excluded directly.

At each fixed slope $k$ the coefficient equation holds for **all** wild classes $c$. Distinct pairs of this slope have distinct characters. Finite character orthogonality gives $kY_i F_i=0$ for every $i$, hence $F_i=0$ at every sufficiently large sample. Apply the argument to successive partial derivatives. Any relation of minimal positive degree in the $Y_i$ is impossible; at degree zero the independent exponential-polynomial sequences $n^s(\gamma^j)^n$ have no relation on a tail of the progression. Thus all monomials in the squares and the two base arguments are independent over $\overline{\mathbf Q}$. Every finite list of them has a nonzero algebraic minor, so the same independence holds after extending coefficients to $\mathbf C_p$. Evaluating at $X=\gamma^n$ replaces $\log X$ by the nonzero scalar multiple $n\log\gamma$, proving the assertion over $\mathbf C_p(X,\log X)$. Independence of the squares gives that of the unsquared entries.

## Residue classes and normal bases

Write the bounded Mellin measure for $Q$ as $\mu$, in the exponent coordinate $\mathbf Z_p$. For $a\bmod p^d$ its restricted transform is
$$
    \int_{a+p^d\mathbf Z_p} X^x\,d\mu(x)
             =p^{-d}\sum_{\xi\in\mu_{p^d}}\xi^{-a}Q(\xi X-1).
$$
This invertible linear change of the $k=1$ translates proves their algebraic independence and in particular that every restriction is nonzero. Transfer each restriction by $x=a+p^d y$ to a bounded measure in $y$, of transform $Q_a(T)$. Its coefficients are in the original unramified integer ring. Thus
$$
       Q(X-1)=\sum_{a=0}^{p^d-1}X^a Q_a(X^{p^d}-1),
                \qquad Q_a\ne0\ \text{for every }a.                    \tag{4}
$$
In a discretely valued coefficient base a nonzero bounded series has finitely many zeros of $p$-power cyclotomic order, by dividing out its coefficient content and applying Weierstrass preparation. Consequently every $Q_a(\zeta_{p^{h-d}}-1)$ is nonzero simultaneously once $h$ is sufficiently large depending on $p,d$.

For $h\ge2d$ the order-$p^d$ relative subgroup sends $\zeta=\zeta_{p^h}$ to $\zeta\xi$ for all $\xi\in\mu_{p^d}$, while fixing that group of scalars in the lower field. Fourier transformation of the $p^d$ conjugates of $Q(\zeta-1)$ over the lower field gives, up to $p^d$, the elements $\zeta^aQ_a(\zeta^{p^d}-1)$. All lower-field factors are nonzero and $1,\zeta,\ldots,\zeta^{p^d-1}$ are the power basis of the extension of degree $p^d$. Thus (2) holds. Taking $d=1$ excludes the unique subgroup of order $p$ from the stabilizer; every nontrivial subgroup of the cyclic $p$-Sylow contains it. These are assertions about the actual ordinary primitive quotient, with no generic linear combination of its conjugates. They do not force its first Taylor coefficient at the trivial character to be nonzero.
