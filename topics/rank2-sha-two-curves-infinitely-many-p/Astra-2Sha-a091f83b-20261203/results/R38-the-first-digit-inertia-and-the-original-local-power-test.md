# The first-digit inertia is an explicit Artin–Schreier polynomial and detects a literal local power

Use the [whole-curve Lang character of R37](R37-whole-curve-lang-characters-for-the-original-low-order-robert-tests.md) for $h=1,n=2,p\ge7$. We keep the actual exponent functional $\lambda:k=\mathbf F_{p^2}\to\mathbf F_p$, $i+j\le2$, $u\in(\mathcal O/p^2)^\times$ and $m(u)$ of (1) there. Let $L=\Phi_2$, $q=p^2$, $e=v_L(p)=q(q-1)$, $A=R_d(P_2)$, and define the Kummer class
$$
 D=\prod_u(\sigma_{u^{-1}}A)^{N(u)m(u)}\pmod {L^{\times p}},
 \qquad \rho_D(v)=\log_{\zeta_1}(D,v)_{L,p}.                               \tag{1}
$$
The following gives both an explicit polynomial for the universal inertia and the precise condition for its vanishing.

On any unramified extension and any prime-to-$p$ lift $z$ in it, conjugating both Hilbert arguments by $\sigma_{u^{-1}}$ fixes $z$ and replaces $G(z+[u]P_2)$ by $G(z+P_2)$. Restoring the Weil root contributes $Nu$. Thus the whole curve character has the same closed-point values, and hence is identical, to the Lang character for $\rho_D$ and the **single** map $z\mapsto G(z+P_2)$ with the same Frobenius-adjusted lift. This argument applies also to $\tau$, the parameter at $O$: one can take $\tau$ as a rational function on an open curve excluding its other zeros and poles, and use finite étale Chebotarev there. It identifies the local inertia germs.

## The ramified character factors through an equal-characteristic quotient

In the wild group $\Gamma/\Gamma(2)\simeq\mathbf F_p^2$, the multiplier $Nu$ is $1\bmod p$ and $\bar u^{-1}$ is constant on each tame coset. The other two factors $\binom{e_1(u)}i,\binom{e_2(u)}j$ are polynomial of total degree at most two. In one cyclic direction the group-algebra sum $\sum_{s\in\mathbf F_p}\binom{s}{i}[\gamma^{-s}]$ is divisible by $(\gamma-1)^{p-1-i}$ in $\mathbf F_p[\mathbf Z/p]$. Indeed expand $[\gamma^{-s}]=(1+(\gamma-1))^{-s}$; through degree $p-2-i$ each summed coefficient is a polynomial in $s$ of degree at most $p-2$, with zero sum. Consequently (1), in $L^\times/L^{\times p}$, is a wild augmentation-ideal power of degree at least $2p-2-i-j\ge2p-4$ applied to principal units and their tame conjugates.

Write $\varpi=\tau(P_2)$ for the LT uniformizer. A wild element $\gamma=1+pb$ gives $v_L(\sigma_\gamma\varpi-\varpi)\ge q$: translation on the formal group by a first-layer point has this bound since $v_L(\tau(P_1))=q$. Since $L/\Phi$ is totally ramified and $\varpi$ is a uniformizer, expansion in powers of $\varpi$ with residue representatives fixed by $\gamma$ shows $(\gamma-1)U_L^j\subset U_L^{j+q-1}$ for $j\ge1$, with multiplicative notation for $U_L^j=1+\mathfrak m_L^j$. The principal-unit condition holds already for $R_d(P_2)$ by its normalization at $O$. Lifting the group-ring products integrally now gives a representative of $D$ in
$$
                     U_L^{\,1+(2p-4)(q-1)}.
$$
The displayed exponent is strictly larger than $e/(p-1)$ for $p\ge7$. Thus $\rho_D$ kills $U_L^e$. For an elementary check, if $v(a)+v(b)>pe/(p-1)$, the quotient $(1+a+ab)/(1+a)$ is a $p$-th power by the convergent logarithm and exponential. The two Steinberg relations for $-a(1+b)$ and $-a$ then give $(1+b,1+a)_p=1$. Apply this with $1+a$ our deep representative and $v(b)\ge e$.

We can therefore use the group of units of the ring
$$
           \mathcal O_L/p=k[\varpi]/(\varpi^e).
$$
Indeed its equal-characteristic coefficient field is the image of the unramified $\mathcal O_\Phi$; the uniformizer has an Eisenstein polynomial of degree $e$, which reduces to $X^e$. Over unramified extensions the same holds after extending $k$. In particular a canonically lifted varying point over an unramified field reduces mod $p$ to its actual residue point inside this constant field, even though its higher Witt components need not be constant.

## Explicit Artin–Schreier polynomial and its last break

Write $V=1+\varpi k[\varpi]/(\varpi^e)$. An additive character $\rho_D$ is zero on $k^\times$. For $p\nmid l,1\le l<e$, define
$$
   g_l(v)=-[\varpi^l]\,\varpi v'(\varpi)/v(\varpi).
$$
There exist unique $c_l\in k$ such that
$$
       \rho_D(v)=\operatorname{Tr}_{k/\mathbf F_p}
                     \sum_{\substack{1\le l<e\\p\nmid l}}c_lg_l(v).        \tag{2}
$$
Indeed these logarithmic coefficients are additive, and the other coefficients at $pl$ are $p$-th powers of those at $l$ (factor successively into $1-d\varpi^s$). The kernel of the logarithmic derivative consists of the $p$-th powers; and the non-$p$ coefficients can be assigned successively because the first term from $1-d\varpi^l$ is $ld$ for $p\nmid l$. This proves (2) by the nondegenerate finite-field trace.

Let $x=\tau(z)$ be the source local parameter and $j(x)=[-1]_{\widehat E}(x)$ its formal inverse. Let $\mathcal F(x,Y)$ be the reduced formal group law. In the punctured formal local ring truncated at $Y^e$,
$$
      \mathcal F(x,Y)=(-j(x))\,\bigl(1-Y/j(x)\bigr)\,V_0(x,Y),
      \qquad V_0\in k[[x,Y]]^\times .
$$
This is the formal factor theorem at the zero $Y=j(x)$, with unit quotient since the $Y$ derivative at $(0,0)$ is one. The factor $V_0$ extends over $x=0$ in the truncated Greenberg unit group, so its Lang character is unramified there. The scalar factor $-j(x)$ maps to the constant-field multiplicative group whose Lang character is trivial. It remains to evaluate $1-Y/j(x)$ with $Y=\varpi$. In the whole-curve construction $x$ is first pulled back along $q^M$ Frobenius. Such a pullback gives the same Artin–Schreier class since the coefficients are in $k$ and a $q^M$-th power differs from its argument by an Artin–Schreier coboundary.

The additive character on the affine line $z\mapsto1-z\varpi$ is exactly the Artin–Schreier cover with equation $y^p-y=P_D(z)$, where
$$
                  P_D(Z)=\sum_{\substack{1\le l<e\\p\nmid l}}c_lZ^l.        \tag{3}
$$
Indeed $g_l(1-z\varpi)=z^l$. On a finite extension of $k$ the Lang trace is computed by the norm to $k$ and (2), so it is the absolute trace of $P_D(z)$; these are precisely the arithmetic Frobenius values of the displayed cover. Finite étale Chebotarev identifies the two. Hence the universal local inertia of the preceding paper is exactly the inertia of
$$
                         y^p-y=P_D(1/j(x)).                                 \tag{4}
$$
If $P_D\ne0$, its Swan conductor is its highest nonzero degree. To see the break directly, the negative valuation $-m$ of the right side is prime to $p$. The totally ramified extension given by a root $y$ has $v(y)=-m$ with $v(j(x))=p$. Choose $1\le r<p$ and $s\in\mathbf Z$ with $-mr+ps=1$. The uniformizer $y^rj(x)^s$ changes under $y\mapsto y+1$ by valuation $1+m$. This gives the asserted unique (lower and upper) break. Thus zero universal inertia means $\rho_D$ kills all principal units. Equivalently the Kummer class of $D$ is unramified.

Finally the latter possibility forces the zero class. Indeed $Nu\,m(u)=\lambda(u)\binom{e_1(u)}i\binom{e_2(u)}j$ in $\mathbf F_p$. Under tame multiplication the $\mathbf F_p$-span of these weights is the standard $k^\times$-module with scalar characters $\omega,\omega^p$ after extending coefficients. With the inverse in $\sigma_{u^{-1}}$ the same two characters occur on the Kummer classes (1), not their inverses. In contrast the unramified line in $H^1(L,\mu_p)$ has tame character $\omega^{p+1}$: tame conjugation fixes its unramified Frobenius quotient and acts on $\mu_p$ by the norm. They are disjoint for $p\ge7$. Local reciprocity identifies a Kummer class whose Hilbert character kills units with this line. We have proved
$$
              \mathscr I_{A,m}=0\quad\Longleftrightarrow\quad
              P_D=0\quad\Longleftrightarrow\quad D\in L^{\times p}.         \tag{5}
$$
All $D$ in (1) are consequently literal local $p$-th powers if the original usual primary group for $d$ is infinite. Conversely a single nonzero coefficient in (3) for either original $d$ at any applicable inert prime forces its usual primary group finite there. The derivation identifies every coefficient through the character of the genuine finite-level Robert product. It does not imply a nonzero polynomial at infinitely many primes.

## Exact equivalence with the local residual order at every good inert prime

The whole-curve construction applies at every applicable inert $p$, including those for which $\eta(p)=-1$. One has an equivalence without the sufficient global badness hypothesis:
$$
 X_d\bmod p\ \in I^3M_d
 \quad\Longleftrightarrow\quad D_{i,j,\lambda}\in L^{\times p}
 \quad\text{for all }i+j\le2\text{ and }\lambda:k\to\mathbf F_p.           \tag{6}
$$
For the forward direction restriction preserves this residual inclusion. The preceding geometric closed-point tests at $h=1$ therefore vanish, and (5) gives the powers. For the converse take any element of the full residual local Tate-dual Iwasawa module. It lifts to the appropriate branch of norm-coherent local units as in R27 (valuation and root-of-unity characters are distinct from these two tame branches). For its finite level-two input $v_2$, moving $\sigma_{u^{-1}}$ in the finite R20 formula gives the low coefficient, after the chosen $\lambda$ and the common unit $|\Delta|^{2}$, as $\rho_D(v_2)$, extended linearly across scalar extension if necessary. If all $D$ are powers these coefficients all vanish for every dual test. Perfectness of the residual local pairing with the two free columns in R27 then places the primal class in $I^3M_d$. In particular the separately established original orders at $7$ and $11$ in R27, namely respectively one and two for each $d$, give real nonzero polynomials (3) among these low tests for both curves there. This uses the valid local computations at these specific inert primes and the tame-divisor noncollision there; the latter follows from their orders prime to $7,11$ on the good curve. It is not a propagation of those values to other $p$.