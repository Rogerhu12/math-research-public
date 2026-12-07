# The two-new neighbor packet and an integral real quadratic torus test

Let $E/\mathbf Q$ be non-CM with a nonsurjective prime $p>37$. Suppose that $J=j(E)>1728$ is nonintegral and the action on $E[2]\setminus\{0\}$ is $S_3$. Write $H=\mathbf Q(E[2])$, $F=H^{\langle(12)\rangle}$, $k=H^{A_3}$, $\delta=\chi_k$, and $W=\operatorname{Std}_{S_3}=\operatorname{Ind}_{k}^{\mathbf Q}\theta$ for either faithful cubic character of $H/k$. These fields are totally real. No condition on the original exceptional Cartan field or on the discriminant of $F$ is needed.

For all sufficiently large $p$ there are $\gg p^{1/3}$ unordered even pairs $\{\alpha,\alpha^{-1}\}$ of characters of $\mathbf F_p^\times$ of order greater than four such that every weight-two, trivial-central-character new system $g$ with conductor $2p^2$, local factor $\operatorname{St}$ at 2 and principal inertia $\{\alpha,\alpha^{-1}\}$ at $p$ satisfies
$$
 \dim_{K_g}(A_g(F)\otimes\mathbf Q)>
 \dim_{K_g}(A_g(\mathbf Q)\otimes\mathbf Q),\qquad L(g/F,1)=0.
$$
Here $K_g$ is the Hecke field. In each such pair $\gg p^{1/5}/\log p$ distinct complex systems satisfy simultaneously
$$
 L(g,1)L(g\chi_{-11},1)\ne0,\qquad L(g\otimes W,1)=0 .
$$
If the number of primes of $F$ above 2 is odd, the last order of vanishing is at least two. In particular this holds when 2 splits in $k$. The nonzero factor $L(g,1)$ has positive global root number. The integral period test below gives a sufficient criterion to exclude a proposed point. Proving the existence of the requisite unit is a separate arithmetic question.

## A marked dual kernel at level two

Use the normalization of $X_0(2)\times_{X(1)}X_{\rm ns}^+(p)$. For each cyclic two-kernel $L$, mark $E/L$ with the dual kernel $\ker(\widehat\phi_L)$ and the $p$-mark transported along $\phi_L$. The triple is Galois equivariant over the original $H$. At a denominator prime $q$ the Tate condition gives $q\equiv\pm1\bmod p$, hence $q\ge2p-1$, and $p\mid v_q(Q)$ for the Tate parameter $Q$. On the two transverse kernels the target parameters are $Q_b=(-1)^bQ^{1/2}$. Each dual kernel is the multiplicative subgroup $\mu_2$ on its target. Both points therefore specialize to the infinity cusp of $X_0(2)$ with width one. Their full $p$-markings have the same diagonal change by 2 and common-frame parameters $t_b=(-1)^b Q^{1/(2p)}$.

The standard vector at 2 of the true two-new $g$ has first coefficient 1 at infinity, with no translation. At $p$ use the actual $N_{\rm ns}$-fixed vector in $V_\alpha$, using $\alpha(-1)=1$. The leading coefficient of the local integral of the difference is, up to a $q$-unit,
$$
 2S_\alpha,\qquad S_\alpha=\sum_{x\in\mathbf F_p}\alpha^{-1}(x^2-d)\zeta_p^{a x},\qquad
 (d/p)=-1,\quad a\in\mathbf F_p^\times .
$$
The same $q,d,a,\zeta_p$ and residual embedding work for the entire family. The finite vector normalization involves the $p$-Gauss sum and $|\mathrm{PGL}_2(\mathbf F_p)|$, both $q$-units. The normalized eigenform has integral coefficients. Terms of degree $n\ge2$ have valuation at least $n v_q(t_0)-v_q(n)>v_q(t_0)$ since $v_q(t_0)\ge1/2$. The even-character support theorem of R2074 gives the asserted number of active pairs. For each such system the augmentation representation on the three kernels maps nontrivially, hence injectively, into the Mordell–Weil representation after rationalization over $K_g$.

Let $g_F$ denote the cubic base change. The Steinberg local factor rules out potential CM, so the cuspidality and descent argument for the original totally real cubic neighbor packet applies. The coefficient field is still $K_g$. Equivalence of two systems on $G_F$ gives an intertwiner on $G_H$, unique up to scalars by absolute irreducibility there, whence an inner twist factoring through $S_3$ and trivial on a transposition. Such a character is trivial. Mao–Rallis' cubic base change at the good places and the compatible Tate systems give the matching good Euler factors. Zhang, *Heights of Heegner points on Shimura curves*, Annals 153 (2001), Theorem A, p. 28, applies to $A_g/F$, of odd totally real degree, and $g_F$ with trivial central character. Order zero would force rank zero. Artin factorization gives $L(g/F,s)=L(g,s)L(g\otimes W,s)$ up to bad factors nonzero at the center (or exactly with compatible local factors).

In the unitary normalization a principal pair $\mu\oplus\mu^{-1}$ contributes $\mu(-1)$ to the local root number, including ramified $\mu$. The product at primes above $p$ is $\alpha((-1)^{[F:\mathbf Q]})=1$. At each prime above 2 the base change of untwisted $\operatorname{St}$ is untwisted $\operatorname{St}$ of sign $-1$. The other finite places are unramified with determinant 1; changes of additive character by the different have no effect. Each discrete-series archimedean sign is $-1$. Thus
$$
 w(g)=+1,\qquad w(g/F)=w(g\otimes W)=(-1)^{1+\#\{w\mid2\}}.
$$
When 2 splits in $k$ its decomposition group in $S_3$ is trivial or has order three, and the three-point action has respectively three or one orbit.

## Simultaneous rational nonvanishing on the two-new systems

Take the Hamilton quaternion algebra over $\mathbf Q$ with Hurwitz order $\mathcal O$. Fix $B_2^\times$ at 2 modulo the center, the spherical level at $\ell\ne2,p$, and at $p$ the finite principal type $V_\alpha$. Trivial action of the uniformizer at 2 is part of this choice. Under Jacquet–Langlands it gives $\operatorname{St}$ itself. The Hurwitz order has class number one. Its normalizer modulo scalars at this level is the rotational octahedral group $\Gamma$ of order 24. Its elements have integral representatives of norm 1 or 2. This follows from the 24 norm-one Hurwitz units, the center $\{\pm1\}$ and the normalizing quaternion $1+i$ representing the other coset. Quaternionic forms of this type are modeled by $V_\alpha^\Gamma$. One-dimensional norm automorphic characters cannot have this type.

The vector $\mu=i+j+3k_0$, where $k_0=ij$, has square $-11$, and $(1+\mu)/2$ belongs to $\mathcal O$. It embeds the full class-number-one order of $M=\mathbf Q(\sqrt{-11})$. For $p>37$ it defines a separable binary norm form $Q_\mu$ modulo $p$. In the binary-form realization of $V_\alpha$ the compact toric vector $v$ is given by $\alpha(Q_\mu(x,y))$, extended by zero at isotropic lines in the split case, with the determinant normalization in the group action. Its norm squared is $p+1$ or $p-1$ in the unnormalized projective sum. A torus centralizer acts trivially. An element reversing the axis acts by $\alpha(-1)=1$, since the ratio of the norm-form similitude to its determinant is $-1$. In particular the norm-two reversal $i-j$ has positive action. Every repeated axis contributes with the same sign.

The functional given by integration over $M^\times\backslash\mathbf A_M^\times/\mathbf A^\times$ is represented up to a nonzero scalar by $v_0=P_\Gamma v$, with the local test in the compact fixed line. Reduce finite ideles to units by the class number one of $M$, then integrate the compact archimedean quotient and the finite units. At split $p$ this only uses the compact unit-torus fixed line; the global class-number reduction has accounted for valuations. Each eigensystem with nonzero projection of $v_0$ has some nonzero realized toric period. The forward toric period formula gives $L(g,1)L(g\chi_{-11},1)\ne0$ on that system.

Take the inert primes $r\in[X/2,X]$ of $M$ away from $2,11,p$, where $X=p^{1/5}$. The class-number-one Hecke formula writes $T_r v_0$, up to a positive scalar, as a sum of translates of $v$ along the norm-$r$ Hurwitz neighbor representatives and $\Gamma$. Each summand has axis
$$
 \mu_b=b\mu\bar b/\operatorname{Nrd}(b),\qquad
 b\in\mathcal O,\quad \operatorname{Nrd}(b)\in\{r,2r\},
$$
up to the inverse convention for right translation. Equality up to sign for different inert $r,s$ would put $\bar c b$ in the normalizer of $M$. Every such local normalizer at $r$ has even norm valuation: $M_r$ is unramified quadratic and the other coset has an integral invertible representative. The actual norm valuation of $\bar c b$ is one. Thus different $r$ have disjoint axes. Within one column combine repetitions, which give identical vectors and positive multiplicities.

For two genuinely different axes the nonzero integral commutator of $b\mu\bar b$ and $c\mu\bar c$ has positive integral norm $\ll X^4$. Sharing even one geometric eigenline modulo $p$ would triangularize both matrices and force $p$ to divide that norm. This is impossible for sufficiently large $p$. The ratio of the binary quadratics has four distinct geometric zeros and poles, all simple. Weil's multiplicative-character bound gives off-diagonal inner product $O(\sqrt p)$ uniformly in the order of $\alpha$. There are $O(\sum r)=O(X^2)$ axes, including the factor from $\Gamma$. Dividing the Gram matrix by the norms gives diagonal 1 and row off-diagonal absolute sum $O(X^2/\sqrt p)<1$. The vectors on distinct axes are independent. The sums $T_r v_0$ have disjoint nonempty supports in these vectors and are independent. The Hecke operators act semisimply and by scalars on each complex automorphic system. The prime number theorem in the fixed quadratic field gives $\gg X/\log X$ distinct systems in the support of $v_0$. Each has the simultaneous rational CM nonvanishing and hence $L(g\otimes W,1)=0$.

## An integral test on the same real torus

Suppose 2 splits in $k$. Embed $k$ in $M_2(\mathbf Q)$. At infinity $k$ is split, and at 2 it is split by assumption. At the remaining finite places $g$ is principal-series or unramified. For a nonsplit torus the principal-series restriction on the open orbit has stabilizer the center and admits every permitted torus character. In particular the split quaternion algebra allows the two characters below, with unrestricted choice of local test vector. The sufficient test itself needs only the forward period formula and one actual common vector.

Use a common finite level and connected real component refinement, sufficiently fine that $\theta$ is trivial on the compact open stabilizers. Evaluate an integral cuspidal Hecke-eigen cohomology class belonging to $g$ on the resulting oriented real torus cycles, using the component projection for the trivial archimedean character. Concretely integrate along each closed geodesic through its full positive period. The quotient by real signs and the finite stabilizer weights must be the same in the two tests. Clear common Haar denominators with the same integer multiplicities on all components. One can use either actual eigen differential or its algebraic modular symbol, with a common period normalization. The cuspform and all of its finite translates belong to this one $g$. For a Betti class the corresponding complex expression is a linear combination of the two conjugate discrete-series periods; nonzero evaluation thus still implies a nonzero automorphic period. Write $A,B,C$ for the integral values obtained by summing over the three fibers of $\theta$, using this common normalization. The three tests have values
$$
 T_0=A+B+C,\qquad T_\theta=A+\zeta_3B+\zeta_3^2 C,\qquad
 T_{\theta^{-1}}=A+\zeta_3^2 B+\zeta_3 C .
$$
If $T_0$ is a unit at some place above 3 then both nontrivial sums are units there. Nonzero actual periods for the trivial and cubic characters imply $L(g,1)L(g\delta,1)\ne0$ and $L(g\otimes W,1)\ne0$, respectively, by Waldspurger. They contradict the rank conclusion over $F$ for this same active system. More precisely $T_0\in3\mathcal O$ for every active original system and such integral test. If $T_0\ne0$, the first nonvanishing gives $L(g,1)\ne0$. Both conjugate cubic periods must then vanish because $L(g\otimes W,1)=0$, and subtraction gives $A=B=C$ already in characteristic zero. The divisibility follows.

For an exclusion this needs a unit on an individual active eigenclass or an independently justified transfer of a unit to one. Positivity of a norm on the full Hilbert spectrum, or a nonzero rational CM period for $M=\mathbf Q(\sqrt{-11})$, does not supply that assertion about the real $k$-torus. The local distinction at 2 is concrete. If the decomposition group there is $S_3$, $k_2$ is a field and $\theta_2$ is nontrivial. On $k_2^\times/\mathbf Q_2^\times$ the untwisted Steinberg is the regular torus representation modulo its trivial summand. The trivial character and $\theta_2$ require different sides of split/division transfer there. The common split-torus test above is confined to the stated split-$k_2$ case.
