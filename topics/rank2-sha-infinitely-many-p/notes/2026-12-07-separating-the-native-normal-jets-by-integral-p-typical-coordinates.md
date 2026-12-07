# Separating the native normal jets by integral $p$-typical coordinates

Use the two fixed marked CM sources on $E_{\pm506}$ and the integral Selmer determinant in [R1262](../results/R1262-the-entire-selmer-determinant-and-both-integral-native-coefficient-windows.md). Write $q=p^2$, where $p$ is a sufficiently large inert prime of good reduction, and let $s$ be the dimension of the residual usual Selmer group in that result's normalization. The unramified coefficient ring $\mathcal O$ contains the old tame marks and $\mu_{q-1}$, and $v(p)=1$. The old marked divisor of the signed unit $\Phi$ extends as étale sections. An arbitrary norm-compatible local unit also has an integral universal Coleman lift by Tsuji, Proposition 5.2 ([seminar version, Proposition 2.2](https://swc-math.github.io/notes/files/DLSTsuji1.pdf)).

## Integral coordinates through degree $q-1$

On the marked deformation disk put $R=\mathcal O[[u]]$. Start with the strict central CM parameter with logarithm $Y+O(Y^q)$ and $[t]Y=tY$ for $t\in\mu_{q-1}$. Lift it to the formal group over $R$ and apply the tame weight-one idempotent. This still restricts to the same central coordinate and gives an integral fiber parameter. Let $e$ be the invariant differential with leading coefficient one in it. The tame action on the deformation space is change of framing. Compatibility with old markings can also be seen using endomorphisms $\alpha_i\in O_K$ congruent to one modulo the old conductor and converging to $t$ at $p$. Their prime-to-$p$ isogenies transport every old section, and their actions on the framed formal deformation converge to the stabilizer action.

Write the invariant logarithm as $L(Y)=Y+\sum_{n\ge2}b_nY^n$. For $2\le n<q$, $n\ne p$, successively remove the term $b_nY^n$ by substituting $Y'=Y+b_nY^n$. For $p\nmid n$ the needed integrality follows from $\omega=dL$. If $n=kp$ with $2\le k<p$, relative Cartier gives in this same partially normalized coordinate
$$
 [Y^{kp-1}](\omega/dY)=\mathscr H\bigl([Y^{k-1}](\omega/dY)\bigr)^p
 \pmod p.
$$
Indeed relative Cartier extracts the indices $kp-1$ and carries the invariant differential to $\mathscr H$ times the Frobenius twist of the normalized differential. The right side vanishes since $b_k$ was removed. Thus $kp\,b_{kp}\in pR$ and $b_{kp}\in R$. The shears preserve the tame character because $b_n$ has character $t^{1-n}$. Each shear restricts to the identity on the center. With $U=pb_p$,
$$
 L(U,Y)=Y+(U/p)Y^p+O(Y^q),\qquad U\mapsto t^{1-p}U.                \tag{1}
$$
The same Cartier calculation for $k=1$ gives $U\bmod p=\mathscr H$ in the Hodge frame $e$. The Hasse invariant has a simple zero on the supersingular deformation disk, and $U$ is zero at the characteristic-zero CM section. Hence $R=\mathcal O[[U]]$. Make every coordinate substitution also in the entire original function. Set
$$
 J_i(U)=[Y^i]\partial_Y\log\Phi_U(Y),\qquad
 f_m(U)=[z^m]\partial_z\log\Phi_U(Y(U,z)),\quad z=L(U,Y).
$$
All $J_i$ are integral. The $f_m$ are coefficients of forms of weight $m+1$ in the frame $e$. The derivative defining $J_i$ is the coordinate derivative.

Write the Kodaira–Spencer factor as $k(U)dU$, using the polarization trivialization, and the projected horizontal connection on $e$ as $\beta(U)dU$. The CM action scales the polarization by its norm. Hence the character of the Kodaira–Spencer differential is $t^2/Nt=t^{1-p}$, exactly the character of $dU$. The projected connection form on this eigenframe is invariant because the complementary line is the horizontal continuation of the CM complementary line. Since the order of $t^{1-p}$ is $p+1$ as $t$ ranges through $\mu_{q-1}$,
$$
 k(U)\in\mathcal O[[U^{p+1}]]^\times,\qquad
 \beta(U)\in U^p\operatorname{Frac}(\mathcal O)[[U^{p+1}]].
$$
The rational formal Taylor series suffices for the latter assertion. For $0\le h<p$ the value of the $h$th covariant raising operator on $fe^w$ at the origin is thus $k(0)^{-h}h![U^h]f$ in the resulting frame. Terms from the varying weights in an iterated connection begin beyond these degrees. Both displayed scalar factors are units.

## The two native diagonals

For $1\le l<p$ put $m=l(p-1)$. The residue formula for Lagrange inversion gives
$$
 f_m(U)=\sum_{a=0}^{l}(-1)^a {m+a\choose a}(U/p)^a
                        J_{(l-a)(p-1)}(U).                           \tag{2}
$$
Indeed $\partial_z\log\Phi\,dz=\partial_Y\log\Phi\,dY$ and $z^{-m-1}=Y^{-m-1}(1+(U/p)Y^{p-1})^{-m-1}$ through the required degree by (1).

The two native covariant rows are
$$
 p^{l-1}{\rm GM}^{l}f_m(0),\quad
 p^{l-1}{\rm GM}^{l-1}f_m(0)\ \in p^s\mathcal O .                 \tag{3}
$$
Here are the hypotheses needed to apply the augmented determinant of R1262. On every universal local Coleman unit these functionals are integral: in (2) the terms with $a<l$ are integral after scaling, and the coefficient for $a=l$ contains the factor $\binom{lp}l\in p\mathbf Z$. The unit $m!/p^{l-1}$ identifies them with covariant evaluations of the $m$th invariant derivative of the logarithmic derivative. To see their reductions directly, put $g=\partial\log\Phi$ with $\partial$ invariant. In the relative special fiber
$$
 \partial^{l(p-1)}g=\mathscr H^{l-1}(\mathscr H g-g^p).
$$
For $l=1$ this follows from $(\partial+g)^p=\Phi^{-1}\partial^p\Phi$ and $\partial^p=\mathscr H\partial$. The identity for general $l$ follows by applying $\partial^{p-1}$ repeatedly. Apply the normal derivatives of orders $l$ or $l-1$ at the center. The terms of these orders involve only $g(0)$ and its Frobenius, since $\mathscr H$ has a simple zero and no derivative of $g^p$ contributes. Thus the residual functionals vanish on the respective finite Kummer lines of R1262; the conjugate coefficient line retains its external Frobenius.

The full equivariance of the covariant reader on arbitrary units is $\rho^{m+1+h}\bar\rho^{-h}$, with $h=l,l-1$: invariant differentiation contributes its Hodge character, and each covariant raising contributes the ratio of the two CM characters by the polarization. This can equally be checked on the CRT isogenies above and then by continuity on the stabilizer of the CM center. The lift being used is Tsuji's functorial lift. For the signed geometric unit itself its identification with the étale continuation of its full tame divisor follows also by the norm: the universal isogeny transports the old sections by the prescribed Frobenius. The ratio of the norm and the transported unit has empty relative divisor and equals one at the origin by pairing opposite kernel points using $\Phi(-Q)=\Phi(Q)^{-1}$ and $\Phi(O)=1$. Thus Proposition 2.2 applies with the unramified action retained. Twisting the continuous integral functional by its full weight produces the integral Iwasawa row, whose residual tame characters in the two cases are $\omega,\omega^p$. Appending this row to the determinant presentation of R1262 puts the augmented value in $p^s$, proving (3).

Set $B_k=[U^k]J_{k(p-1)}$ for $k\ge0$ and $C_k=[U^{k-1}]J_{k(p-1)}$ for $k\ge1$, with $C_0=0$. The original centered mass $B_0$ vanishes in characteristic zero on each of the two curves. For either $X=B$ or $X=C$, expansion (2) and (3) give
$$
 \sum_{k=0}^{l}(-1)^{l-k}{lp-k\choose l-k}p^{k-1}X_k\in p^s\mathcal O.
$$
The initial term is zero and the coefficient on $p^{l-1}X_l$ is one. Successive substitution therefore gives
$$
 \boxed{v_p(B_l),\,v_p(C_l)\ \ge s-l+1\qquad(1\le l<p).}           \tag{4}
$$
On the hypothesis of an infinite whole usual primary group the respective bounds use $s\ge4$ and $s\ge5$.

## Shifted diagonals for a fixed positive twist

Fix $t\ge1$, $p>2t+2$, and set $V_t=\rho^{t+1}\bar\rho^{-t}$. Write $s_t$ for the dimension over $\mathbf F_{p^2}$ of its residual Selmer group with its integral Bloch–Kato conditions. For the residual local line of the dual $W_t=V_t^*(1)=\rho^{-t}\bar\rho^{t+1}$, use [Calegari–Emerton–Gee–Mavrides, Sections 3.3 and 3.5](https://math.uchicago.edu/~emerton/pdffiles/explicitBDJ.pdf) with $r_0=t$, $r_1=t+1$, $J=\{1\}$. The tame exponent $N=(t+1)p-t$ has digits $(p-t,t)$, and the second exponent is $N'=(p-t)p+t$. Neither digit equals $p$, so $\mu(J)=J$. Theorem 3.5.3 selects the dual coordinate of the Artin–Hasse generator of degree $N$ in the residual finite line for $W_t$. Local Tate duality makes this coordinate vanish on the finite Kummer line for $V_t$. As a functional on local units it is a unit times $J_{N-1}(0)$, with the unramified transport of coefficients: evaluation of the Coleman series at the first primitive division point gives the first level unit (Tsuji, Theorem 2.1), $N<q-1$, and logarithmic differentiation extracts its degree-$N$ Artin–Hasse coordinate since $p\nmid N$ and the other exponent is larger. Passing from $\pi^{q-1}=p$ to the CEGM convention $\pi^{q-1}=-p$ scales the parameter by an unramified unit of $(q-1)$st power $-1$ and transports the unramified character factor. The exponent remains $N$. The residual crystalline finite line here is the reduction of the integral finite lattice: the residual representation has no invariants, the finite lattice is saturated and the rational crystalline finite space has dimension one.

Put $l=t+1+h<p$ and extract $p^h[U^h]$ in (2). Only $a\le h$ contribute, giving an integral functional on every universal local unit. Its reduction is
$$
 (-1)^h{(t+1+h)(p-1)+h\choose h}J_{N-1}(0)
 ={t+h\choose h}J_{N-1}(0)\pmod p .
$$
The binomial coefficient on the right is a unit. The tame exponent $l(p-1)+1+h(1-p)=N$ is independent of $h$. The full weight determines the twist of the integral linear functional as in (3). At the fixed old places the residual character has the same local setup as the source for $V_t$: on potentially good inertia the action is by CM units $\{\pm1\}$, and the quotient $\rho/\bar\rho$ is unramified there. In the smoothed reader $25+5^N\equiv30\bmod p$, so smoothing is invertible at sufficiently large $p$. The determinant applied to the residual finite kernel gives $p^h[U^h] f_m\in p^{s_t}\mathcal O$. Formula (2) expands this in $p^i[U^i]J_{(t+1+i)(p-1)}$, $0\le i\le h$, with diagonal one. This yields
$$
 \boxed{v_p\bigl([U^h]J_{(t+1+h)(p-1)}\bigr)\ge s_t-h.}            \tag{5}
$$
For $t=r=2,3$ on the positive and negative twist respectively, the centered value $J_{(r+1)(p-1)}(0)$ is a unit by [the cyclic isogeny trace](2026-12-07-the-original-normal-contact-on-every-cyclic-inert-isogeny-shell.md). Indeed $dL/dY=1+O(Y^{q-1})$ on the CM section. Consequently (5) with $h=0$ gives $s_r=0$ for that fixed positive twist at all sufficiently large inert primes. The usual Selmer dimension of $E_{\pm506}$ occurs in (4).
