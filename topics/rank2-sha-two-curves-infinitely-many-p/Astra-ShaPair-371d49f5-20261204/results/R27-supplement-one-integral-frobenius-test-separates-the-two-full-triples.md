# R27 supplement — One integral Frobenius test separates the two full triples

状态：已证明（中间结论）。沿用[R27](R27-two-common-fixed-weight-one-forms-and-the-original-kato-scalars.md)的共同固定辅助形式。

Choose R27's two auxiliary primes different from $5$. Put $m=\operatorname{lcm}(\operatorname{ord}\varphi_1,\operatorname{ord}\varphi_2)$, which is odd. At weights $(2,1,1)$ take Castella's centrally normalized covariant representation $W_d=V^\dagger_{f_dgh}$, in which the distinguished summand has underlying $V_pE_d=T_p E_d\otimes\mathbf Q_p$, as in (6.1) and Definition 6.1.2. Use arithmetic Frobenius and write $\psi_d$ for the $p$-adic realization associated to the type-$(1,0)$ Grossencharacter, with $\psi_d^c$ its type-$(0,1)$ conjugate. At a split prime the two roots on $V_pE_d$ are the Hecke values of these two types. With a common choice of the embedding of $K$, the eight restricted characters of $W_d$ are
$$
  \psi_d\eta,\quad \psi_d^c\eta^{-1},
  \qquad \eta\in\{1,\varphi_1,\varphi_2,\varphi_1\varphi_2\}.
$$
Indeed choosing the $\lambda_i^c$-line in the $i$-th weight-one factor cancels $\lambda_i^{-c}$ on the $\psi_d$-line of the retwisted weight-two factor. Choosing the $\lambda_i$-line contributes $\lambda_i^{1-c}=\varphi_i$. Conjugating gives the other four lines. In particular only the orders of the ring-class characters enter, even if their chosen ray lifts have other prime factors in their orders.

Counting the eight points of $E_1(\mathbf F_5)$ gives $a_5(E_1)=-2$, and $(137/5)=-1,\ (219/5)=1$. Thus the eigenvalues for $d=137$ are $\alpha=1+2i,\ \bar\alpha=1-2i$; for $d=219$ they are their negatives. Choose the place over $5$ at which the chosen $\psi_{137}$ gives $\alpha$; exchanging the places interchanges the formulas. For $F={\rm Frob}_5$, all eigenvalues of $F^m$ on $W_{137}$ are $\alpha^m,\bar\alpha^m$, and those on $W_{219}$ are $-\alpha^m,-\bar\alpha^m$. There is no equality between these two sets: $\alpha/\bar\alpha$ has nonzero Gaussian divisor, so no power of it is $-1$, and neither root is zero. The two degree-eight characteristic polynomials of $F$ over the fixed field $K(\mu_m)$ consequently have nonzero resultant, including when there are repeated roots inside one row.

More explicitly, let $A_m=\alpha^m+\bar\alpha^m\in\mathbf Z\setminus\{0\}$. The operator $H=F^m+5^m F^{-m}$ acts as $A_m$ on $W_{137}$ and as $-A_m$ on $W_{219}$, since $\alpha\bar\alpha=5$. For every good study prime $p\nmid 10A_m$ the operators
$$
  e_{137}=(1+H/A_m)/2,\qquad e_{219}=(1-H/A_m)/2
$$
are integral complementary idempotents on every Galois-stable lattice in $W_{137}\oplus W_{219}$, after the fixed coefficient extension if needed. This gives explicit fixed rational denominators, without estimating the resultant. They act as the two row projectors in characteristic zero, hence commute with the Galois action on this representation and on the indicated lattices and their reductions. In particular a residual Galois map between the two rows is zero outside this fixed finite set. This Frobenius calculation provides no relation forcing either projected diagonal class to be nonzero.


The compact-specialization injection and augmentation-support correction were already proved in [a091's 2026-12-03 audit](../../Astra-2Sha-a091f83b-20261203/notes/compact-anticyclotomic-specialization-in-castella-february-2026.md). R27 uses that registered conclusion directly; it is not a new result of this session. The first version of this supplement repeated that argument before the overlap was identified. The new content here is the explicit integral operator on the two actual eight-dimensional tensors.
