# An archimedean exclusion from the ordinary dyadic disk and the signs of the original half products

Let $p>37$ be a sufficiently large nonsplit-normalizer prime of a non-CM elliptic curve over $\mathbf Q$, and $J$ its rational invariant. Then
$$
 \boxed{\quad
 \begin{gathered}
      p\equiv19,27,31,47\bmod56,\qquad
      \operatorname{den}J\text{ a square},\qquad J\equiv1\bmod4
                              \\[2pt]
                    \Longrightarrow\quad J<1728 .
 \end{gathered}\quad}                                                     \tag{1}
$$
The congruence on $J$ is in $\mathbf Z_2$. For integral $J$ the conclusion is $J<0$ for sufficiently large $p$, by the known lower bound for the height (or by the open image theorem on the finite positive interval).

There is no restriction on the actual Cartan quadratic field or on the number and size of the even-order poles. There is also a restriction on the actual archimedean marking, given below, with a two-label conclusion when $(p-1)/2$ is prime. The argument compares a single point with the CM curve of discriminant $-7$.

## 1. The ordinary comparison at two

Throughout take $p\equiv3\bmod4$ with $(-7/p)=-1$, which holds in all four classes of (1) by quadratic reciprocity. Write $s=(p-1)/2$, $G=\mathbf F_p^\times/\{\pm1\}$ and $F=\mathbf Q(\zeta_p)^+$. We use $R_i=\sigma_i R$ for the [signed half-product ratios](R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md), with adjacent colors $i,ai$ for a fixed generator $a$ of $G$. Let $P$ be the original point on $X_{\rm ns}^+(p)$ and $P_*$ the CM point of invariant $J_*=-3375$ (see [Bajolet–Bilu–Matschke, Table 1](https://arxiv.org/pdf/1212.0665)). The CM Cartan is nonsplit since $p$ is inert, and its normalizer contains the rational Galois action by functoriality of the endomorphism action. The marked CM point is thus rational. It has no poles. All functions used here are defined at both points.

The two marked points have the same reduction modulo four on the smooth coarse model at two. Indeed for any odd $J$ take the good model
$$
                         y^2+xy=x^3+B,\qquad
               j=1/(-B-432 B^2)
$$
by Hensel lifting, uniquely with $B$ odd. Its invariants are $c_4=1$ and $\Delta=-B-432B^2$. This model is a quadratic twist locally, which does not change the Cartan marking. Since $J_*\equiv1\bmod4$, the two models agree modulo four. On the common special fiber the trace is odd and has absolute value one by Hasse (also by counting on this equation), with Frobenius discriminant $-7$. Modulo $p$ Frobenius must be inside the Cartan since the other coset has trace zero, and its centralizer specifies that Cartan uniquely. The finite étale $p$-torsion and the pairing lift uniquely across the nilpotent thickening to modulus four. Hence the two marked reductions agree, by using matched symplectic bases after an unramified extension and then taking the quotient.

By §4 of [the odd-order pole theorem](R2119-an-unconditional-square-class-restriction-on-all-odd-order-poles-for-every-large-prime.md), the $R_i$ are units off the cusps at two. Consequently $R(P)/R(P_*)$ belongs to $1+4\mathcal O$ at every dyadic place. Its quadratic Hilbert symbol there with any ordinary unit of $F$ is trivial. In fact a square root of $1+4b$ is $1+2t$ for $t^2+t=b$, an étale quadratic algebra, so every unit is a norm. All odd finite valuations of the ratio are even by the denominator hypothesis and the translated orders of the same theorem. Thus Hilbert reciprocity gives
$$
 \left(\operatorname{sgn}_2 R_i(P)+\operatorname{sgn}_2 R_i(P_*)\right)_{i\in G}
       \ \perp\  \left(\operatorname{sgn}_2 \sigma_i u\right)_{i\in G}
                   \quad (u\in\mathcal O_F^\times),                     \tag{2}
$$
over $\mathbf F_2$, with $\operatorname{sgn}_2$ zero for positive and one for negative. No narrow class number assumption enters (2).

## 2. The two real types in a fixed pairing frame

Use the basis of torsion arguments $(x\tau+y)/p$, fixing the cyclotomic embedding accordingly. Fix a reference norm form of determinant $A$ (determinant of the symmetric matrix). Its transforms in symplectic frames have determinant $A$. Since $-A$ is nonsquare and $p\equiv3\bmod4$, take $h_0$ with $h_0^2=A$.

For $J>1728$ use $\tau=it$ with $t>0$ and call the type $+$. For $J<1728$ use $\tau=p/2+it$ and call the type $-$. These choices follow from the real $j$-line: the first path runs from the square lattice to the cusp as $t$ goes from one to infinity. On the second path the translate of $1/2+i/2$ is equivalent to the square lattice and $j$ tends to $-\infty$ at infinity, so continuity suffices. In either basis complex conjugation acts as $(x,y)\mapsto(-x,y)$ modulo $p$, up to a common sign. It is a reflection in the normalizer, so the transported norm form has no mixed term. Write it as
$$
                         Q_h(x,y)=(A/h)x^2+h y^2 .
$$
Only the sign class of $h$ matters. Indeed determinant-one changes normalizing the Cartan preserve the signed colors, and the form is unique up to its two signs after determinant normalization. In $G$ there is a unique $c$ such that $[h]=[h_0]c^2$. Use representatives so the change from the reference diagonal form can be effected by $(x,y)\mapsto(cx,y/c)$, transporting the marking and the transversals together. Flipping the sign of the transported form does not change a signed color or the ratios. Equivalently choose the reference identification for the transported forms by this determinant-one map.

For $u\in\mathbf F_p^\times$ put $\varepsilon(u)=1$ if the least positive representative is $>s$, zero otherwise. Put
$$
 H(v)=\varepsilon(v)+\varepsilon(v/2),\qquad
 E_c(v)=\varepsilon(cv)+\varepsilon(v/c)
$$
in $\mathbf F_2$. These functions descend to $G$, and $H(v)$ is the parity of the least absolute representative. Here $E_c$ is independent of the sign of $c$. Parametrize colors by $i=[4h_0 v^2]$ and write $T_b f(v)=f(bv)$, $\Delta=T_{\sqrt a}+1$ on $G$ (squaring is bijective). If $S_{\pm,c}$ denotes the vector of signs of $R_i$ at that type and marking, then
$$
       S_{+,c}=S_{+,1}+\Delta E_c,\qquad
       S_{-,c}=S_{+,1}+\Delta(E_c+T_cH).                                \tag{3}
$$

To check the first formula use the even lifts $(2x,2y)$, $0\le x,y<p$, in the half products of signed descent, §1. We may compare their $p$-th powers $Y_i=R_i^p$, since $p$ is odd. On a rectangular lattice, for $x\ne0$ the leading sign of $g_{(2x/p,2y/p)}^p$ up to roots of unity is $-(-1)^{\varepsilon(x)}$. The initial minus sign is followed by just one negative-exponent factor when $2x/p>1$. More precisely the elementary prefactor after raising to $p$ is minus a $p$-th root of unity times a positive real power of $q$, and the extra leading factor for $2x/p>1$ contributes minus a $p$-th root. When $x=0$ the leading phase is $i_{\mathbf C}^p(-1)^{\varepsilon(y)}$ with $i_{\mathbf C}^2=-1$, from $2i_{\mathbf C}\sin(2\pi y/p)$. Each color has exactly one opposite pair on each axis since $s$ is odd. The common imaginary factors cancel in the ratios, and the residual $p$-th root is real, hence one, by reality of the marked ratios. The functions are units on the entire path, so these limiting signs determine their signs there.

For the change of frame the sign differences do not depend on the chosen representative of an opposite pair, as negation changes both signs. Off the axes the two pairs with second coordinates of opposite signs cancel in the comparison since the change depends only on $x$. On the axes of the reference form the half labels for color $i$ are $\pm v$. Thus the total change on the two axes is $\varepsilon(cv)+\varepsilon(v/c)$, and comparing adjacent colors gives $\Delta E_c$. To check the second formula one may instead cross the cusp in parameter $q^{1/p}$ from positive to negative real values, keeping the diagonal frame fixed. The change is the parity of the order of the ratio there. By §1 of the odd-order pole theorem the single-row parity at color $i$ is the sum of $H(b)$ over $[4(A/h)b^2]=i$, hence $H(cv)$ here. The order computation uses just the $x$-axis for this parity and is valid for the scaled diagonal form as well. This proves (3).

For $P_*$ take the translate of $\tau_*=(1+\sqrt{-7})/2$ with real part $p/2$. The CM norm on the labels is proportional to $y^2+(7/4)x^2$ over $\mathbf F_p$, by reducing the norm of $x\tau+y$. Thus its label $m$ in place of $c$ satisfies
$$
                       m^4=4/7\quad\text{in }G.                         \tag{4}
$$

## 3. A forced period

Write $C(b)=\sum_{v\in G}H(v)H(bv)$ over $\mathbf F_2$. We claim that if $J>1728$, then
$$
                                C(7b)=C(b)\quad(b\in G).                \tag{5}
$$
In (2) use all the conjugates of the circular unit $C_2=\zeta_p^{1/2}+\zeta_p^{-1/2}$. Its sign exponent in embedding $i$ is $H(i)$ since the real value is $2(-1)^i\cos(\pi i/p)$. In the variable $v$ this first tests the translates of $H(v^2)$. They span exactly the translates of $H(v)$. In fact the group ring $\mathbf F_2[G]$ has Frobenius automorphism which squares the group labels, and every ideal is stable under this automorphism and its inverse, since squaring preserves the ideal and the automorphism has finite order.

Write correlation of $f$ against $H$ as $\sum_v H(v)f(bv)$, so translations of $f$ translate this function of $b$. By (2) and (3) the correlation of $E_c+E_m+T_m H$ is constant: its adjacent difference is zero and $\sqrt a$ generates $G$. Apply $1+T_{1/2}$, using
$$
               (1+T_{1/2})E_c=(T_c+T_{1/c})H.
$$
The result is
$$
                  (T_c+T_{1/c}+T_{1/m}+T_{m/2})C=0 .                  \tag{6}
$$
Inverting the argument and adding, since $C(b^{-1})=C(b)$, gives
$$
                    (1+T_2)(T_{1/m}+T_{m/2})C=0 .
$$
The sum of $H$ on every coset of $\langle2\rangle$ is the same. Indeed $H(v)=\varepsilon(v)+\varepsilon(v/2)$ telescopes around a coset, giving zero or one according as the final representative returns with the same sign or opposite sign. This depends only on the order of $[2]$ and the lift $2$. The same constancy of coset sums follows for $C$ by its definition. Hence $(T_{1/m}+T_{m/2})C$ has zero sum on each such coset. Being constant on each coset of odd size it vanishes identically. Now $m^2/2$ is a period, so its square $1/7$ by (4) is a period as well. This proves (5).

## 4. Arithmetic exclusions and the negative-type labels

For $1\le v\le s$ we have
$$
             H(v)+H(7v)=\lfloor 7v/p+1/2\rfloor\bmod2.
$$
The support of this difference consists of the two intervals
$$
                  (p/14,3p/14),\qquad (5p/14,p/2).
$$
For $p=28n+19$ these contain respectively $2n+1$ and $2n+2$ odd integers. Therefore $C(1)+C(7)=1$, contradicting (5). This handles the classes $19,47\bmod56$.

Also $H(4v)$ on these representatives is the indicator of $(p/8,3p/8)$. Its pairing with $H(v)+H(7v)$ has parity
$$
     \lfloor3p/14\rfloor-\lfloor p/8\rfloor
             +\lfloor3p/8\rfloor-\lfloor5p/14\rfloor .
$$
This is the parity of $C(4)+C(4/7)$. Adding $56$ to $p$ changes the integer by $12-7+21-20=6$. At $27$ the integer is $5-3+10-9=3$ and at $31$ it is $6-3+11-11=3$. This proves the contradiction in the two remaining classes of (1).

More generally (5) cannot hold if $-1\in\langle2\rangle$ modulo $s$. In this case inversion in $\mathbf F_2[G]$ is a power of Frobenius. The coefficient vector of $C$ is the group ring product of that of $H$ with its inverse-label transform. At each character over $\overline{\mathbf F}_2$ the two factors vanish together. Thus $C$ and $H$ have the same character support, as $s$ is odd. A period of $C$ is a period of $H$, excluding $7$ by the first of the two intervals. This extends the implication to this order condition whenever $p\equiv3\bmod4$ and $(-7/p)=-1$.

Finally in type $-$, (6) becomes
$$
                  (T_{1/c}+T_{c/2}+T_{1/m}+T_{m/2})C=0 .
$$
For every character $\chi$ of $G$ over $\overline{\mathbf F}_2$ at which $C$ has nonzero Fourier coefficient one has
$$
                    \chi(c)=\chi(m)\quad\text{or}\quad
                                \chi(c)=\chi(2/m).
$$
Indeed the two values of $x^{-1}+x/\chi(2)$ coincide, giving these two roots. In the progressions of (1), $C$ is nonconstant as proved above. If $s$ is prime some such character is faithful, so the actual horizontal label is one of $[h_*]$ and $[7h_*]$, with $[h_*]=[h_0]m^2$, by (4). These correspond to the two ends of the same negative-type CM path.

The comparison does not exclude all negative-type points or points in the other dyadic disk. It uses the even-order hypothesis at every finite pole.
