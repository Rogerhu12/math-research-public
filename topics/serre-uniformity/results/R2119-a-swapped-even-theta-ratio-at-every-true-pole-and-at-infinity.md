# The swapped even theta ratios are units at every pole and have a prescribed first term

Let $E/\mathbf Q$ be non-CM with a sufficiently large actual exceptional prime $p$, with no integrality assumption. Retain the profiles of the [archimedean period calculation](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md) with
$$
        r\ge40,\qquad \min(n,l_1,l_2,l_2-l_1)>(\log p)^2.
$$
Its exclusions have size $p^{o(1)}$. We use the basis $e_0,e_1,e_3$, the multiplicity description of the [even orbits](R2119-the-inertia-orbits-of-the-thirty-six-even-divisors.md), and $F=K\,\mathbf Q(E[2])$. Let $S$ denote the final-two-slot swap. For any mark $m$ in the free orbit, namely $(a,a,b)$ or $(a,b,a)$ with $a,b$ different nonzero elements of $V=E[2]$, put
$$
                         R_{\lambda,m}=s_m(A)/s_{Sm}(A)\in F^\times
$$
with the weight-eight forms of [the individual mass theorem](R2119-thirty-six-individual-finite-theta-null-masses-over-the-original-bitangent-field.md). These sections and their ratio are defined independently of integrality of $J=j(E)$. Neither value is zero by nonhyperellipticity. The swap on the label is defined whether or not it is itself in the Galois image.

**Theorem (proved).** Every such ratio is a unit at every place of $F$ over every true pole. At a place over a pole $q$, identify the unique nonzero toric two-torsion point with $t\in V$ by the local Tate chart. If $a,b$ are the two nonzero elements **different** from $t$, then
$$
     v_q(R_{\lambda,m}-1)
          = A_\lambda\frac{-v_q(J)}{p},\qquad
                       A_\lambda=\frac{n+1+l_1}{2},                \tag{1}
$$
with $v_q(q)=1$. This applies to either ordering of $a,b$ and either ordering of the ratio. At a complex embedding with $\log|J|_\infty\ge cp$ for a fixed $c>0$, take $t$ to be the nonzero angular two-torsion in the small-nome chart. The same four choices have small complex logarithms with
$$
    0<|\log R_{\lambda,m}|,\qquad
      \log|\log R_{\lambda,m}|=-A_\lambda L+O_c(L+\log p),
                 \qquad L=p^{-1}\log |Q|^{-1}.                   \tag{2}
$$
The unit assertion includes places where $t$ differs from the one used to choose the marks.

## 1. Which bits change under the swap

Use the characteristic convention $[\alpha,\beta]$ of the archimedean calculation in the period basis. In this convention $\alpha$ gives the restriction of the quadratic refinement to angular two-torsion and $\beta$ its restriction to the complementary half-periods. The angular two-torsion in the intermediate cube is spanned by using $t$ in each of its three slots, also after the odd quotient. The change of multiplicity basis to the dot product and swap keeps this subspace. On one slot of $V$ the odd refinement is one on each nonzero vector. The refinement translated by $x\in V$ therefore vanishes on $t$ exactly when the Weil pairing of $x,t$ is nonzero in $\mathbf F_2$, i.e. $x\ne0,t$. Thus precisely the four choices specified in (1) among the free marks have $\alpha=0$.

For each of the four, the difference $Sm-m$ in the dot product basis is $(0,t,t)$. The vector $(0,1,1)$ in multiplicity coordinates is the generator of the image of $S-1$ and so is unchanged under the swap-compatible change of basis. In the original intermediate coordinates $S$ interchanges the last two factors. Pair the angular shift $(0,1,1)/2$ with the three period indices $e_0,e_1,e_3$. Their pairings modulo two are $0,1,0$, since in the notation $(x,l,m')$ the functional is $l+m'\equiv l-m'\bmod2$, and the vertical entries of the basis are $2,-1,0$. In additive coordinates the character basis acts by its transpose on angular shifts. Consequently the two lower characteristic vectors differ by $(0,1,0)$.

At an arbitrary place the swap sends the character basis to $-e_0,e_1+e_0,e_3$. On angular two-torsion in the new coordinates its matrix is the transpose of this change. Hence it sends the upper vector $(\alpha_0,\alpha_1,\alpha_3)$ to $(\alpha_0+\alpha_1,\alpha_1,\alpha_3)$ modulo two, regardless of the lower vector. This is a statement about the action on the refinements induced by the intermediate cube at two. It does not require the swap to be a polarized automorphism on the quotient in characteristic zero.

## 2. The series in a Tate chart

Analytically the ratio is exactly the ratio of the two sixteenth powers. Indeed in the algebraic evaluation construction the comparison scalar is common to all labels: changes of symplectic basis carry the algebraic construction to the permuted label, and the analytic transformation law has only a common weight factor after the sixteenth power. The symplectic group is transitive on even characteristics. The constant therefore cancels.

The same quotient of series can be used at a finite pole. To specify the comparison, use the Tate basis $(\zeta_p,Q^{1/p})$ and a choice of $Q^{1/2}$ at two. For the symmetric logarithms of the period pairing write $\Omega=(\log Q)/(2\pi i p)\,G+C$ where $G$ is the integral period form of the archimedean calculation and $pC$ is an integral symmetric matrix, by the $p$-th powers of the periods. Its entries encode the fixed marked kernel in this Tate basis. The theta series are sums over
$$
   (k,i,j)\in\mathbf Z^3+\alpha/2,\qquad
    \zeta(k,i,j)\, Q^{D(k,i,j)/(2p)},\qquad
    D(k,i,j)=k^2+(k-i)^2+n i^2+l_1(i-j)^2+l_2 j^2,              \tag{3}
$$
where the phases come from $C$ and $\beta$ and have order dividing $8p$. For even characteristic opposite terms are equal. All choices of roots are made compatibly, enlarging the local field if needed.

Here are details justifying use of these series in both settings. Work over a cyclotomic field with the full marked elliptic Tate family of level $8p$, with the graph operator fixed by its matrix in that basis. The algebraic theta ratio is a meromorphic function there: the polarized quotient and both characteristics are algebraic from the marked family. The complex Fourier identity gives equality of formal Laurent expansions in $Q^{1/(8p)}$ by uniqueness, with algebraic coefficients. At a finite pole one can evaluate the identity by first clearing the two denominators. Indeed a rational function of the marked elliptic curve can on a dense open be written as a quotient of algebraic expressions in its Weierstrass coefficients and the marked torsion coordinates. To see this, use a Weierstrass frame with a nonzero differential and the coordinates of the marked basis, which specify the framed curve and its level, and take the invariant rational function in these coordinates. One can use the Tate Weierstrass equation after the usual change to short form. The pullback to the frame space is regular over a dense open of the modular curve, so one can choose such expressions regular there on the framed family, by taking an affine open with trivialized line of differentials. The Tate coefficients and the standard coordinate series of the marked points $\zeta_{8p}^aQ^{b/(8p)}$ converge for $0<|Q|_q<1$, as do (3) by positive definiteness. This is the ordinary Tate uniformization and its coordinate formulas (Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter V, §3). The cleared equality of series thus gives the equality wherever the denominators are nonzero, and by continuity at every point where the ratio and series quotient are regular. At a zero of an auxiliary denominator this last assertion follows by varying the parameter in the same Tate disk, since a nonzero analytic denominator has isolated zeros. The leading terms below in particular show regularity of the series quotient. The actual marked graph lies in such a chart, since its third-coordinate operator has no eigenline and the elliptic basis can be taken to be the Tate basis after geometric extension.

## 3. Leading terms at every true pole

The minimum in (3) can be read off exactly. For $(\alpha_1,\alpha_3)=(0,0),(0,1),(1,0),(1,1)$ respectively the minimizing $(i,j)$ modulo common sign is
$$
                     (0,0),\quad(0,1/2),\quad(1/2,0),\quad(1/2,1/2).
$$
Indeed these attain the separate minima of the last three squares in (3). For $i$ integral the first two squares have the same minimum at $i=0$ as their overall minimum for that parity of $i$ with $k$ prescribed modulo one: it is zero for integral $k$ and $1/2$ for half-integral nonintegral $k$. For $i$ half-integral nonintegral the minimum is $1/4$ for either choice of $k$ modulo one. Thus the minimal value is unchanged on replacing $\alpha_0$ by $\alpha_0+\alpha_1$.

There is no leading cancellation at a true pole $q$, where $q\ge2p-1$. For $i=1/2$ the minimizing $k$ is unique for fixed upper vector. For $i=0$, integral $k$ gives $k=0$ and nonintegral $k$ gives $k=\pm1/2$. Apart from opposite equal terms, the only possible ambiguity is $i=0$, $j=1/2$, $k=\pm1/2$. Those two phases have quotient $\pm\exp(\pi i v)$ with $v=\Omega_{03}$ real of exact order $p$ modulo $\mathbf Z$ as in the period calculation. The square of this ratio is a primitive $p$-th root. Thus the sum is a unit in residue characteristic different from $2,p$. These exponential phases denote algebraic roots of unity in the finite-place calculation. We have proved that the valuation is determined solely by the minimum. The transformation of $\alpha$ in §1 gives the unit assertion.

For the four choices with $\alpha=0$, arrange the lower vectors as $(b,0,d)$ and $(b,1,d)$, possibly by inverting the ratio. The two theta constants are $U+V_1$ and $U-V_1$ where the partial sums for the first characteristic use respectively even and odd $i$. The even sum starts with one. In the odd sum the minimum occurs at $i=1,j=0,k=0,1$ and the opposite terms. Indeed for $i=1$ the minimum of $l_1(1-j)^2+l_2 j^2$ is uniquely at $j=0$ since $l_2>l_1$. For $|i|\ge3$ the sum of the last three terms of (3) is at least $i^2(n+l_1/2)$ by completing the square. At $i=1,j=0$ the two minimizing phases have ratio
$$
                    (-1)^b\exp(\pi i(\tau+2w)),\qquad
                        \tau=\Omega_{00},\quad w=\Omega_{01}.
$$
Its square again has exact order $p$ by the period calculation. The sum with the two opposite terms is a unit. This gives $v_q(V_1)=(n+1+l_1)v_q(Q)/(2p)$. In the ratio of sixteenth powers the linear coefficient in $V_1/U$ is 32, a unit. This proves (1).

## 4. The complex first term

At infinity use the same parity split, summing the $k$ index first. Put $\vartheta=\theta[0,b](\,\cdot\,,\tau)$. For fixed $i,j$ the resulting term is a phase times
$$
   \exp\left(-\frac L2\big((n+1)i^2+l_1(i-j)^2+l_2j^2\big)\right)
                  \vartheta(iw+jv).
$$
Here $i$ in the argument denotes the integer index. The zero slot gives $U=\vartheta(0)(1+o(1))$. The two leading terms of $V_1$ add to $2\exp(\pi i\Omega_{11})\vartheta(w)$. The value at zero and the value at $w$ are bounded on both sides by factors $\exp(O_c(L+\log p))$. For the second, the simple zero of the elliptic theta is at a half-period, whereas $2w+\tau$ has exact order $p$ modulo $\mathbf Z$. Apply the elliptic product estimate of §2 of the archimedean calculation. All other slots cost a gap $\gg(\log p)^2$ in the quadratic expression relative to their respective leading orbit, because $l_2-l_1>(\log p)^2$ and for $|i|\ge3$ the completed square lower bound is $i^2(n+1+l_1/2)$. Outside a fixed box the additional cost grows at least quadratically in the indices times $(\log p)^2$. This dominates the elliptic upper bound $\exp(O_c((1+i^2)L))$ and permits the same uniform Gaussian tail summation as there. Therefore the leading orbit is accurate to relative $o(1)$ in both sums. Taking the small logarithm of the ratio of sixteenth powers proves (2), since its linear term is $32V_1/U$ up to sign.
