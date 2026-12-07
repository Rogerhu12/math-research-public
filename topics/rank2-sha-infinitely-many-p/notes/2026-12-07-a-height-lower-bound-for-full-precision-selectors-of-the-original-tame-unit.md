# Global selectors for the actual tame elliptic unit have height at least a constant times their precision

Fix $j=1$ or $3$, $E_j:y^2=x^3+37^j$, $K=\mathbf Q(\sqrt{-3})$, $\mathfrak f=2\sqrt{-3}(37)$, and a sufficiently large inert $p$. Let $F=K(\mathfrak f p)$, $L=K(E_j[p])$, $G=\operatorname{Gal}(L/K)$ and $m=|G|=p^2-1$. The residual CM character identifies $G$ with $\mathbf F_{p^2}^{\times}$, with full image already on the inertia at $p$. In particular $[F:L]=1296$. Let $u=N_{F/L}({}_{(5)}z_{\mathfrak f p})$ be the norm of the original global unit of [R1250](../results/R1250-three-global-tame-digits-and-the-coupled-fifth-local-digit.md). Write $\omega$ for one of the two Teichmüller embeddings of this character, and $\omega^p$ for the other. We use the additive notation $Yu$ for the multiplicative action of an integral group-ring element on a unit.

Fix an integer $b\ge1$. Suppose $Y\in\mathbf Z[G]$ reduces modulo $p^b$ to an element supported on $\{\omega,\omega^p\}$, nonzero modulo $p$ on this pair. The two coordinate embeddings are conjugate, so both are units there. With constants independent of $Y$ and $p$, for all sufficiently large $p$ we have
$$
 \|Y\|_1\gg_b p^{b+2},\qquad \|Y\|_2\gg_b p^{b+1},
             \qquad h(Yu)\gg_b p^b .                                  \tag{1}
$$
The last inequality uses the actual absolute logarithmic Weil height and the archimedean values of this particular unit. It survives every integral choice of representatives modulo $p^b$ and every correction giving an exact multiplicative relation among these units. It rules out an $o(p^b)$ height argument based on such a selector. By itself it neither determines the explicit comparison of two positive constants nor establishes divisibility in the full global unit lattice. The exponent $b=3$ is the global necessity supplied by R1250 under an infinite usual primary group. R1252's fourth local digit does not upgrade that global exponent.

## Integral representatives at the required precision

Write $k=\mathbf F_{p^2}$ and $\mathcal O=W(k)$. Fourier inversion on the group of order $m$ over $\mathcal O/p^b$ gives the exact coefficient classes
$$
 Y_g=\operatorname{Tr}_{\mathcal O/\mathbf Z_p}(c\omega(g)^{-1})\pmod {p^b},
                      \qquad c\in(\mathcal O/p^b)^\times .             \tag{2}
$$
Here $m^{-1}$ is included in $c$. Partition $k^\times$ into its $p+1$ cosets modulo $\mathbf F_p^\times$. The residual trace in (2) is identically zero on exactly one of these lines. On each of the other $p$ lines the complete coefficient residues form a unit multiple of the order-$(p-1)$ Teichmüller subgroup $H\subset(\mathbf Z/p^b)^\times$. This follows by factoring the scalar Teichmüller unit out of the trace over $\mathbf Z_p$.

For fixed $b$, uniformly in $a\in(\mathbf Z/p^b)^\times$, a positive proportion of $aH$ lies between $p^b/4$ and $p^b/2$ for all large $p$. For $b=1$ the assertion is immediate. For $b\ge2$, Bourgain–Chang, Corollary 4.4, gives a power saving over $p$ in $\sum_{h\in H}\exp(2\pi i d a h/p^b)$ for every fixed nonzero integer $d$ and all $p>|d|$, uniformly in $a$. Their powers $x^{p^{b-1}}\bmod p^b$, $1\le x<p$, are precisely $H$ because they are roots of $T^{p-1}-1$ and represent the distinct nonzero residues modulo $p$. Approximating a fixed continuous nonnegative function supported inside $(1/4,1/2)$ and of positive integral by a trigonometric polynomial gives the assertion. At least $c_b p^2$ physical coefficients thus have absolute value at least $p^b/4$ in every integral lift. This proves the two coefficient norm bounds of (1).

[Bourgain–Chang, *Exponential sum estimates over subgroups and almost subgroups of $\mathbf Z_q^\ast$, where $q$ is composite with few prime factors*, Corollary 4.4](https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf)

## Which complex characters read the norm of the original unit

Choose a generating complex character $\rho$ of $G$ corresponding to the finite cyclic CM character, and label the characters by $\rho^k$. The order-six subgroup of $G$ has a fixed integral Ramanujan sum operator $C$ which acts by $6$ on characters with $(k,6)=1$ and by zero on the others. Its coefficient $\ell^1$ norm is $8$. This follows by summing the two primitive sixth roots to the powers $0,\ldots,5$, giving $2,1,-1,-2,-1,1$. Set $T=CY$. Its selected coefficient is multiplied by $6$, and (2) gives $\|T\|_2\gg_b p^{b+1}$.

Every retained character has conductor exactly $\mathfrak f p$. Indeed the finite part away from $p$ of the residual CM character is the original order-dividing-six twist of the type-one CM character (the finite unit from the choice of primary generator is also in $\mu_6$). The original character has conductor $\mathfrak f p$ as in R1250; raising to $k$ prime to six preserves every one of its old local kernels, including the last nontrivial conductor quotient. At $p$, a retained $k$ is not zero modulo $m$, and its character is tame and nontrivial. Its order is divisible by six, since $6\mid m$ and $(k,6)=1$, so it is nonreal.

For a fixed complex embedding above $K$ put $\lambda(g)=\log|g u|$ and take the unnormalized finite Fourier transform on $G$. The norm defining $u$ turns the Fourier transform into the full ray sum on $F$. Kato's formula (15.5.1) identifies its absolute value at a retained $\chi$ with a fixed normalization times $|25-\chi((5))^{-1}|\,|L'(\chi,0)|$, up to reversing all character labels. All the characters are primitive, so no deleted Euler factor is present. For the completed finite-order Hecke $L$-function of the fixed imaginary quadratic field, the gamma pole at zero and the functional equation give
$$
       |\widehat\lambda(\chi)|\asymp p\,|L(1,\bar\chi)| .             \tag{3}
$$
Indeed the square root of the absolute conductor including $|d_K|$ is a fixed constant times $p$, and the smoothing modulus is between $24$ and $26$. Both comparison constants are independent of the conductor prime. In particular $C$ annihilates every exact rational relation on $u$, since $\widehat\lambda$ does not vanish on its support.

[Kato, *$p$-adic Hodge theory and values of zeta functions of modular forms*, (15.5.1)](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=138)

## An inverse second moment at the edge of the critical strip

For precisely this family,
$$
        \frac1m\sum_{(k,6)=1}|L(1,\rho^k)|^{-2}\ll 1 .               \tag{4}
$$
Here $k$ runs modulo $m$. Put $s_0=1+(\log p)^{-2}$. The classical zero-free rectangle for the nonreal Hecke characters of the fixed field gives
$$
 \left|\log|L(1,\chi)|-\log|L(s_0,\chi)|\right|\ll 1
$$
uniformly on the retained characters. We include the short deduction. Zaman's Theorem 1.1 and its exceptional-zero statement exclude zeros within $c/\log p$ of the real segment $[1,s_0]$ with $|\operatorname{Im}s|\le1$ for this nonreal family. The logarithmic derivative of the completed primitive function at $2+it$, taking real parts in its Hadamard formula, bounds the number of zeros with $|\operatorname{Im}\rho-t|\le1$ by $O(\log(p(3+|t|)))$. The Euler product at real part two and the fixed gamma factor give the same upper bound on the right side, and each zero in the interval contributes a positive term bounded below by a fixed constant. Subtraction of the logarithmic derivative at $2$ from that at real $s\in[1,s_0]$ cancels the constant in the Hadamard expansion. The $O(\log p)$ nearby zeros contribute $O((\log p)^2)$ in total by zero-freeness. The remaining differences are $O(1/|\operatorname{Im}\rho|^2)$ per zero, with total $O(\log p)$. The gamma terms in this difference are bounded. Integrating over the chosen interval proves the claim.

It suffices to average at $s_0>1$. Enlarge the nonnegative sum to all characters of the full ray group of order $1296m$, using in every case the Euler factors at $\mathfrak f p$ removed. This makes no change on the retained characters. Expand the reciprocal by its absolutely convergent Möbius series on ideals. Ray-class orthogonality and absolute values bound its normalized second moment by
$$
 \sum_{\text{ray classes }B}
 \left(\sum_{\substack{\mathfrak a\in B\\(\mathfrak a,\mathfrak f p)=1}}
                   (N\mathfrak a)^{-s_0}\right)^2 .
$$
Since $K$ has class number one, write ideals as $(a)$ with one generator up to six units. If two ideals are in the same ray class, their generators are congruent modulo $p$ up to multiplication by one of the six units. Dropping the other congruences bounds the last display by a fixed constant times $\sum_r A_r^2$, where $A_r=\sum_{a\equiv r\bmod p,\ a\ne0}|a|^{-2s_0}$ and $r$ runs through $\mathcal O_K/p$. For $r\ne0$ choose the shortest representative $a_r$ in a fundamental hexagon of $p\mathcal O_K$. Every other representative has norm in the complex plane at least a fixed multiple of $p$, and a lattice annulus of radii $hp,(h+1)p$ contains $O(h+1)$ representatives. Thus
$$
 A_r\ll |a_r|^{-2s_0}+p^{-2s_0}/(s_0-1).
$$
For $r=0$ only the second term is needed. The representatives are distinct, and the sum of $|a_r|^{-4s_0}$ is bounded by the convergent full lattice series of exponent four. It follows that $\sum_r A_r^2\ll 1+(\log p)^4/p^2$. The enlargement from $m$ to $1296m$ changes the bound by a fixed factor. This proves (4).

[Zaman, *Explicit estimates for the zeros of Hecke $L$-functions*, Theorem 1.1](https://arxiv.org/pdf/1502.05679)

## Recovering the lower bound for the full height

Use counting measure on $G$. Let $J$ have Fourier transform $1/\widehat\lambda$ on the support of $C$ and zero elsewhere. Equations (3) and (4) with Parseval give $\|J\|_2^2\ll p^{-2}$. In the convolution below one can replace $T$ by the sequence $T(g^{-1})$ to use the left Galois action on $\lambda$; inversion preserves all coefficient norms and the retained character set. Since $T$ is supported on that set in Fourier space, Young's inequality gives
$$
 \|T\|_2
    =\|J*(\lambda*T)\|_2
    \le\|J\|_2\,\|\lambda*T\|_1 .
$$
The entries of $\lambda*T$ are the logarithms of the absolute values of the conjugates of the corresponding unit. As $u$ is a unit, the sum is zero and the Weil height equals $\|\lambda*T\|_1/(2m)$; the second set of complex embeddings is complex conjugate to the first and gives the same absolute values. Consequently
$$
               8h(Yu)\ \ge h(Tu)\gg_b p^b ,
$$
as asserted. In particular a small coefficient norm modulo $p$, followed by arbitrary corrections to reach precision $p^b$, cannot produce an actual $o(p^b)$ height at the advertised precision.

For the original $F$, take an integral selector supported modulo $p^b$ on the two rational pairs belonging to $E_1,E_3$ and nonzero modulo $p$ on one of them. Norming to its $L_j$ preserves that pair. The other pair does not factor through the same $G$: the restriction at $p$ is one of the two identical local CM embeddings, so factoring through $G$ would force that same power $1$ or $p$ on all of $G$, contradicting the distinct old $37$-inertia label. Equivalently, one may multiply by a fixed old-character projector to separate the two labels. The norm grows the height by at most the fixed degree $1296$. This proves the same power lower bound for the original full ray unit with a two-curve selector. If an operator is nonzero first at level $p^a$, divide its integral coefficients by $p^a$ and apply the proof at $b-a$ before multiplying heights back.

[R1252, the whole-Selmer bound from the two local coordinates](../results/R1252-an-exact-selmer-bound-from-the-native-tame-coordinates.md)