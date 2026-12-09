# The Gauss product and Bessel-translate identities at a fixed Cartan place

**Status.** Proved identities and a precise boundary of these two proposed inputs. The fixed-place common-unit assertion G12 remains open. No counterexample to G12 and no absolute exceptional-prime bound is asserted.

Let $p>3$, $p\equiv2\bmod3$, $L=\mathbf F_{p^2}$, and fix $\psi:\mathbf F_p\to\mu_p$. Write $\Psi=\psi\circ\operatorname{Tr}$ and let $\chi:L^\times\to\mu_3$ be a nontrivial cubic character. It is trivial on $\mathbf F_p^\times$ and $\chi^p=\chi^{-1}$. Define
$$
 K_\chi(t)=\sum_{Nz=t}\chi(z)\Psi(z),\qquad t\in\mathbf F_p^\times .
$$
These are the same full-shell sums as the fixed rows in [the exact Pries--Ulmer coordinates, §6](2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md). At one fixed nonsquare $D=\beta^2$, $\beta^p=-\beta$, their first row is
$$
 B(s)=K_\chi(Ds^2/4),\qquad s\ne0,                                  \tag{1}
$$
after the one initial choice between $\chi,\chi^{-1}$. The substitution $z=-sr/2$ proves this equality, since $\chi$ is trivial on rational scalars. The second row includes the additional function
$$
 h(r)=r^{(p+1)/2}/\beta\in\{\pm1\},\qquad Nr=D,                     \tag{2}
$$
as in that source. All statements below are integral at the proposed coefficient primes $q\ge2p-1$, $q\equiv\pm1\bmod p$, since $p(p-1)$ is a unit there.

## 1. The Gauss product gives an inverse under convolution in the norm variable

For every multiplicative character $\mu$ of $\mathbf F_p^\times$,
$$
 \sum_t K_\chi(t)\mu(t)=G_L(\chi\mu_N),\qquad
       \mu_N=\mu\circ N .
$$
The character $\chi\mu_N$ is nontrivial: a norm lift is Frobenius invariant, whereas $\chi$ is not. The elementary Gauss reflection identity therefore gives
$$
 G_L(\chi\mu_N)G_L(\chi^{-1}\mu_N^{-1})=p^2.
$$
Indeed for any nontrivial $\alpha$ the substitution $x=uy$ in the product of the two sums yields
$G_L(\alpha)G_L(\alpha^{-1})=|L|\alpha(-1)$, and here $\alpha(-1)=1$.

Multiplicative Fourier inversion gives the exact identity
$$
 \sum_{u\in\mathbf F_p^\times}K_\chi(u)K_{\chi^{-1}}(u/t)
       =p^2\,\mathbf1_{t=1}.                                      \tag{3}
$$
Also $K_{\chi^{-1}}=K_\chi$, by $z\mapsto z^p$. Thus (3) is a unit relation among *all* the norm fibres. It says that the multiplicative-convolution matrix is invertible after inverting $p$. It does not identify its inverse with multiplication of two evaluations at the single norm $Ds^2/4$ in (1). In particular, its left side at $t=1$ still sums over every $u$. Restricting the Mellin calculation to a squareclass inserts a projector into that sum; it does not remove the sum.

There is a second distinction in applying the quadratic Hasse--Davenport identity. The unique quadratic character of $L^\times$ is
$$
                        \eta_L=\eta_p\circ N .
$$
Consequently $K_{\chi\eta_L}(D)=\eta_p(D)K_\chi(D)=-K_\chi(D)$ at a nonsquare shell. This is the same row up to sign. In contrast, (2) restricts to the **nontrivial** quadratic character on the norm-one group $U=\ker N$. Therefore the quadratic-character pair in Hasse--Davenport is not the pair of fixed rows $B,C$.

For precision one can classify an extension of this character of $U$ that is trivial on $\mathbf F_p^\times$. Choose a generator $g$ of $L^\times$. Such a character has value $\zeta_{p+1}^j$ on $g$, and the required restriction is
$$
                 j(p-1)\equiv(p+1)/2\pmod{p+1}.
$$
It exists exactly when $p\equiv3\bmod4$; the two solutions give the two quartic characters of $L^\times$. If $p\equiv1\bmod4$, the obstruction is already $h(-1)=-1$, whereas a central-trivial character takes value one on $-1$. If $p\equiv3\bmod4$, a quartic extension $\xi$ has $\xi(r)^2=\eta_L(r)=-1$ on $Nr=D$, and $\xi(r)/h(r)$ is constant there. In this case the second fixed row can be represented, up to a fixed root of unity and scaling of the shell, by the parameter $\chi\xi$ of order twelve. It is not a second cubic parameter.

## 2. The additive-translate identity, with its exact variable

Put
$$
 b(a)=-p^{-1}K_\chi(-a^{-1})\quad(a\ne0),\qquad b(0)=0 .
$$
Here is a proof of the cubic Fourier identity that uses only finite-field counting, so no unverified new preprint is required.

For $c\ne0$ and $t\in\mathbf F_p$, let
$$
 n_c(t)=\#\{x\in\mathbf F_p:x^3-3cx=ct\}.
$$
Then
$$
 n_c(t)-1=\sum_{\substack{Nz=c\\\operatorname{Tr}z=t}}\chi(z).       \tag{4}
$$
If $t^2-4c$ is a nonsquare, its two roots $z,z^p$ have norm $c$. Cardano's substitution $x=u+c/u$ gives the three rational roots precisely when $z$ is a cube in $L$: choose $u^3=cz$, and $Nu=c$ follows from bijectivity of cubing on $\mathbf F_p$. The three cube-root choices have three distinct rational traces. Conversely a rational root gives such a nonrational $u$ and hence forces $z$ to be a cube. Thus the two sides of (4) are respectively $2$ or $-1$. If $t^2-4c$ is a nonzero square, there is no point on that trace--norm fibre in $L$, and the discriminant of the cubic has nonsquare class $-3(t^2-4c)$, so it has exactly one rational root. Finally, if $t^2=4c$, write $t=2r$, $c=r^2$. The cubic is $(x-2r)(x+r)^2$, with two distinct rational roots; the trace--norm fibre is the singleton $r$, on which $\chi=1$. This proves (4) in every case.

Taking its additive transform yields
$$
                    K_\chi(c)=\sum_x\psi(x^3/c-3x).
$$
In particular the formula for $b(a)$ remains valid at $a=0$ when written as $-p^{-1}\sum_x\psi(-ax^3-3x)$. Additive orthogonality and the unique cube root give
$$
 \widehat b(s)=\sum_a b(a)\psi(-sa)
       =-\psi(3s^{1/3})\quad(s\in\mathbf F_p).                     \tag{5}
$$
Thus the entire circulant matrix $(b(a+h))_{a,h}$ is invertible over the coefficient ring with $p$ inverted: its Fourier eigenvalues are roots of unity times a sign. Over the complex numbers its translates are orthonormal.

The new source is Caiwu Gu, *Orthogonality of translates of cuspidal Bessel functions on $\mathrm{GL}_2(\mathbf F_q)$*, [hexagon:2612.00561v1](https://hexagonmath.org/pdf/2612.00561v1), 6 December 2026, §§1 and 5.1. It uses this inverse-norm variable $a$; its author page describes incomplete human checking of other sections. Equation (5) has just been proved here, and none of that paper's necessity classification or later arguments is used.

For the original fixed row (1), the variable is exactly
$$
                      B(s)=-p\,b\!\left(-4/(Ds^2)\right).          \tag{6}
$$
Additive translation of the argument of $b$ changes the inverse norm. It does not keep the original $\beta$, coefficient place and prescribed Fourier evaluation while supplying an additional entry of $C(s)$. Moreover, even an invertible whole matrix can have two prescribed entries equal to zero at a residue place. Its determinant alone is therefore not the missing assertion about the two prescribed rows. At the allowed $q$, Frobenius acts as $s\mapsto\pm s$ on $\mu_p$; it does not generate the additive shifts of the inverse-norm parameter.

The unchanged pointwise task is to prove that $(B(s),C(s))$ is the unit ideal at every allowed common coefficient place, or to replace it by another input applying to the same original curve. The identities (3) and (5) supply global inverse matrices, and the quadratic twist in the Gauss formula supplies only a constant on a fixed shell. None supplies the additional fixed-place relation needed for that task.
