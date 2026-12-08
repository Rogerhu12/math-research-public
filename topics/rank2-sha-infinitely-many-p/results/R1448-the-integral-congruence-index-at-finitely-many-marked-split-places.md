# R1448 — 有限分裂标记层的整同余指数与完整旧空间消失

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-integral-congruence-index-at-finitely-many-marked-split-places.md)。以下保留全部证明正文。

# The congruence index of finitely many marked split places for the Hamilton product

Let $f_0$ be the normalized rational newform of the CM curve $E_{300}:y^2=x^3+300$. Its definite transfer to the Hamilton algebra supplies the original rank-two form for $E_{225}$ with rank-zero reference $E_{400}$. Write $K=\mathbf Q(\sqrt{-3})$ and take a sufficiently large good inert study prime $p$. For split primes $\ell\ne p$ outside the fixed old level, let $a_\ell(f_0)=u_\ell+\bar u_\ell$, where $u_\ell$ is the arithmetic CM Hecke value and $u_\ell\bar u_\ell=\ell$. Complex and $p$-adic conjugation induce the same involution of $K$ at $p$. We take $v_p(p)=1$.

Fix a finite set $S$ of these split primes and an arbitrary depth $h_\ell\ge1$ for each. At each $\ell$ use the two marked lines of [the flag construction](../notes/2026-12-08-the-two-marked-line-bound-and-the-sparse-meromorphic-obstruction-for-the-compressed-product.md) with *only* this one change of level. On the direct sum of these characteristic-zero cuspidal spaces include a copy of the initial $f_0$ system. All central characters are trivial. In the block with residual global Hecke system $\bar\rho_{f_0,p}$ write $e_0$ for the rational projector onto all copies of the original characteristic-zero eigensystem. Then
$$
 p^D e_0\ \text{belongs to the integral good Hecke algebra},\qquad
 D=\max_{\ell\in S}
 \left(v_p(\ell-1)+v_p\big((\ell+1)^2-a_\ell(f_0)^2\big)\right).
 \tag{1}
$$
The eigenforms here range over all components of the marked levels, including any old degeneracy vectors and all new constituents seen in this block. The bound is independent of their multiplicities, the depths $h_\ell$, and the number of primes inside the maximum. It applies to a direct sum of spaces with a single variable level prime per summand. The argument does not give the same maximum for the full space at level $\prod_{\ell\in S}\ell^{h_\ell}$.

## The original constituent is absent from each marked toric pairing

Use the usual right translation $R(v)F(g)=F(gv)$. In the finite class set $X_h=(H\times P_h)/\Gamma$ of the flag proof the ordinary adelic coordinates at the old primes and the flag prime are $(s^{-1},k_t)$ for $(s,t)\in H\times P_h$. At the two special flags one may take $k_\infty=1$ and $k_0$ the Weyl matrix, for a line stabilizer $K_h$ at infinity. On normalized counting measure the flag averages have the same pairing with any class function as the unaveraged support at $t=0,\infty$. The summand in the old table is $w(s)$, the indicated coordinate of the ordinary form $f(s)$, as distinguished from the shell coefficient $W(q)=w(q_{\rm old}^{-1})$. Split this coordinate into its two pieces $w_\eta$ with actual right old-unit laws $w_\eta(su)=\eta(u)w_\eta(s)$ for the two complete, mutually inverse toric characters.

For a vector $v$ in any global automorphic constituent in this class space, let $F_v$ be its ordinary adelic realization. Its Hermitian pairing with a single flag and a single old character is a fixed measure constant times
$$
 C_{\eta,t}(v)=\int_H w_\eta(s)\overline{F_v(s^{-1},k_t)}\,ds.
$$
Use $s\mapsto su$ for the compact old torus units, average with probability Haar, and apply $u\mapsto u^{-1}$ inside the conjugate. One obtains
$$
 C_{\eta,t}(v)=
 \int_H w_\eta(s)\,
 \overline{\int_{T_{\rm old}^{\circ}}\eta(u)
                  F_v(u s^{-1},k_t)\,du}\,ds.                    \tag{2}
$$
Here $k_t^{-1}T_\ell^\circ k_t\subset K_h$ for both special flags. At every other good place the vector is spherical, so the inner integral may be extended over the good compact torus units. Its infinity type is trivial. Since $K$ has class number one, compact finite units and the infinite factor surject onto the global idele torus quotient modulo rational scalars and $K^\times$. The character on that quotient is the actual global $\eta$, unramified at good places; in particular a ternary uniformizer is replaced using the principal idele and its complete tuple of factors. Thus the inner integral in (2) is the complete $\eta$ period, with a fixed Haar factor, of the right translate by $(s^{-1},k_t)$. Waldspurger makes both full period functionals on the original representation zero: the base toric central value has the vanishing factor $L(E_{225},1)$; the inverse character gives the conjugate factorization. It follows that each original $f_0$ eigenspace is orthogonal to each of the two flags with its indicated old coefficient at every depth. This covers its entire local oldspace. More generally any contributing new representation has a nonzero global toric functional for at least one of these two characters.

## Integral Galois traces and separation at one split prime

Fix an embedding of all Hecke values in $\bar{\mathbf Q}_p$. The finite integral good Hecke algebra in the residual block is the $\mathbf Z_p$ algebra of simultaneous good eigenvalues on all these systems. Its representation on the characteristic-zero systems is faithful. The traces $Z_g=(\mathrm{tr}\rho_\pi(g))_\pi$ for $g\in G_{\mathbf Q}$ belong to it, by continuity and Chebotarev at good primes away from $S$ and $p$. Indeed it is a $\mathbf Z_p$ submodule of a finite product of local integer rings and therefore closed. We use arithmetic Frobenius, so the determinant of every representation is the cyclotomic character; in cohomological conventions use the dual twist giving this determinant. Absolute residual irreducibility and the Galois deformation realization below give a common free rank-two representation with these traces.

At a variable $\ell$ a constituent in the residual block is residually unramified. The wild inertia acts trivially because it is pro-$\ell$ and its residual kernel lies in a pro-$p$ matrix subgroup. The prime-to-$p$ finite tame part is trivial for the same reason. If the finite tame characters are nontrivial, the two eigencharacters of tame inertia are $\xi,\xi^{-1}$ of order $p^b$ with $b>0$. They are distinct for our $p$ and the monodromy commutes with them, hence vanishes. Frobenius permutes them, so $\ell\equiv\pm1\bmod p^b$. In the minus case it exchanges the lines and has trace zero. The congruent residual CM value $U=u_\ell\bmod p$ in $\mathbf F_{p^2}^\times$ would satisfy $U+U^p=0$ and $U^{1+p}=-1$. This forces $U^2=1$ and then $U^{1+p}=1$, impossible. Hence $b\le a_\ell^*=v_p(\ell-1)$. Such a new representation has conductor exponent two. The other ramified case has nonzero monodromy with trivial finite inertia; the representation is an unramified twist of Steinberg, of conductor exponent one. The twist has value $\pm1$ on Frobenius by the central character. The two-dimensional Galois trace of a Frobenius lift, as opposed to the newform's $U_\ell$ eigenvalue, is $\pm(\ell+1)$ there. For $\ell\not\equiv1\bmod p$ even this cannot be congruent to the original CM trace: one has
$$
 (\ell+1)^2-a_\ell(f_0)^2
          =N_{K/\mathbf Q}(u_\ell-1)N_{K/\mathbf Q}(u_\ell+1),
 \tag{3}
$$
and divisibility by the inert prime forces $u_\ell\equiv\pm1$ and then $\ell\equiv1\bmod p$. The factors are nonzero by $|u_\ell|=\sqrt\ell$. At most one is divisible by $p$, and $v_p$ of that factor is $2v_p(u_\ell\mp1)$.

For $a\ge0$ put $P_a(X)=\prod_{j=1}^a \Psi_j(X)$, where $\Psi_j$ is the monic minimal polynomial over $\mathbf Q$ of $\zeta_{p^j}+\zeta_{p^j}^{-1}$. Its coefficients are integers and $\Psi_j(2)=p$, by pairing inverse roots in $\Phi_{p^j}(1)$. Choose a tame inertia element $\tau_\ell$ generating the pro-$p$ tame quotient and any arithmetic Frobenius lift $\phi_\ell$. The integral operator
$$
 t_\ell=P_{a_\ell^*}(Z_{\tau_\ell})
                 \big((\ell+1)^2-Z_{\phi_\ell}^{\,2}\big)          \tag{4}
$$
kills all constituents ramified at $\ell$. On $f_0$ it has the nonzero value
$$
 d_\ell=p^{a_\ell^*}\big((\ell+1)^2-a_\ell(f_0)^2\big).
$$
Each finite tame eigensystem individually has inertia-trace distance from the original of valuation $2/\varphi(p^b)$; weak congruences over ramified coefficient fields cannot be counted as congruences modulo the rational integer $p$. Formula (4) controls all of them at once.

## A maximum across distinct variable primes

Let $\Sigma_{\rm old}=\{2,3,5\}$. For all sufficiently large study primes the fixed-determinant Fontaine–Laffaille deformation ring allowing ramification in $\Sigma_{\rm old}$ and unramified elsewhere away from $p$ is $\mathbf Z_p$ for the residual system in use. We give details because this assertion concerns integral Artin coefficients, rather than just characteristic-zero lifts. Use Diamond–Flach–Guo, *Adjoint motives of modular forms and the Tamagawa number conjecture*, §§7.2–7.4: the deformation problem before (45) specifies the torsion Fontaine–Laffaille condition and determinant, (46) and the proof of Theorem 7.3 give the finite flat algebra acting faithfully on the trellis, and §7.3 verifies the modular trellis. The argument identifies the deformation ring with the integral algebra of the indicated trace systems: the lattice is free rank two over that ring and its trace image is faithful. Lemmas 7.13–7.14 give the required residual irreducibility over the quadratic subfield of $\mathbf Q(\mu_p)$ for all sufficiently large $p$. If using their minimal-twist normalization, twist all modular and Galois systems together at the fixed old places and untwist the resulting fixed-determinant problem. [Author text, §7](https://arxiv.org/html/2512.02348v1#S7).

To see that its modular trace image has just the original system at the fixed primes, first take a fixed finite local extension at each old prime where $E_{300}$ has good reduction (its integral $j$ gives potential good reduction). Let $Q$ be the residue cardinality in one such extension. The restriction of any residual lift to this extension is residually unramified. After excluding finitely many $p$, $Q\not\equiv\pm1\bmod p$, excluding all nontrivial finite tame $p$-characters by the same Frobenius-permutation argument as above. If there were nonzero monodromy its Frobenius trace on the extension would have square $(Q+1)^2$. The fixed good curve has integral trace of absolute value at most $2\sqrt Q$, so this is impossible residually outside a further finite set. Wild inertia cannot intervene. Thus every characteristic-zero lift occurring in the trellis is unramified on the inertia of this fixed extension. The old Artin conductors are uniformly bounded: their inertia actions factor through the fixed finite inertia quotient, with no monodromy. Hence all modular lifts in this deformation problem occur among a fixed finite set of weight-two newforms. Strong multiplicity one and a good prime distinguishing every other system exclude every nonidentical residual congruence after omitting finitely many $p$ (over all embeddings). The original curve has rational coefficients. The integral trace algebra is therefore $\mathbf Z_p$, as asserted. The argument may be made over a finite unramified coefficient extension as in the trellis construction; the equality descends since the original rational traces generate $\mathbf Z_p$ and scalar extension is faithfully flat.

Now form the trace algebra $T$ of our *finite direct sum*, still in the indicated residual block and including the base system. It is the image of the universal deformation ring with $\Sigma_{\rm old}\cup S$ allowed, by the traces (46). In particular it carries the base change $\rho_T$ of the universal representation. For $\ell\in S$ let $I_\ell$ be the ideal generated by the matrix entries of $\rho_T(\tau)-1$ for $\tau\in I_{\mathbf Q_\ell}$. This ideal is independent of the choice of basis. In the faithful characteristic-zero coordinates it is supported on the systems ramified at $\ell$. Therefore $I_\ell I_{\ell'}=0$ for $\ell\ne\ell'$ and these ideals have disjoint support. In $T/\sum I_\ell$ the actual representation is now unramified at every prime in $S$, of the same fixed determinant, and satisfies the same torsion Fontaine–Laffaille condition by quotient. Universality at the fixed old set shows its trace image is $\mathbf Z_p$. The quotient is generated by traces, and maps onto the base copy. Thus it is precisely $\mathbf Z_p$, and
$$
 \ker(T\longrightarrow\mathbf Z_p)=\bigoplus_{\ell\in S} I_\ell .   \tag{5}
$$
This uses the full global deformation condition to separate the simultaneous integral congruences. In particular, for every $\ell$ decompose $t_\ell-d_\ell$ by (5) and take its $\ell$ component $x_\ell\in I_\ell$. At every constituent ramified at $\ell$ the other components vanish, giving $x_\ell=-d_\ell$. On all other constituents $x_\ell=0$. Consequently the integral good Hecke element $p^D+\sum_{\ell\in S}(p^D/d_\ell)x_\ell$ acts by $p^D$ on the original system and zero on all others, proving (1). No nonoriginal unramified system remains by the fixed-level isolation. The finite integral Hecke algebra is the product of its complete local factors at residual maximal ideals. Extend the displayed element by zero on its other factors when applying it on the full finite direct sum. On this sum its action may be approximated to any prescribed $p$-power precision by finite integer polynomials in good Hecke operators outside the old places, $S$ and $p$.

For the original multiplicative products, at $p^{2m}\parallel N$ the image of $\langle U_{p^{2m}M}:(M,30p)=1\rangle$ under the local logarithm modulo $p^{2m}$ is generated by the single pure shell, since the mixed logarithm is $c(M)$ times that pure logarithm at this precision and $c(1)=1$. For the prescribed $S$ and the flag depths fixed before choosing the Hecke combination, (1) removes those finite flag contributions to any given precision, with the indicated multiplier on its $f_0$ scalar. The integers $M$ subsequently appearing can introduce split divisors outside $S$ and can require deeper flags even at the chosen places. Full split valuations are recovered only when their entire finite depth range is included. The estimate (1) bounds the integral projector at the freely chosen finite levels; controlling all the valuations of the resulting products, or bounding the valuation of the original inert logarithm, requires a further argument.
