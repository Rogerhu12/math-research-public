# The affine Artin quotient of the fixed division point and its two rational critical values

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $R=(-6,3)$. For a sufficiently large inert prime $p$, write $F=K_p$, $\mathcal O=\mathcal O_F$, $q=p^2$ and $S_n=\mathcal O/p^n$. Put $V_j=K(E[p^j])$, choose $[p^n]R_n=R$ compatibly, and put $Y_n=K(R_n)$. Choose the $R_n$ real at our complex embedding, which is possible since multiplication by an odd integer is surjective on the real elliptic curve. The resulting fields have the same $K$-isomorphism classes as for an arbitrary branch. The marked CM basis gives $T_pE=\mathcal O(\alpha)$. Let $\phi$ be the CM ideal character with $(\phi(\mathfrak l))=\mathfrak l$ and arithmetic Frobenius action $\phi(\mathfrak l)$ on the marked Tate module at good primes away from $p$. At the good inert ideal $(p)$ we have $\phi((p))=-p$.

Use primitive Hecke $L$-functions, and write $L_B(s)$ for the function of $\bar\phi^2\circ N_{B/K}$ over $B$. Set
$$
 A_n(s)=\frac{L_{Y_n}(s)}
                  {L_K(s)\prod_{j=1}^n L_{V_j}(s)},\qquad
 e=e_p(R),\quad m=\max(0,n-e),\quad c_m=\frac{q^m-1}{q-1}.
$$
Here $e$ is the local $p$-divisibility depth of $R$ as in [the fixed-point Selmer construction](2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md). We prove
$$
 A_n(1),A_n(2)\in\mathbf Q_{>0},\qquad
                    A_n(1)=p^{2c_m}A_n(2).                         \tag{1}
$$
Its prime-to-$p$ ideal Dirichlet series has every nonconstant coefficient in $p^2\mathcal O$. At every layer infinitely many prime-ideal coefficients have valuation exactly two. Writing $A_n^{(p)}$ for the quotient with the factor at $p$ omitted, for every fixed $\epsilon>0$ one also has
$$
 \sup_{n\ge1,\ \Re s\ge2+\epsilon}
           |\log A_n^{(p)}(s)|\ll_{\epsilon}p^{-2\epsilon}.           \tag{2}
$$
The logarithm is given by the convergent logarithms of the Euler products. Formula (1) compares two valuations at the study prime. An upper bound on either valuation would require further arithmetic information.

## The two Galois sets and their integral action

Use the rational Artin representation
$$
 D_n=\mathbf Q[[p^n]^{-1}R]-\mathbf Q[E[p^n]]
$$
in the representation group of $G_{\mathbf Q}$, where each summand is the vector space on the indicated geometric points. Restricted to $G_K$, the first permutation module is the one attached to $Y_n$. The second has one fixed point and one orbit with field $V_j$ for each $1\le j\le n$. Fullness of the affine group $S_n\rtimes S_n^\times$ follows from the fixed-point construction. Induction of Hecke characters now identifies the quotient with $L_K(D_n\otimes\bar\phi^2,s)$, including its ramified local factors.

The integral coefficient module that realizes the strict classes can be read in the first set *before* taking a virtual difference. Namely $\operatorname{Map}(S_n,S_n)(\alpha_n^2)$ is the coinduction from $G_{Y_n}$ of $S_n(\alpha_n^2)$. If $g$ acts on points by $t\mapsto b+at$, on functions it acts by $f(t)\mapsto a^2 f((t-b)/a)$. The affine functions $f(t)=z-ty$ form a free rank-two submodule. Its matrix on $(z,y)$ has rows $(a^2,ab)$ and $(0,a)$, precisely the extension defined by $r_n(g)=gR_n-R_n=b$. Shapiro evaluation at $0$ on compact cochains followed by passage to ordinary cohomology is therefore the specified strict map $F_{R,n}$ of the linked construction. The same description after localization respects the local coboundaries. For the linear action on $E[p^n]$ this rank-two submodule is split. A congruence between the two Euler products by itself gives no comparison of the strict cohomology of these two integral submodules.

There is another useful expression on the *same* fields above and below the fraction bar. Choose any primitive additive character of $S_j$ by composing its trace to $\mathbf Z/p^j$ with a primitive exponential, and write $\chi_j$ for its composition with $r_j|_{G_{V_j}}$. This is a genuine order-$p^j$ character. Fourier decomposition over $\mathbf C$ of the translation action on the first set has one trivial character and, for each $j$, one orbit of the characters of exact order $p^j$. The stabilizer consists of the translations and the linear units congruent to one modulo $p^j$. On the associated character line its action is $\chi_j$, up to taking the inverse, which is in the same orbit. Consequently
$$
 A_n(s)=\prod_{j=1}^n
 \frac{L_{V_j}((\bar\phi^2\circ N_{V_j/K})\chi_j,s)}
      {L_{V_j}((\bar\phi^2\circ N_{V_j/K}),s)}.                     \tag{3}
$$
This is a characteristic-zero decomposition. Integral use of the affine functions above requires no division by the group order.

## Euler factors and their sharp divisibility

At the primes above $2,3,5$, for all sufficiently large $p$, $E(K_{\mathfrak l})$ is $p$-divisible. Indeed it is an extension of a compact pro-residue-characteristic group by a finite group. Thus the whole local affine action has a fixed origin at each layer and is isomorphic to the linear action. All local terms of $D_n$ there cancel, including after twisting by a ramified character.

At a good prime $\mathfrak l\nmid p$, let $(b,a)$ be the affine arithmetic Frobenius on $S_n$. Truncate valuations at $n$ and put $j=v_p(a-1)$, $k=v_p(b)$. A fixed point solves $(1-a)t=b$ and the linear action has $q^j$ fixed points. If $k\ge j$, a translation conjugates the two actions of Frobenius. This works on the entire cyclic group regardless of its order. If $k<j$, in particular $j\ge1$, for $d\ge1$ put $s_d=v_p(d)$. On the $d$-th power the two relevant valuations are $\min(n,j+s_d)$ and $\min(n,k+s_d)$. This follows by lifting $a$ to the principal units of $\mathcal O$ and using $v_p(1+a+\cdots+a^{d-1})=s_d$, with the value $d$ when $a=1$. The trace is therefore
$$
 \operatorname{tr}D_n(g^d)=
 \begin{cases}
  -q^{\min(n,j+s_d)},& k<j,\quad k+s_d<n,\\
  0,&\text{otherwise}.
 \end{cases}                                                        \tag{4}
$$
For $n=1$ the only nontrivial local quotient is $(1-T)^q/(1-T^p)^p$ at a nonzero translation, where $T=\bar\phi(\mathfrak l)^2(N\mathfrak l)^{-s}$. This conjugacy class has density $1/q$ among prime ideals of $K$.

For every nonzero term of (4), $\min(n,j+s_d)\ge s_d+1$. The coefficient $\operatorname{tr}D_n(g^d)/d$ in the local logarithm thus has $p$-valuation at least $2+s_d$. Exponentiation puts the local factor in $1+p^2T\mathbf Z_p[[T]]$. Multiplication gives the asserted congruence on the prime-to-$p$ Dirichlet coefficients. By Chebotarev there are infinitely many Frobenius elements conjugate to $(1,1+p)$ reduced in $S_n\rtimes S_n^\times$. In all layers the coefficient of $T$ is precisely $-q$, proving sharpness.

For (2), the absolute contribution of each prime in the logarithm is at most $C_\epsilon q^j (N\mathfrak l)^{-1-\epsilon}$, since $q^{s_d}\le d^2$. Only primes with $j\ge1$ contribute. Majorize $q^j$ by $\sum_{h=1}^j q^h$. For each such $h$ the distinct generators $\phi(\mathfrak l)$ lie among $1+p^h x$, $0\ne x\in\mathcal O_K$. The planar lattice sum $\sum_{x\ne0}|1+p^h x|^{-2-2\epsilon}$ is $O_\epsilon(p^{-h(2+2\epsilon)})$. Summing $q^h$ times this bound over all $h$ proves (2).

## Different and conductor in every layer

Work over $F$. Put $d=\min(n,e)$, so $n=d+m$. Multiplying $R$ by $\#E(\mathbf F_q)=(p+1)^2$ induces equivariant bijections on its division fibers and preserves the local $p$-divisibility depth. This lets us work in the formal group. Its logarithm identifies the first formal neighborhood over $F$ with $p\mathcal O$. If $m>0$, write the resulting point as $[p^d]R'$ where $t(R')$ is a uniformizer in the formal parameter. With $F_j=F(E[p^j])$, put $d_j=q^{j-1}(q-1)$ for $j\ge1$, and $F_0=F,d_0=1$. The Lubin–Tate torsion field $F_j/F$ is totally ramified of degree $d_j$.

The solutions for the affine set occur in orbits through solutions of $[p^m]Q=R'+T_j$, one for each $0\le j\le d$, where $T_j$ has exact order $p^j$ and $T_0=0$. For $j>0$, $t(T_j)$ is a uniformizer in $F_j$ and $R'$ has larger valuation, so their formal sum is a uniformizer as well. The equation for $Q$ is a unit times a distinguished Eisenstein polynomial of degree $q^m$ over $F_j$ by Weierstrass preparation and the height-two reduction. The field $F(Q)$ contains $T_j$ and therefore $F_j$. Its relative different exponent over $F_j$ is $m q^m d_j$, since the derivative of formal $[p^m]$ is $p^m$ times a unit by invariance of the differential. Each component has degree $q^m d_j$ and is totally ramified. These degrees sum to $q^n$. If $m=0$, a local division point exists, giving exactly the linear set.

For $j\ge1$ the different exponent of $F_j/F$ is $D_j=jd_j-q^{j-1}$. Indeed the primitive torsion polynomial is, up to a unit, the quotient of the series for $[p^j]$ by the series for $[p^{j-1}]$. At a primitive zero the valuation subtracts that of $t([p^{j-1}]T_j)$, which is $q^{j-1}$ in $F_j$. Write $D_0=0$. The sum of the affine discriminant exponents is $q^m\sum_{j=1}^d D_j +m q^n$ by the tower formula. Subtract the linear sum $\sum_{j=1}^n D_j$ and use $\sum_{j=1}^h D_j=hq^h-2(q^h-1)/(q-1)$. The conductor-discriminant formula gives
$$
       a_{(p)}(D_n)=2c_m,\qquad
       A_{n,(p)}(s)=(1-q^{1-s})^m.                                 \tag{5}
$$
For the Euler factor there are $d+1$ affine components versus $n+1$ linear components, all of residue degree one, and $\bar\phi((p))^2=q$. Formula (5) holds also when $m=0$. Taking successive differences in the induced pair (3) shows the conductor exponent of $\chi_j$ at the unique prime of $V_j$ above $p$ is zero for $j\le e$ and $2q^{j-e-1}$ for $j>e$. Indeed in induction the discriminant term for $V_j/F$ cancels between the two one-dimensional characters and the residue degree is one. The characters are unramified at every other finite prime.

## Functional equation, critical values and periods

Let $\mu=\bar\phi^2/N_{K/\mathbf Q}$ be the unitary character. It is locally trivial at $(p)$. Twisting $D_n$ by $\mu$ does not change its global conductor or its root number. At the old ramified places the virtual representation is zero. Elsewhere away from $p$ both are unramified and the rank-zero virtual twist leaves the epsilon factor unchanged, also for an additive character of nonzero conductor. At infinity all the complex gamma terms cancel. The untwisted root number is $+1$, by the functional equations for the quotient of Dedekind zeta functions of our fields. The fields are stable under complex conjugation and transport $\bar\phi^2$ to $\phi^2$, so the dual unitary $L$-quotient agrees with the original. Consequently
$$
                        A_n(s)=(q^{2c_m})^{3/2-s} A_n(3-s).          \tag{6}
$$

Over each constituent field $B$ the Hecke $L$-function is nonzero at $s=2$. Indeed $\mu_B=\mu\circ N_{B/K}$ and $\mu_B^2$ have nontrivial archimedean angular type. At $\sigma>1$, apply $3+4\cos t+\cos(2t)\ge0$ to the logarithms of the Euler products for $\zeta_B(\sigma)^3|L_B(\mu_B,\sigma)|^4|L_B(\mu_B^2,\sigma)|$. Omitting finitely many ramified factors changes the limit test only by bounded positive units at $\sigma=1$. A zero of $L_B(\mu_B,1)$ would contradict the lower bound since $\zeta_B$ has only a simple pole and $L_B(\mu_B^2,s)$ is holomorphic at one. The Euler quotient is real, nonzero, and tends to one along the real line to the right of two. It follows that $A_n(2)>0$ and (6) gives the same assertion at one.

The rationality in (1) uses the full coefficient-field statement of [Kufner, Theorem 7.5](https://arxiv.org/pdf/2406.06148#page=34). Here are the period details. Let $M$ be the restriction from $K$ to $\mathbf Q$ of the Hecke motive for $\bar\phi^2$, with coefficient field $K$. For each critical integer $i=1,2$, and each embedding of the coefficient field, $M(i)$ has a one-dimensional de Rham quotient by $F^0$ and one-dimensional plus and minus Betti parts. This follows from the two types $(0,2),(2,0)$ before twisting. Let $N_A,N_B$ be the two rational permutation Artin motives defining $D_n$. The projection formula identifies $M(i)\otimes N_A$ and $M(i)\otimes N_B$ with the restrictions of the Hecke motives on the affine field and on the linear fields, respectively. Thus Kufner's theorem applies to their ratio with coefficient field $K$. Take each primitive conductor in Theorem 7.5. If auxiliary primes are used in that theorem, take them where the omitted Euler factors at the integer in question are nonzero. For example one can take primes above a good split rational prime whose CM generator has non-torsion quotient by its conjugate. Then every power of its unitary value differs from one, including after passage to the constituent fields. The auxiliary factors can thus be restored in the coefficient field.

For either permutation motive $N$, take bases of its Betti plus and minus spaces. The plus space of $M(i)\otimes N$ has summands $M(i)^+\otimes N^+$ and $M(i)^-\otimes N^-$. In the one-dimensional de Rham quotient of $M(i)$, the two Betti periods multiply the corresponding columns of the comparison matrix of $N$. Its determinant is therefore the determinant period of $N$ times the two periods of $M(i)$ raised to $\dim N^+$ and $\dim N^-$, up to $K^\times$. These last two dimensions agree for $N_A$ and $N_B$ because translation by the real $R_n$ intertwines complex conjugation. The determinant characters of $N_A,N_B$ are identical on all of $G_{\mathbf Q}$: each permutation of the affine set is a translation times its linear part, and the translations have odd order. Their determinant-line quotient is the trivial rational Artin motive, with comparison period in $\mathbf Q^\times$. The ratio of Deligne periods thus belongs to $K^\times$ at the marked embedding. Applying Theorem 7.5 to the constituent Hecke characters puts $A_n(i)$ in $K$. It is real, hence rational. This completes (1).

The calculation removes all complex periods from this particular quotient. The integrality theorem of [Kings–Sprang, Theorem 4.10](https://arxiv.org/pdf/1912.03657#page=51) inverts the field discriminant and conductor, and its ordinary interpolation in Section 5 assumes a prime coprime to that discriminant. In our same-field realization (3) the field $V_j$ is totally ramified locally at the study prime. Neither (1) nor (2) bounds the $p$-denominator of the nonzero rational number $A_n(2)$. An integral comparison at this prime with the specified image of $F_{R,n}$ remains to be proved.
