# The exact level-one-hundred-eighty action and the sign of every old quaternion graph

Let $d=90$, $K=\mathbf Q(\sqrt{-3})$, $\Gamma=\mathcal O_K^2$, $A=\mathbf C^2/\Gamma$ and $\mathcal L=L\boxtimes L$ for the symmetric rigidified line of degree $d$ on each copy of $E_1$. Write $\mathcal H=H^0(A,\mathcal L)$, and let $S_0$ be the finite image modulo $2d=180$ of rational special unitary quaternion matrices integral with integral inverse at $2,3,5$. Keep the [all-depth first moment](2026-12-10-the-bounded-old-matrix-alphabet-at-all-depths-and-the-first-integral-moment-of-the-single-original-theta-coordinate.md). We determine its old intertwiner, including its scalar, from this finite quotient and the parity of the depth.

Use $\chi=\chi_{-3}$ for the quadratic Dirichlet character. There is a fixed pullback action $\rho$ of $S_0$ on $\mathcal H$: $\rho(t)\rho(s)=\rho(st)$. At all sufficiently large admitted inert primes the exact graph value for the primitive quaternion $Q$ of norm $p^{2h}$ is
$$
            U_Q=(-1)^h\rho(\bar g),\qquad
          g=(Q/p^h)^{-1},\quad \bar g=g\bmod 180.                   \tag{1}
$$
In particular the alternating depth sign is common to all the graphs on the marked circle. An explicit trace normalization for $\rho$ is given below. The choice of old translate for a test does not modify the action.

## The trace of a normalized rational correspondence

Let $g\in\operatorname{SU}(2,K/\mathbf Q)$ in its standard positive Hermitian model. It is a quaternion matrix. Write $n$ for its least positive integral denominator, prime to $180$, and $\Gamma_g=\Gamma\cap g^{-1}\Gamma$. Then $[\Gamma:\Gamma_g]=n^2$. Indeed at each prime ideal above a divisor of $n$ the primitive quaternion $ng$ has a unit entry. This holds also above a split prime: its four entries include both quaternion coordinates and their conjugates. The two elementary divisor valuations of $g$ are consequently $-v(n),v(n)$. Take the correspondence
$$
  (\mathcal T_g f)(z)=
   \frac1n\sum_{\ell\in\Gamma/\Gamma_g}
     \exp(-\pi i d[\ell,z]) f(g(z+\ell)).
                                                                    \tag{2}
$$
The pairing is the sum of the integral area forms on the two coordinates. This is precisely $U_Q$ for the graph in (1). The composition of two such correspondences is the correspondence of the product in pullback order if the indices multiply, in particular for coprime denominators, by the representative computation of the all-depth source.

Suppose $g\ne I$. Put
$$
             D_0=n\det_{\mathbf C}(1-g)=n(2-\operatorname{tr}g)>0,
             \qquad M_g=\Gamma/(g-I)\Gamma_g.
$$
The complex determinant is positive since the eigenvalues of a special unitary two-by-two matrix are inverse unit complex numbers. Hence $D_0$ is a positive integer and $|M_g|=D_0^2$. The trace on the old holomorphic sections is
$$
        \operatorname{tr}\mathcal T_g=D_0^{-1}
           \sum_{x\in M_g}
            \exp\!\bigl(\pi i d[x,(g-I)^{-1}x]\bigr).               \tag{3}
$$

We give the local trace argument for these specific finite coverings. The two projections from $\mathbf C^2/\Gamma_g$ are induced by $1$ and $g$ and are local holomorphic isometries for the flat metric. Their rigidified line maps in (2) preserve the Chern connection. The transfer on the Dolbeault complex commutes with the Dolbeault Laplacian. Its supertrace after the heat operator $e^{-t\Delta}$ equals its supertrace on cohomology, since all positive eigenspaces are exact complexes. The latter is its trace on $H^0$ since the line is positive. For $t$ tending to zero this trace localizes to the coincidences of the two maps. In a small chart choose a single inverse branch of the first projection. Its derivative in the forward map is $g$. The diagonal heat-kernel leading Gaussian integrated at that coincidence contributes $|\det_{\mathbf C}(1-g)|^{-2}$ in real coordinates; the change of variable in the Gaussian is the nonsingular real-linear map $1-g$. The alternating form-fiber trace contributes $\det_{\mathbf C}(1-\bar g)$. The connection transport tends to the line-fiber value. The heat-kernel remainder tends to zero after this rescaling, and the kernel is rapidly decreasing off the diagonal. This is the local heat-kernel proof of the holomorphic Lefschetz factor, here summed over the finitely many branches, with $1/n$ from (2). See [Atiyah and Bott, A Lefschetz fixed point formula for elliptic complexes](https://annals.math.princeton.edu/1967/86-2/p07).

Concretely let $t_0=z+\ell$ at a coincidence. Then $x=(g-I)t_0\in\Gamma$, and $t_0$ is taken modulo $\Gamma_g$. In (2) the line factor from translating back at the coincidence is $\exp(\pi i d[x,z])=\exp(\pi i d[x,t_0])$ since $d$ is even. These are all the coincidences, and the preceding factors give (3).

## A trace with no primes of the old level

If $\gcd(D_0,180)=1$, then
$$
                       \operatorname{tr}\mathcal T_g=\chi(D_0).      \tag{4}
$$
For the proof set $T=(g-I)^{-1}$ on the rational space and $q(x)=d[x,Tx]/2\bmod\mathbf Z$ on $M_g$. The line calculation makes $q$ well defined. Alternatively changing $x$ by $(g-I)y$ with $y\in\Gamma_g$ changes the phase in (3) by one. One has $T^\dagger=-1-T$ for the adjoint with respect to the area form, and $q(ax)=N_K(a)q(x)$ for $a\in\mathcal O_K$. At each prime $\ell\mid D_0$ the polar form of $q$ is, modulo $\mathbf Z_\ell$, the form $d[x,Ty]$. Indeed its difference from that expression is $d[x,y]/2$. Perfectness of the area pairing on $\Gamma_\ell$ shows that an integral $y$ in its right radical satisfies $Ty\in\Gamma_\ell$. Then $gTy=Ty+y\in\Gamma_\ell$, so $Ty\in(\Gamma_g)_\ell$: the discriminant module has no radical, even if $\ell$ divides $n$.

If $\ell$ splits in $K$, the two idempotent components of $M_{g,\ell}$ are isotropic for $q$ and are paired perfectly by polarization. Summing over one component gives the positive square root of the order of the module. For inert $\ell$ the local module is an orthogonal sum of cyclic $\mathcal O_{K,\ell}/\ell^k$ summands on which $q$ has the form $c N_K(x)/\ell^k$ with $c$ a unit. For completeness, the polar form satisfies $b(ax,y)=b(x,\bar a y)$, directly from the area pairing and $K$-linearity of $T$. At odd unramified $\ell$ the perfect trace pairing on the coefficient ring therefore identifies it with the trace of a nonsingular Hermitian form valued in $K_\ell/\mathcal O_{K,\ell}$. A vector of maximal order $\ell^k$ pairs to full order with some vector by nonsingularity. A self-pairing of full order then exists: if necessary vary their sum by a residue scalar and use the nonzero trace pairing over $\mathbf F_{\ell^2}$. Its cyclic line splits orthogonally by subtracting its Hermitian projection. Induction gives the claimed diagonal form; the unit $2$ in the polarization does not affect the calculation.

The normalized Gauss sum on such a line is $(-1)^k$. At $k=1$ each nonzero norm has $\ell+1$ preimages, giving $-\ell$ before normalization. Above depth one, write $x=y+\ell^{k-1}t$ and sum over $t\bmod\ell$. This forces $\ell\mid y$ and multiplies the sum at depth $k-2$ by $\ell^2$. These signs are independent of the unit multiple of the primitive additive character used in taking local components. The sum of the local cyclic lengths at an inert prime is $v_\ell D_0$. Orthogonality of the primary components gives (4).

## Removing the last scalar from the old action

Every $\mathcal T_g$ intertwines the fixed old translations by the action of $g$ in pullback order. To verify the old lift signs in (2), represent an old translation by $y=v/d$ with $v\in\Gamma_g$. Every class modulo $2d$ has such a representative since $n$ is prime to $2d$. Then $gy$ is again an old lift, and the sum transforms by commutation through $g$; the possible additional phases from integral period shifts are one after this choice modulo $2d$. More explicitly $G_y\mathcal T_g=\mathcal T_g G_{gy}$, since the two terms at $\ell$ differ by the commutator of $y$ and $\ell$, which is trivial for $dy\in\Gamma$. By irreducibility of the finite old Heisenberg representation the space of intertwiners of a given lifted action has dimension one.

For each residue $s\in S_0$ choose a rational special unitary $k_s$ of denominator $m_s$ prime to $180$ such that $\det(1-sk_s)$ is a unit at $2,3,5$. The determinant condition is on the residue of the matrix. At $2$ one can take $sk_s$ congruent to $\operatorname{diag}(\omega,\bar\omega)$, $\omega=(-1+\delta)/2$, and at $3,5$ take it congruent to $-I$. These are legitimate local old classes. Simultaneous rational approximation follows from the Cayley parametrization of the norm-one quaternions by the three-dimensional rational space of pure quaternions. At each local place one may move the target in an arbitrarily small open neighborhood away from the missing point $-I$ of that parametrization, and then apply ordinary weak approximation on the three coordinates. The same construction allows the denominator to avoid any additional finite set of primes by prescribing integral local targets there.

For $g$ in class $s$ with $\gcd(n,m_s)=1$, composition in (2) and (4) give
$$
     \operatorname{tr}(\mathcal T_{k_s}\mathcal T_g)
         =\chi(n)\chi(m_s)\chi(2-\operatorname{tr}(s k_s)).          \tag{5}
$$
In the last character one uses the indicated unit modulo three. Indeed the least denominator of $gk_s$ is $nm_s$, and its $D_0$ is prime to $180$ by construction. In particular both operators in this product are nonzero. On the one-dimensional space of old intertwiners (5) specifies the same matrix $\rho(s)=\chi(n)\mathcal T_g$ independent of $g$. Each such class has a representative avoiding $m_s$, again by weak approximation. For (1) it suffices to exclude the finite set of prime divisors of the chosen $m_s$.

Finally take representatives $g_1,g_2$ of arbitrary old classes with pairwise coprime denominators, each avoiding all the finitely many $m_s$. This can be done by successive approximation with integral local targets at the previous denominators. Their product has the product denominator and composition is exact. Thus these matrices give a genuine pullback action of the finite group, with $\rho(1)=1$ and the asserted composition rule. In the graphs $n=p^h$ and $\chi(n)=(-1)^h$, proving (1).

Consequently the signed old row $(-1)^h b_h^{C,B}(j)$ is exactly the sum of the fixed coefficients $[\rho(\bar g)(C\otimes B)](O,O)$ for the primitive norm-$p^{2h}$ kernel graphs of slope $\theta_0\epsilon g_p^j\bmod p^{2h}$, $\epsilon\in\mu_{p+1}$, where $g_p$ is the marked norm-one generator. The division by the signed even-level factors and the first-moment congruence from the all-depth proof retain their stated precision with the same depth sign. This removes the scalar ambiguity in the entire finite action. The multiplicities on each arithmetic circle and nonvanishing of the original augmentation derivative for infinitely many study primes are still undetermined.
