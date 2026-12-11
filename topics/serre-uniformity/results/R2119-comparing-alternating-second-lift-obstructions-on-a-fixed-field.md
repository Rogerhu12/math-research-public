# Comparing alternating second-lift obstructions on a fixed field

Let $H/\mathbf Q$ be finite Galois of order prime to $p>67$, disjoint from $\mathbf Q(\zeta_p)$. Write $G=\operatorname{Gal}(H/\mathbf Q)$. Let $W$ be a nontrivial absolutely simple $\mathbf F_p[G]$-module with perfect invariant symmetric form and a free lift $W_2$ with perfect symmetric form over $\mathbf Z/p^2$. We use $W$ also for the corresponding Galois module. Use the common residual $M$, the actual fundamental lattices $T_t$ at admissible primes $t$ and the fixed extension $K_p$ of [the local second-layer theorem](R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level.md). Put
$$
 V=M\otimes W,\qquad V_{2,t}=(T_t/p^2)\otimes W_2,\qquad
 A=\operatorname{ad}^0 M,\quad T=A^*(1)=\operatorname{Sym}^2 M.
$$
Scale each Weil form by a unit lifting the scalar needed to induce the prescribed common residual form. Tensor with the symmetric form on the line module. This gives perfect alternating pairings $e,e_{2,t}$ on $V,V_{2,t}$ valued in $\mu_p,\mu_{p^2}$, respectively.

Let $X$ be the $W$-multiplicity space in the common Selmer group over $H$ (unramified away from $p$, common actual local condition at $p$). Equivalently view it over $\mathbf Q$ on $V$ by restriction and the self-duality of $W$. At each place this means restricting to $H$, imposing the stated condition on the $M$ coordinates and taking invariants. Inflation-restriction is exact here at both heights since the group orders are units. At height two use the actual Kummer conditions on the receiving level $t$.

Consider only $t$ unramified in $H$ with Frobenius $g$ there and cyclotomic residue $d$ such that
$$
                  1,d,d^{-1}\notin\operatorname{Spec}(g|W).
                                                               \tag{1}
$$
Then $H^1(\mathbf Q_t,V)=0$: both the invariants and those of the Tate dual vanish and the local Euler characteristic is zero in additive dimension. Hence the receiving residual Selmer space is exactly $X$, since all other conditions agree by [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md), §1. The same argument or the coefficient sequence gives $H^1(\mathbf Q_t,V_{2,t})=0$.

**Theorem.** There is an alternating form $B_t$ on $X$ whose radical consists exactly of the classes admitting a Selmer lift to $V_{2,t}$. For two primes $t,u$ as above with the same Frobenius class on $K_p$, choose lift bases so that the difference cocycle
$$
           x=(\rho_t\rho_u^{-1}-1)/p\bmod p\in Z^1(\mathbf Q,A)
$$
is zero on $G_{\mathbf Q_p}$, possible by the local second-layer theorem. Take $a,b\in X$ represented by cocycles vanishing locally at $t,u$. Put
$$
     (v\star w)(y)=e((y\otimes1)v,w),\quad y\in A .
$$
There is a cochain $h_{ab}$ with $dh_{ab}=a\mathbin{\cup_\star} b$ on the Galois group $\Gamma$ of the maximal extension of $H$ unramified away from $p$ and infinity, taken over $\mathbf Q$. For any such cochain,
$$
            B_t(a,b)-B_u(a,b)=
                     \sum_{v=t,u}\operatorname{inv}_v(x\cup h_{ab}) .
                                                               \tag{2}
$$
In (2) local vanishing of the representatives is a hypothesis for that formula. The later Frobenius construction arranges it simultaneously for an entire basis. Invariants are scaled to $\mathbf F_p$.

## 1. Existence of the correcting cochain on the small ramification set

Classes in $X$ are represented on $\Gamma$, since after restriction to $H$ all inertia away from $p$ acts trivially and the cocycles vanish there. We have $H^2(\Gamma,T)=0$. Filter $T$ by the three factors $\mathbf F_p(i)$ for $i=0,1,2$. Pass to $F=H\mathbf Q(\zeta_p)$ of degree prime to $p$. By Hochschild–Serre it suffices to take invariants in the cohomology over $F$ with $\mu_p$ coefficients twisted by $\omega^{i-1}$. Here and below the standard Kummer exact sequence for $S$-integers, with all primes over $p$ inverted, gives the degree-two terms: the class group modulo $p$ and the kernel of sum of the $p$-torsion Brauer invariants at places above $p$. Equivalently use the degree-two Kummer sequence for the Galois group unramified outside $S$.

Taking invariants first under $\operatorname{Gal}(F/\mathbf Q(\zeta_p))$ removes the Brauer term: there is only one orbit and its size is prime to $p$. On class groups it gives the class group modulo $p$ of the cyclotomic field with $p$ inverted by extension and norm in prime-to-$p$ degree. We need its $\omega^{1-i}$ part. For $i=1$ this is zero by the class group of $\mathbf Q$, for $i=2$ by Herbrand at $B_2=1/6$, and for $i=0$ by $H^2(G_{\mathbf Q,p},\mathbf F_p)=0$ applied to the same sequence over $\mathbf Q(\zeta_p)$ (Euler characteristic and Kronecker–Weber). This proves the vanishing and supplies $h_{ab}$.

## 2. The obstruction form

Use $G_{\mathbf Q,S}$ with $S$ containing infinity, $p$, the ramification of $H$ and the receiving primes in the comparison. Denote its local Kummer conditions by $\mathcal L_{1,v},\mathcal L_{2,v}$. They are self-annihilating. Indeed this holds on each modular factor by the polarizations and self-adjoint Hecke projections. Tensoring over $H$ with a perfect symmetric lattice preserves it, and local Tate duality after restriction multiplies by a unit. Taking invariants under a group of unit order preserves perfection on the invariant spaces by averaging. The second conditions surject onto the first under reduction, and their preimages under the coefficient inclusion $V\to V_{2,t}$ are the first conditions. Both statements follow over $H$ from the Kummer sequences (the inclusion induces the identity on the ambient abelian variety in the kernel test), and descend by averaging.

Take a global cochain lift $A_t$ of a representative $a$, write $\theta_t=d A_t/p$ and choose local Kummer cocycle lifts $L_{t,v}$ of $a_v$, adjusting by coboundaries for equality of representatives. Set $u_{t,v}=(A_{t,v}-L_{t,v})/p$, so $d u_{t,v}=\theta_{t,v}$. For $b\in X$ take $E_{ab,t}$ with
$$
                  d E_{ab,t}=e(\theta_t\cup b).
$$
Such a choice exists by $p$-cohomological dimension two. Define
$$
         B_t(a,b)=\sum_{v\in S}\operatorname{inv}_v
             \big(e(u_{t,v}\cup b_v)-E_{ab,t,v}\big).           \tag{3}
$$
The notation $/p$ here and throughout identifies the kernel of reduction with the residual coefficient module. The usual Poitou–Tate calculation applies as in §2 of [the parity proof](R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space.md). For clarity, changing the cochain lift by $p w$ changes $E$ by $e(w\cup b)$, changing local lifts adds annihilating classes, and changing $E$ by a cocycle has zero sum of invariants. A change of representative $b\mapsto b+dq$ uses the correction $e(\theta_t\cup q)$ and a coboundary in $a$ can be lifted by a coboundary. Extra good primes contribute zero with unramified choices. This gives a well-defined bilinear pairing independent of enlarging $S$.

Testing against locally trivial $b$ first detects the locally trivial class of $\theta_t$ by Poitou–Tate duality. If zero, choose a global cocycle lift, so $E$ can be taken zero. The remaining local collection modulo $\mathcal L_{1,v}$ comes from one global class precisely when it pairs trivially with $X$, by the Poitou–Tate exact sequence and self-duality of the conditions. This proves the left kernel assertion. A global Selmer lift also gives zero directly.

## 3. Alternation with nonsplit integral coefficients

Suppress $t$. Choose lifts $A,B$ of $a,b$, with $dA=p\theta_a$, $dB=p\theta_b$. Since $e(a\cup b)$ vanishes locally and is unramified off $S$, write $e(a\cup b)=dP$ globally. Here $H^2(G_{\mathbf Q,S},\mu_p)$ injects into the sum of the local groups by Kummer theory and $\operatorname{Cl}(\mathbf Z[1/S])=0$. Lift $P$ arbitrarily to a $\mu_{p^2}$-valued cochain. Then
$$
    R=\big(e_2(A\cup B)-d\tilde P\big)/p,\qquad
                   dR=e(\theta_a\cup b)-e(a\cup\theta_b).
$$
For an $M\otimes W$-valued two-cocycle $z$ set $J(z,a)(g,h)=e(z(g,h),a(gh))$. Direct inhomogeneous differentiation, using antisymmetry, gives
$$
 \begin{split}
       dJ(z,a)&=e(z\cup a)+e(a\cup z),\\
       e(u\cup a)&=e(a\cup u)+J(du,a)
                          \quad\text{modulo coboundaries}.
 \end{split}
$$
The omitted coboundary is $-d(g\mapsto e(u(g),a(g)))$. Thus the transposed term in (3) can use $e(a\cup u_b)$ with correction $E_{ba}-J(\theta_b,a)$. The two correcting cochains now sum to $R$ up to a global cocycle, irrelevant by reciprocity. Substituting $L_a=A-pu_a$, $L_b=B-pu_b$, the sum of the local expressions is represented by
$$
                   -\big(e_2(L_a\cup L_b)-d\tilde P\big)/p .
$$
It has zero local class: its image under inclusion into the $\mu_{p^2}$ cohomology is zero by local Kummer isotropy, and $H^2(k,\mu_p)\to H^2(k,\mu_{p^2})$ is injective by surjectivity of $k^\times/k^{\times p^2}\to k^\times/k^{\times p}$. This proves skew-symmetry, hence alternation since $p$ is odd.

## 4. Comparing two levels

Use the common lift bases of the theorem, including a single fixed $W_2$, and write $\gamma=(A_t-A_u)/p$. Subtract the two inhomogeneous differentials to get
$$
               \theta_t-\theta_u=d\gamma+x\cup a
$$
with the natural action in the last term. Therefore in (3) the difference of the global correcting cochains can be taken to be
$$
                    e(\gamma\cup b)-x\cup h_{ab}.
$$
Indeed its differential is exactly $e((\theta_t-\theta_u)\cup b)$ by the definition of $\star$. A possible global two-cocycle makes zero total contribution.

At $p$ choose identical local lifts in the strictly identified modules by the local second-layer theorem. Then $u_{t,p}-u_{u,p}=\gamma_p$ and $x_p=0$, so there is no contribution. At $t,u$ the chosen representatives vanish locally and only $x\cup h_{ab}$ contributes. At any other finite place the **combined difference** of the local expressions has zero invariant. To see this at a place ramified in $H$, restrict first to its completion in $H$, of degree a unit. The term involving $\gamma$ cancels, leaving $x\cup h_{ab}$ and the pairing of $(L_u-L_t)/p$ with $b$. The two lifts can be taken unramified after this restriction, since both coefficient representations have good unramified action there after restriction, and the local classes are unramified. The cochain $h_{ab}$ also factors through the unramified quotient there. Thus the combined cocycle inflates from the unramified quotient of cohomological dimension one. This applies as well at the other good places, proving (2).

All duality assertions used here concern finite modules, with no finiteness assumption on a Tate–Shafarevich group. See J. S. Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), Chapter I, and the explicit cochain convention in the parity proof.
