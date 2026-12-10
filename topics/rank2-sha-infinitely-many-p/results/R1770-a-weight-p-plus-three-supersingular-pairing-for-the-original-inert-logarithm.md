# R1770 — A weight p plus three supersingular pairing for the original inert logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-weight-p-plus-three-supersingular-pairing-for-the-original-inert-logarithm.md)。以下保留全部证明正文。

# A weight p plus three supersingular pairing for the original inert logarithm

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$ and $E:y^2=x^3+225$. Use the **integer** weights $w_c(\alpha,\beta)$ of the [multiplicative Eichler coefficients](../notes/2026-12-10-the-complete-eichler-primitive-and-a-fixed-cm-frobenius-encoding-of-the-original-multiplicative-coefficients.md), with all old projections. Thus on their old support these are the cleared evaluations of the inverse of the quaternion $Q(\alpha,\beta)/c$ on $C\otimes B-B\otimes C$, divided by $\delta$. They are functions of the two residues modulo the fixed old modulus $180$, zero outside the support. In the theta formulas use the periodic weight also when a variable is zero. We show why these extra terms have no effect.

For every sufficiently large inert $p$ the following test uses a form $M_c$ of weight $p+3$ on a **fixed** modular curve and its values on the simple supersingular divisor. In its Fourier expansion at infinity it uses just fixed algebraic products evaluated by the Fermat homomorphism at $p$. In particular only indices of size $O(p)$ are necessary to recover this input.

For $a\in\mathcal O/180$ put
$$
 g_a=\sum_{\alpha\equiv a} q^{N\alpha},\qquad
 h_a=\sum_{\alpha\equiv a}
          \frac{\alpha^{p+1}-\bar\alpha^{p+1}}p q^{N\alpha}.
$$
Work over $k=\overline{\mathbf F}_p$, reducing these forms after performing the indicated division. Define
$$
                     M_c=\sum_{a,b}w_c(a,b)(h_a g_b+g_a h_b).
$$
Take a fixed sufficiently divisible principal level including the theta level and the fixed level of [the tame CM component](R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md). Work on the smooth connected compact modular curve $X$ with a chosen cusp at infinity. Use the Hodge line $\mathcal L$ and Kodaira–Spencer normalization $\mathcal L^2=\Omega_X^1(\log\text{ cusps})$ taking the square of the Tate frame to $dq/q$. Let $A$ be the Hasse invariant of weight $p-1$. Along $A=0$ its derivative $A'$ has weight $p+1$. Write $\mathcal C$ for Cartier on differentials.

For any holomorphic differential $\phi$ killed by $\mathcal C$ form the scalar
$$
          \boxed{\qquad
           \mathcal B_{p,c}(\phi)=\sum_{A(x)=0}
                      \frac{M_c(x)\phi(x)^p}{A'(x)^3}.
                  \qquad}                                         \tag{1}
$$
The weights cancel, so every summand is independent of frame. Write $u_{n,c}$ for the fixed norm-one product of (3) in the multiplicative Eichler proof. Then
$$
 \begin{split}
 \mathcal B_{p,c}(\phi)=0\text{ for every such }\phi
 \quad\Longleftrightarrow\quad
      \log_p(u_{p^2n,c}/u_{n,c/p})\in p^2\mathcal O_{K,p}
                        \quad(n\ge1).                             \tag{2}
 \end{split}
$$
Thus a single nonzero sum suffices for finiteness of the entire usual $\Sha(E/\mathbf Q)[p^\infty]$. This tests the first precision in all the products of the selected row. It does not require forming the indices $p^2 n$ to evaluate the left side, and a vanishing sum at this precision need not imply vanishing at higher precision.

## A differential with the prescribed second Cartier image

The forms $g_a,h_a$ have weights $1,p+2$ by the binary harmonic theta transformation. Indeed take the lattice $180\mathcal O$ with quadratic form $N$ and use its dual classes represented by $a$. The polynomials $1$ and $(z^{p+1}-\bar z^{p+1})/p$ are homogeneous harmonic. The transformation is the vector-valued Poisson formula in [Müller, pp. 1–2](https://arxiv.org/pdf/2407.01205), with the Weil representation of this fixed even lattice, trivial on a fixed principal congruence subgroup. The positive-degree theta series are cuspidal because at every cusp the constant terms are evaluations at zero. Since $\alpha^p\equiv\bar\alpha\bmod p$, every displayed divided coefficient is integral at $p$. This gives integral forms on the smooth model by the expansion principle. Equivalently the generic point of the irreducible special fiber detects any vertical pole, which an integral expansion at a smooth cusp rules out. No varying level at $p$ is used. The usual simple-zero assertion for $A$ follows also on the étale Legendre chart with extra level two. The Hasse polynomial there, up to a unit, is $\sum_j\binom{(p-1)/2}j^2 t^j$ by extracting degree $p-1$ in $(x(x-1)(x-t))^{(p-1)/2}$. It is nonzero at $0,1$ and satisfies the Gauss equation with top coefficient $t(1-t)$. A repeated root away from these points would force every Taylor coefficient to vanish by that equation since the degree is less than $p$.

Use the characteristic-$p$ theta derivation on a form $f$ of weight $r$. In a local frame it is
$$
                         \theta f=A\,df+r f\,dA                     \tag{3}
$$
using Kodaira–Spencer on differentials. This has weight $r+p+1$ because the derivatives of the frame cancel in characteristic $p$. Its expansion is $q\,d/dq$ since the Hasse expansion is one. In particular it restricts to $r A' f$ at the supersingular points. Set
$$
    P_c=\sum_{a,b}w_c(a,b)
            \big((\theta^{p-2}h_a)g_b+g_a(\theta^{p-2}h_b)\big),
       \qquad \omega_c=P_c/A^{p+1} .
$$
The first weight is $p^2+1$, so $\omega_c$ is a differential with poles only at $A=0$. By (3) the successive weights of $h_a$ in the restriction run through $2,3,\ldots,p-1$ modulo $p$. Wilson's theorem gives
$$
                         P_c|_{A=0}=-(A')^{p-2}M_c|_{A=0}.         \tag{4}
$$

At an inert unit $\alpha$, letting $u=\alpha/\bar\alpha$, we have
$$
   \frac{\alpha^{p+1}-\bar\alpha^{p+1}}p
      \equiv N\alpha\,\frac{\log_p u}p\pmod p
$$
by $u^{p+1}\equiv1\bmod p$ and $\bar\alpha^{p+1}\equiv N\alpha\bmod p$. Thus $\theta^{p-2}$ cancels the norm on the unit terms. At a total index divisible by $p$ both variables are units or both are divisible by $p$. The latter terms, including any possible zero variables, contribute zero after theta differentiation. The two unit terms combine by additivity of the logarithm. Consequently
$$
                  [q^{p^2 n}]P_c
               = \overline{\log_p(u_{p^2 n,c}/u_{n,c/p})/p}
                       \quad (n\ge1),                              \tag{5}
$$
where the bar on the right denotes reduction. This uses the exact removal of the jointly divisible pairs as in (4) of the multiplicative Eichler proof. At other indices no identification of $P_c$ with the full logarithm is necessary. The same unit calculation before differentiating shows that through indices $n<p^2$ the coefficients of $M_c$ are the reductions of
$$
 \frac1p\log_p
   \prod_{N\alpha+N\beta=n}
       \left( (\alpha/\bar\alpha)^{N\alpha}
                (\beta/\bar\beta)^{N\beta}\right)^{w_c(\alpha,\beta)} ,
                                                                    \tag{6}
$$
with zero-variable factors defined to be one. A nonzero variable of norm below $p^2$ is a unit. By the degree of the line $\mathcal L^{p+3}$, the coefficients of (6) through a fixed constant times $p$ determine $M_c$ for sufficiently large $p$. Indeed vanishing to greater order than the degree forces a section to vanish.

Put $\eta=\mathcal C\omega_c$ and $\tau=\mathcal C\eta$. The local Cartier formula gives the expansion of $\tau$ by retaining the indices in (5) and taking $p^2$-th roots. This holds also at a cusp of fixed width $e$ by writing $q=t^e$ with $p\nmid e$. These roots fix the coefficients in $\mathbf F_{p^2}$. In particular $\tau$ is **holomorphic** and belongs to the fixed tame CM subspace. To see the latter assertion, in the notation of the tame CM calculation the expansion (5) is a nonzero constant multiple of the reduction of $U_p^2 S_c$, with constant $2\log_p g_p/p$ for $g_p=(1+p\delta)/(1-p\delta)$. At $L=2$ that calculation gives $U_p^2S_c\equiv M_{2,c}=E_{2,c}\bmod p$ on the entire expansion, and (7) there puts $E_{2,c}$ in the fixed weight-two cuspidal space with CM by $K$. The integral expansion gives the same assertion on reduction after discarding fixed denominator primes in a basis of this space. Equality of expansions identifies the meromorphic differentials on $X$. This use of the second Cartier image is important. The first need not be holomorphic. Since local residues pass through Cartier by taking $p$-th roots, $\eta$ has zero residues everywhere.

## The principal parts and the cubic denominator

For a holomorphic $\phi$ killed by Cartier choose a rational function $H$ with $dH=\phi$. Such a function exists by the kernel criterion for Cartier, obtained by using a separating element as a $p$-basis of the function field. At every point the polar part of $H$ is a $p$-th power $L_x^p$ since $dH$ is regular. The finite collection of principal parts $L_x$ defines a class $v$ in $H^1(X,\mathcal O_X)$ killed by absolute Frobenius. Conversely **every** class killed by Frobenius occurs in this way. Represent it by finitely many principal parts using the principal-parts resolution. Their $p$-th powers form a coboundary, hence are the polar parts of some rational $H$, and $dH$ is regular and killed by Cartier. Changing $H$ by a $p$-th power does not change the class.

At a supersingular point choose a local frame for $\mathcal L$, and use the local expression $s=A$ in this frame as parameter. Then $ds=A'$ times the square of the frame at the point. By (4) the coefficient of $s^{-p-1}ds$ in $\omega_c$ is $-(A')^{p-3}M_c$. Hence $\eta$ has at most a double pole there with double coefficient $b_x$ given by
$$
                              b_x^p=-A'(x)^{p-3} M_c(x).
$$
The residue theorem on $H\eta$ now gives
$$
            \langle v,\tau\rangle^p
                   =-\sum_{A(x)=0} b_x\,\phi(x)/A'(x)
$$
using the principal-parts residue convention for Serre duality. In detail the polar part contributes $\operatorname{res}(L_x^p\eta)=\operatorname{res}(L_x\tau)^p$ and the regular part contributes only its linear coefficient times $b_x$, since $\eta$ has no residue. Raising the identity to the $p$-th power yields
$$
                          \langle v,\tau\rangle^{p^2}
                                    =\mathcal B_{p,c}(\phi).         \tag{7}
$$
The cubic denominator therefore uses the genuine derivative of the Hasse invariant, with no choice of scale depending on a supersingular point.

By Cartier–Frobenius duality the annihilator of the kernel of Frobenius is the Cartier image on holomorphic differentials. This image meets the indicated fixed CM summand in zero for all sufficiently large inert $p$. Here are details of this last step. At fixed level the CM newforms in question and their degeneracies are carried by the CM factor of the modular Jacobian, with all coefficient conjugates included. This follows from the newform decomposition on the fixed tame level, pulled up to the principal level. One can use a common $\Gamma_1$ level for those weight-two forms. The pullback of its Jacobian is an isogeny onto its image since pullback followed by norm is the degree. Choose an isogeny decomposition with a complement once in characteristic zero. After a finite field extension and omission of fixed primes it induces the direct sum decomposition on differentials also in the special fibers, preserved by Cartier by functoriality. On the whole indicated factor Cartier is zero. Indeed in every newform expansion $a_{pn}=a_p a_n-p\epsilon(p)a_{n/p}$ with the nonintegral index interpreted as zero, and $a_p=0$ by inertness. The same vanishing modulo $p$ holds after each fixed degeneracy and for each conjugate. A fixed basis stays a basis after the finite exclusions, by one nonzero coefficient minor. Thus no other summand can supply a nonzero Cartier image in this one. This proves that the left side of (2) is equivalent to $\tau=0$, and (5) proves (2).

Finally if the original usual primary were infinite, (5) of the multiplicative Eichler proof would give the right side of (2) for each $c$, including all $p$-divisible $n$. The resulting necessary vanishing is a sum on a fixed modular curve involving a weight linear in $p$ and fixed-product logarithms of linear index. Nonvanishing of these complete sums for infinitely many inert primes remains open.
