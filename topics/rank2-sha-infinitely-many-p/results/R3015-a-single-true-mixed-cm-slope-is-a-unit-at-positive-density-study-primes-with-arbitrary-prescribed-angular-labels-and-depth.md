# R3015 — A single true mixed CM slope is a unit at positive-density study primes with arbitrary prescribed angular labels and depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-true-mixed-cm-slope-is-a-unit-at-positive-density-study-primes-with-arbitrary-prescribed-angular-labels-and-depth.md)。以下保留全部证明正文。

# A single true mixed CM slope is a unit at positive-density study primes with arbitrary prescribed angular labels and depth

Use $A,B,C$ and the complete mixed table $T_j=q\operatorname{Tr}(b\sigma^j c)$ on the full ring class group $D_q=\mathbf F_q^\times/\mu_3$ of [the fixed-slope weight-two comparison](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md). At a split prime $q$ write $t_q(\alpha)$ for the label of $\alpha/\bar\alpha$. There are two fixed distinct split prime ideals of $K=\mathbf Q(\sqrt{-3})$, with generators $\alpha,\beta$, one fixed choice $e_0\in\{0,1\}$ and a fixed scalar $d\gamma$, with $d$ an ordinary positive integer and $\gamma=1$ or $\sqrt{-3}$, giving the actual integer
$$
 \begin{split}
     S_j &=T_j+e_0\sqrt{-3}\,(T_{j+t_q(\beta)}-T_{j-t_q(\beta)}),\\
     Y(q)&=d\gamma\bigl(S_{t_q(\alpha)}-S_{-t_q(\alpha)}\bigr).
 \end{split}                                                            \tag{1}
$$
The full first-moment denominator of this table is the original one at every eligible study prime: its fixed translation operator has augmentation one. There is a positive-density set of study primes $p$ with the following property. For every $a\ge1$ and every pair of prescribed residues $x,y\in\mathbf Z/p^a$, a positive-density set of good split regular conductors $q\equiv1\bmod p^a$ satisfies
$$
     Y(q)\not\equiv0\bmod p,\qquad
     \ell_q(t_q(\alpha))=x,\qquad \ell_q(t_q(\beta))=y .                \tag{2}
$$
Here $\ell_q$ takes a quotient of $D_q$ of order $p^a$. The coordinate is taken at the selected primes over $q$ with the fixed Kummer orientation specified below; changing the primitive root multiplies both prescribed labels by the same unit. The study primes can be chosen ordinary. The statement concerns a fixed entry difference on the full group. At a smaller angular quotient, projection sums additional entries over the kernel.

## A fixed witness and a common weight-two system

The fixed-slope theorem provides an actual short split witness $q_0$ and slopes for which $Y(q_0)\ne0$. We explain how to choose the slopes with the prime support claimed here. Over $q_0$ the split Chinese remainder theorem gives invertible residue classes inducing any two specified directional labels, including the generator needed in the nonzero odd-part argument. Prescribe those classes modulo $q_0\mathcal O_K$ and use degree-one primes in the corresponding ray classes to choose the generators $\alpha,\beta$. The degree-one prime ideals may be chosen over different rational primes, avoiding all old places and $q_0$. The integer $e_0$ and these two classes then give the same nonzero reading at the witness. The old rational denominator clearing is independent of the choice of their prime norms.

By the fixed weight-two comparison there are fixed normalized weight-two eigenforms $f_i$ and algebraic constants $k_i$ such that
$$
                         Y(q)=\sum_i k_i a_q(f_i)                        \tag{3}
$$
at the good split primes under consideration, including $q_0$. Take a fixed abelian variety $J/\mathbf Q$ given by the product of a modular Jacobian realizing all these good systems and the curves $A,B,C$. Products of several such Jacobians work as well. The good eigenvalues in (3) are traces on Hecke components of its Tate representation, in the convention of arithmetic Frobenius on the Tate module. In particular a *single common scalar* on this Tate module scales every trace in (3) by that scalar. Take a fixed finite Galois field $L/\mathbf Q$ containing $K$ and all the finite old marking fields whose restrictions are to be held fixed. Enlarge it to include the coefficient fields if desired. The witness prime need only be good for $J$ and the good trace formulas; if some intermediately chosen coefficient field ramifies at $q_0$, one may use an arbitrary unramified Frobenius lift on $J$ and retain its restriction to that field.

We use the uniform homothety theorem for abelian varieties over a number field. For all sufficiently large $p$ the image of $G_L$ on $T_pJ$ contains $u^C I$ for every $u\in\mathbf Z_p^\times$, with one fixed $C\ge1$ independent of $p$. For example, [Lombardo, Theorem 4 (3),(5)](https://arpi.unipi.it/retrieve/e0d6c92c-5894-fcf8-e053-d805fe0aa794/RootsOfUnityAndTorsionPoints.pdf) gives a bounded index in the integral connected group over a further fixed finite field and puts the scalar torus in its center. Intersection with the scalar group gives a uniformly bounded index, and a factorial of that bound works for $C$. These assertions are consequences of Serre's and Wintenberger's image theorems; they do not require the Mumford–Tate conjecture for $J$.

Take $p$ splitting completely in a fixed normal extension containing $K$, the coefficient field for (3), the $2C$-th roots of unity and a $2C$-th root of the rational integer $q_0$. Outside fixed exclusions this is a positive-density set, and there is $z\in\mathbf Z_p^\times$ with $z^{2C}=q_0$. On the joint system take the image of an element of $G_L$ acting as $z^{-C}I$ followed by a fixed arithmetic Frobenius lift at $q_0$. Call the result $s_p$, remembering its action on $L$. Its cyclotomic multiplier is $z^{-2C}q_0=1$ exactly. Its fixed reading in (3) is $z^{-C}Y(q_0)$, a $p$-unit after removing the prime divisors of the fixed nonzero integer $Y(q_0)$ and old denominators. It fixes $K$. Its two eigenvalues on each of $A,B,C$ have no residual eigenvalue one for all sufficiently large $p$. Indeed their product is one, and an eigenvalue one would imply $a_{q_0}(W)^2=4q_0\bmod p$ for the corresponding $W$. These three rational integer differences are nonzero since $q_0$ is prime and the traces are rational integers. Thus any auxiliary Frobenius agreeing with these data modulo $p^a$ is regular, has the desired unit reading and fixes $\mu_{p^a}$.

## Prescribing the actual positions of the fixed slopes

Put $m=p^a$, $u_1=\alpha/\bar\alpha$, $u_2=\beta/\bar\beta$. Over $L(\mu_m)$ their Kummer extension by $m$th roots has group $(\mathbf Z/m)^2$. Indeed at a prime above the fixed ideal $(\alpha)$ only $u_1$ has nonzero valuation, and that valuation is a fixed ramification index prime to all sufficiently large $p$; the corresponding statement holds at $(\beta)$. The cyclotomic part is unramified at these fixed primes. This proves the asserted independence at the full depth.

Let $D=L(J[m])$ and $R=L(\mu_m,u_1^{1/m},u_2^{1/m})$. All containments of cyclotomic fields used here follow, for example, from the elliptic curve factor in $J$. Then
$$
                            D\cap R=L(\mu_m).                             \tag{4}
$$
Choose a common scalar $w^C I$ in the image of $G_L$ with $w^{2C}\not\equiv1\bmod p$, which exists for $p>2C+1$. In $D/L$ it is central and therefore acts trivially by conjugation on the group of the intersection over $L(\mu_m)$. In $R/L$ its lift conjugates every Kummer translation by $w^{2C}$, because the two radicands are fixed in $L$ and its cyclotomic multiplier is $w^{2C}$. The action on the common quotient is both actions. Since $w^{2C}-1$ is a $p$-unit, this quotient is trivial. This proves (4) without an independence assumption on the residual modular representations.

The restriction of $s_p$ to $L(\mu_m)$ fixes $K$ and the $m$th roots of unity. Its lifts in $R$ therefore allow arbitrary specified Kummer exponents on $u_1^{1/m},u_2^{1/m}$. Equation (4) combines this lift with the prescribed modular and elliptic image in $D$. Both fields are normal over $\mathbf Q$: conjugation on $K$ inverts the two radicands and fixes their pairs of radicals as a field. Chebotarev supplies a positive-density set of rational primes with a choice of place realizing the specified Frobenius. The exponent defined by $u^{(q-1)/m}\bmod\mathfrak q$ in the chosen $\mu_m$ coordinate is the Kummer Frobenius exponent at that place. It is precisely the angular quotient on the split residue $u=\alpha/\bar\alpha$ or $\beta/\bar\beta$, since $p>3$ kills the old unit group. This proves (2).

In particular the same nonzero full-table difference can be placed with the two selected slopes in any chosen $p^a$-classes, including the zero classes. Its unit value does not by itself evaluate the complete weighted sum of all classes that gives the original usual-primary criterion.
