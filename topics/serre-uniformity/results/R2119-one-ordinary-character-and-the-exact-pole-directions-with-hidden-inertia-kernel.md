# Separating an ordinary character from all pole directions

Assume $h\ge2$, and keep the notation and hypotheses of [the full-depth weighted radicals calculation](R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count.md), now **without** fixing the degree-$N$ character in advance. In particular $N=p^h$, $m=p^{h-1}$, $F=K(\mu_N)$, $L=F M_{h-1}$, $P=B\times\Gamma$, and $u_q=s_q-h$ is arbitrary and nonnegative at every true pole. Put
$$
 R_\Gamma=\sum_{i=0}^{m-1}(1+p)^{-i}\gamma^i,\qquad
 C_{q,F}=R_\Gamma(1-c)e_\omega\mathfrak q_F,\qquad C_q=i C_{q,F}
$$
with $i$ the extension of divisors to $L$, $\mathfrak q_F$ below the chosen $\mathfrak q$ and $B_u=\operatorname{im}(D_u\to e_\omega\operatorname{Cl}(L))$ as before. As before, groups of ideals, units and multiplicative groups in projector formulas are tensored with $\mathbf Z_p$.

The following hypothesis includes $B_u=0$ and allows shallow as well as deep poles:
$$
 \begin{split}
 &p^{u_q}(1-c)e_\omega[\mathfrak q_F]=0
                       \quad\text{in }\operatorname{Cl}(F)\otimes\mathbf Z_p
                       \quad(q\in S),\\
 &\big(B_u[p]^P\big)^{c=-1}=0.                                     \tag{1}
 \end{split}
$$
Indeed $B_u=0$ implies the first line by the norm of ideals since the primes split completely in $L/F$. The action of $c$ preserves the $P$-invariants because it normalizes $P$.

**Theorem (proved).** Among all actual sources satisfying (1) at fixed $K,p,h$, even with different poles and multiplicities, the normalized diagonal character modulo $m$ and hence $L$ are common. If the family is nonempty, there is a unique normalized ordinary character $\eta^\circ:G_K\to\mathbf Z/(mN)$ underlying them in the sense specified below. It is unramified away from $p$. For fixed pole data obeying (1) and the indicated splitting in this common lower field, the full normalized characters passing the leading divisor test are parametrized by
$$
       \eta=\eta^\circ+m\sum_{q\in S} z_q\beta_q^\circ,
            \qquad z_q\in(\mathbf Z/N)^\times,                      \tag{2}
$$
where each $\beta_q^\circ:G_K\to\mathbf Z/N$ is anticyclotomic, trivial locally at $p$ and unramified off $q$. The ordinary character and its unit representatives need only exist for this assertion. We make no claim that it is the character of an integral elliptic source. The count below distinguishes the extra unramified directions from the visible inertias in (2).

## 1. Subtracting the divisors before taking the norm

By the first line of (1) choose a multiplicative element $a_q$ over $F$ with
$$
                   \operatorname{div}(a_q)=p^{u_q}(1-c)e_\omega\mathfrak q_F .
$$
We may apply the projectors $e_\omega$ and $(1-c)/2$ to $a_q$. Let $b_q=R_\Gamma a_q$. Its divisor is exactly $p^{u_q}C_{q,F}$ and its class modulo $N$ has character $\chi_{\rm cyc,N}\epsilon_K$, since $(\gamma-(1+p))R_\Gamma\in N\mathbf Z_p[\Gamma]$. The $N$-Kummer character over $F$ therefore extends uniquely to an anticyclotomic character $\beta_q:G_K\to\mathbf Z/N$. Indeed this character over $F$ is invariant under $G_K$ and anti-invariant under $c$. In inflation-restriction the groups $H^1$ and $H^2$ of $\operatorname{Gal}(F/K)$ with trivial coefficients $\mathbf Z/N$ have trivial $c$-action, since $F/\mathbf Q$ is abelian. Taking minus parts gives the claimed existence and uniqueness. The character is unramified away from $p,q$ by its divisor and the unramifiedness of $F/K$ there.

Take an actual normalized $\eta$ and its restricted $N$-Kummer representative $x$ on $L$ with
$$
               \operatorname{div}(x)
                  \equiv\sum p^{u_q}z_q C_q\pmod{N D_u},
                        \qquad z_q\in(\mathbf Z/N)^\times.
$$
The argument also applies to any normalized character satisfying this test, with the same local product and splitting conditions. Put
$$
        \eta'=\eta-m\sum z_q\beta_q,\qquad
        x'=x-\sum z_q i b_q .
$$
Here $i$ on multiplicative elements is inclusion. The lower character modulo $m$ has not changed, so $L$ has not changed. The element $x'$ represents $\eta'|_{G_L}/m$ and has divisor $N J$ with $J\in D_u$. The class $[J]$ lies in $B_u[N]$. Moreover $[J]$ transforms under $P$ by the cyclotomic character and is negated by $c$. To see this, the Kummer class of $x'$ transforms under $P$ by the cyclotomic character and under $c$ by $-1$. For $g\in P$ it follows that
$$
             g[J]=\chi_{\rm cyc,N}(g)[J],\qquad c[J]=-[J].
$$
In the first equality the cyclotomic scalar can be nontrivial modulo $N$. More precisely it acts trivially on the last nonzero $p$-multiple of $[J]$, since it is $1$ modulo $p$ on $P$. Thus if $[J]$ were nonzero, that last multiple would be a nonzero element of $(B_u[p]^P)^{c=-1}$, contrary to (1). We conclude that $[J]=0$, so $x'$ can be made an ordinary unit by subtracting $N$ times a multiplicative element of divisor $J$.

In particular $\eta'$ is unramified outside $p$, since $L/K$ is unramified there and the restricted radical is an ordinary unit. The original normalization at $p$ is a generator of the local anticyclotomic character group with values in $\mathbf Z/(mN)$. This follows by the logarithm on principal units in the unramified quadratic extension $K_p/\mathbf Q_p$. The rational direction and uniformizer are fixed by conjugation, and the norm-one direction is free of rank one over $\mathbf Z_p$. Since $m$ is divisible by $p$, the local character of $\eta'$ is still primitive and is a multiple by a unit congruent to one modulo $m$ of the original normalization. Divide by this unit to obtain $\eta^\circ$ with the prescribed normalization, unchanged modulo $m$.

## 2. Uniqueness and the normalized directions

The proof of [the full doubled field theorem](R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source.md) now applies to $\eta^\circ$. For clarity, the inputs after construction of the restricted radical are precisely the local product inertia, unramifiedness outside $p$, and an ordinary unit representative over $L$ for $\eta^\circ|_{G_L}/m$. Its norm to $F$ represents $\eta^\circ|_{G_F}\bmod N$ by transfer, of order $N$ already locally at $p$. As in [the pole clearing argument](R2119-one-full-doubled-field-and-one-count-with-unrestricted-deep-pole-support.md), this also suffices for the primitive unit at the bottom. It generates the ordinary $\chi_{\rm cyc,N}\epsilon_K$ unit eigensubgroup of order $N$. Thus the normalized character through degree $N$ is common by anticyclotomic descent and local normalization, so $L$ is common, even if the original pole sets differ. The argument dividing a cyclotomic difference before taking the anticyclotomic norm, the torsion norm and the no-capitulation proof of the full doubled field theorem then give uniqueness through degree $mN$. This also gives injectivity on extending the $\omega$-part of the $p$-class group from $F$ to $L$.

Write $t_q\in\mathbf Z/N$ for the unique scalar such that $\beta_q$ at $p$ is $t_q$ times $\eta^\circ\bmod N$ there. Then
$$
                      \beta_q^\circ=\beta_q-t_q(\eta^\circ\bmod N)
$$
is trivial at $p$, and the normalization of $\eta'$ gives (2). A change of $a_q$ with the stipulated projectors changes $b_q$ by an ordinary unit whose Kummer character is in the same ordinary eigensubgroup. The local correction therefore makes $\beta_q^\circ$ independent of that choice.

Conversely every choice of unit coefficients in (2) preserves the lower field modulo $m$ and the local normalization. For its restricted radical take an ordinary representative for $\eta^\circ|_{G_L}/m$, add $\sum z_q i b_q$ and subtract the indicated multiples of an ordinary representative of $\eta^\circ\bmod N$ over $F$, extended to $L$. This gives exactly the required leading divisor. Thus (2) describes precisely the possible characters subject to this test and the original splitting and local requirements, without fixing the character modulo $N$ in advance.

## 3. Counting the directions invisible to inertia

Put
$$
 \ell_q=\max(h-u_q,0),\qquad
 \alpha_q=p^{\max(u_q-h,0)}[C_{q,F}]
                \quad\text{in }e_\omega\operatorname{Cl}(F),\qquad
 V=\{q:\ell_q>0\},\quad I=S\setminus V,\quad
 A_V=\langle\alpha_q:q\in V\rangle.
$$
All the $\alpha_q$ are killed by $N$, by (1), and $\alpha_q$ for $q\in V$ is killed by $p^{u_q}$. They can equally well be computed by extension to $L$ by the injectivity just proved.

The inertia restriction of $\beta_q^\circ$ at $q$ has exact order $p^{\ell_q}$ by the divisor $p^{u_q}C_{q,F}$, whose selected coefficient after removal of $p^{u_q}$ is a unit. Indeed $F/K$ is unramified there, and over the local field containing $\mu_N$ the unit part contributes an unramified Kummer extension, while the valuation part has order $N/\gcd(N,p^{u_q})$ on inertia. All other directions vanish at this inertia. Hence two tuples have identical inertias precisely when their differences are $p^{\ell_q}t_q'$ coordinate by coordinate.

There is an exact identity of relation kernels
$$
           \sum_q p^{\ell_q}t_q'\beta_q^\circ=0
                        \quad\Longleftrightarrow\quad
           \sum_q t_q'\alpha_q=0.                                 \tag{3}
$$
Indeed the $N$-Kummer representative over $F$ on the left has divisor
$$
          N\sum_q t_q' p^{\max(u_q-h,0)} C_{q,F},
$$
since the normalization corrections are ordinary units. Vanishing of the character implies principality after division by $N$. Conversely, principality gives an ordinary unit representative. The Kummer class then lies in the cyclic ordinary eigensubgroup generated by $\eta^\circ\bmod N$. Its localization at $p$ is zero, whereas localization on that eigensubgroup is injective. Thus the class vanishes, and anticyclotomic descent gives the assertion over $K$.

For a fixed visible inertia tuple the number of possible fields in (2) is exactly
$$
     |A_V|\cdot
       \left|\left\{\sum_{q\in I} z_q\overline\alpha_q:
                                  z_q\in(\mathbf Z/N)^\times\right\}\right|,
                                                                        \tag{4}
$$
where bars mean reduction modulo $A_V$ and the empty sum gives one element. Indeed all lifts of a visible unit coefficient modulo $p^{\ell_q}$ are units and vary freely by $p^{\ell_q}t_q'$, contributing precisely the subgroup $A_V$ by (3). Each invisible coefficient still has to be a unit. Formula (3) gives exactly the displayed sum of sets in the quotient, with each coset contributing $|A_V|$ values. Distinct normalized characters give distinct fields by local surjectivity. The total number of fields passing the test is (4) times
$$
                         \prod_{q\in V}\varphi(p^{\ell_q}).
$$
If the degree-$N$ character has also been specified, impose the additional equation given by reducing (2) modulo $N$ before counting. Formula (4) refers to a fixed inertia tuple without that extra restriction.

In particular, if all $\alpha_q$ vanish, a specified inertia tuple leaves at most one field. Without this last vanishing, equality of inertias by itself does not remove the ambiguity (3). At $h=1$ the ordinary normalization after subtraction need not be primitive and this argument does not assert a common ordinary character.
