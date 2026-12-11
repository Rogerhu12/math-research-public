# Every Selmer height at each sufficiently high good projective level

Keep the setup of [the elementary-divisor theorem](R2119-all-elementary-divisors-of-the-high-level-selmer-invariants-and-the-full-galois-coinvariants.md) with good reduction at $p$ up to twist. In particular $t$ is any admissible receiver with infinite-order projective Frobenius, $e$ is its first principal index, $h$ is the original global principal index, $D$ is the set of denominator primes of $j(E)$ and $A_q=V_\infty^{G_{\mathbf Q_q}}$ for $q\in D$. Put
$$
     \delta_q=-v_q(j(E)),\qquad
     b_{q,m}=\max(0,m-v_p(\delta_q)),\qquad a(m)=\lfloor m/2\rfloor-1 .
$$
Use $C$ for a group of order $p$ and write $S_\infty(m)=\varinjlim_l S_l(m)$ under coefficient inclusion.

**Theorem.** At every
$$
                              m\ge\max(2,h,e+1)
$$
and **all** $l\ge1$ independently of $m$, the full Galois invariants satisfy
$$
        S_l(m)^{\Delta_m}\simeq
         \mathbf Z/p^{\min(l,a(m))}\oplus C^2
                    \oplus\bigoplus_{q\in D} A_q[p^{\min(l,b_{q,m})}].       \tag{1}
$$
Also
$$
        S_\infty(m)^{\Delta_m}\simeq
         \mathbf Z/p^{a(m)}\oplus C
                    \oplus\bigoplus_{q\in D} A_q[p^{b_{q,m}}].              \tag{2}
$$
These are isomorphisms of abstract groups, with a term of exponent $p^0$ denoting zero.

There is also a canonical statement concerning the growing cyclic summand. Write
$$
           \mathscr L=
           H^1(G_{\mathbf Q,\{p,t,\infty\}},V_\infty)_{\rm div}
                           \simeq\mathbf Q_p/\mathbf Z_p .
$$
At every $m\ge2$ the classes of $\mathscr L$ restricting into the local Kummer subgroup over a $p$-adic completion $F_m$ are exactly $\mathscr L[p^{a(m)}]$. At $m\ge\max(2,h,e+1)$ this is precisely the part of $\mathscr L$ restricting into $S_\infty(m)$, with restriction injective. In particular the exact threshold for the whole rational cyclic contribution of order $p^l$ at the coefficient prime is $m=2l+2$.

## 1. A surjective rational local coordinate

Use $H_l,H_l^0$ of §1 of the elementary-divisor theorem. These are the rational groups allowing ramification in $\Sigma=D\cup\{p,t,\infty\}$ and $\Sigma_0=\{p,t,\infty\}$ respectively. Write $B$ for the completed local point group over $\mathbf Q_p$ and $B^2$ for its free complement to $C$ of [the exact norm theorem](R2119-the-exact-norm-ideal-of-the-receiving-formal-group-along-the-good-projective-tower.md). Fix a generator $y$ of $B^2$ and define
$$
             \alpha_l:H_l\longrightarrow(\mathbf Q_p/\mathbf Z_p)[p^l]
$$
by local Tate pairing at $p$ against the Kummer class of $y\bmod p^l$.

The restriction of $\alpha_l$ to $H_l^0$ is surjective. For $l\ge2$ take a class of order $p^l$ there by §2 of the elementary-divisor theorem. If its value had order at most $p^{l-1}$, multiplying the class by $p^{l-1}$ would make it pair trivially against both $y$ and the torsion in $B$. Hence this multiple would be Kummer at $p$. It is also Kummer at $t$ since the quotient by the local Kummer subgroup is killed by $p$ there. This is impossible since the rational Selmer group intersects $pH_l^0$ trivially by §3 of the elementary-divisor theorem. Surjectivity for $l=1$ follows by reducing a height-two class with unit value: reduction multiplies the pairing value by $p$ by compatibility of the Weil forms.

By local duality and projection, membership in the local Kummer group after restriction to $F_m$ is equivalent to annihilating the norm of $B(F_m)$. For $m\ge2$ this norm is exactly $p^{a(m)}B^2$ by (1)–(2) and §4 of the exact norm theorem. Therefore the condition is precisely
$$
                                  p^{a(m)}\alpha_l(z)=0.                   \tag{3}
$$

The coordinate is compatible with coefficient inclusions on $H_l$ and the target: the local test reduces to the same point at the preceding height. It induces a homomorphism
$$
           \alpha_\infty:H^1(G_{\mathbf Q,\Sigma_0},V_\infty)
                                   \longrightarrow\mathbf Q_p/\mathbf Z_p.
$$
Its restriction to $\mathscr L$ is an isomorphism. Indeed the group on the left is a divisible line plus $C$ by (6) of the elementary-divisor theorem without denominator primes. Its subgroup killed by $p^l$ maps onto the subgroup killed by $p^l$ on the right for every $l$. A homomorphism from the divisible line to itself is multiplication by a $p$-adic integer. If it were divisible by $p$ then already the image of the group killed by $p^2$ would have exponent at most $p$, a contradiction. Condition (3) passes to this direct limit: local membership in the limiting Kummer image is membership at some finite height after coefficient inclusion, and (3) is unchanged upon such inclusion. This proves the local assertion for $\mathscr L$.

## 2. The remaining rational coordinates

For $q\in D$ take the inertia value map on the unramified coefficient system, writing $F_q$ temporarily for its Frobenius matrix,
$$
            \rho_{q,l}:H_l\longrightarrow
                       L_{q,l}=H^1(I_q,V_l)^{\operatorname{Frob}_q}
                                \simeq\ker(F_q-q:V_l\to V_l).
$$
The last isomorphism uses a choice of tame pro-$p$ generator. By $\det F_q=q$ the identity
$$
                     -\operatorname{adj}(F_q-1)F_q=F_q-q
$$
shows that $L_{q,l}$ has the same elementary divisors as $A_q[p^l]$: in dimension two taking the adjugate preserves the two Smith valuations. The joint kernel of these maps is $H_l^0$. By the order calculation (5) of the elementary-divisor theorem they are jointly onto. The stronger joint map
$$
      H_l\xrightarrow{\,(\alpha_l,(\rho_{q,l})_{q\in D})\,}
       (\mathbf Q_p/\mathbf Z_p)[p^l]\oplus\bigoplus_{q\in D} L_{q,l}         \tag{4}
$$
is therefore surjective by §1. Its kernel has order $p^2$, and (4) splits with kernel $C^2$. Indeed by (1) of the elementary-divisor theorem applied at any sufficiently high auxiliary field height, the source has exactly the elementary divisors of the target together with two further copies of $C$. The kernel intersects $H_l[p]$ in dimension at least two by comparing the two subgroups killed by $p$. Thus it equals $C^2$. Comparing dimensions after reduction modulo $p$ now shows that these two classes are independent modulo $p H_l$, so projection to their coordinates splits the kernel.

## 3. Restriction and all invariant classes

By (6) and §2 of [the invariant theorem](R2119-the-full-galois-invariants-of-the-selmer-groups-at-high-projective-levels.md), for $m\ge h$ each invariant Selmer class comes by restriction from a unique element of $H_l$. At $t$ the condition is automatic for $m\ge e+1$. At $q\in D$ the precise condition is the vanishing of $p^{b_{q,m}}\rho_{q,l}$ by the inertia index in §3 there. At $p$ we have (3), valid at all the completions by rationality. Thus the desired subspace is the preimage under (4) of the indicated coordinate subgroups. Its elementary divisors give (1).

For (2), the map from $S_l(m)$ onto $S_\infty(m)[p^l]$ has kernel the Kummer image of $C$ since there is no other localized $p$-primary torsion over $K_m$ by §2 of the invariant theorem. Taking $\Delta_m$-invariants preserves this surjection by $H^1(\Delta_m,C)=0$ from §1 there. Thus the order of $S_\infty(m)^{\Delta_m}[p^l]$ is the order in (1) divided by $p$ for all $l$. These orders stabilize and give (2). Finally restriction on the rational $V_\infty$ cohomology is injective by (6) of the invariant theorem and exactness of direct limits. For the classes of $\mathscr L$ the only remaining test at these $m$ is (3), proving the final assertion.
