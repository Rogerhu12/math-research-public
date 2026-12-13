# The exact opposite tame first derivative and a two-dimensional Fourier reciprocity law for the original ordinary source

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and let $G$ be the original rational function in its old CM marking. Write $t(d)=\overline{\epsilon(d)}$, $T_d=d\Omega/f$, $D=\partial G$, and $E_1^*$ for the completed zeta in the invariant differential. Take either factor of a sufficiently large ordinary split prime $p=\pi\bar\pi$. On functions on $E[\pi]$ put
$$
   (\mathcal F_\pi h)(Y)=\sum_{T\in E[\pi]}e_p(T,[f/\pi]Y)\,h(T),
                         \qquad Y\in E[\bar\pi].
$$
Here $[\pi]^{-1}$ is taken on the opposite torsion line. Use the same convention with $\pi,\bar\pi$ exchanged. Define a fixed meromorphic elliptic function and a completed function by
$$
   H_E(Y)=f^{-1}\sum_d t(d)E_1^*(T_d)K_1(fY,T_d,1),\qquad
   B(Y)= f^{-1}D(Y)+E_1^*(fY)G(Y)-H_E(Y).                            \tag{1}
$$
The sum runs over the units at the old conductor. In the [original Kronecker normalization](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md), $H_E$ is defined over a fixed old field. The torsion readings of $B$ are algebraic. For both orientations the actual first-layer identities are
$$
   \mathcal F_\pi D=\frac{\pi^2}{t(\pi)}B,\qquad
   \mathcal F_\pi B=\frac{\pi^2}{p\,t(\pi)}D.                          \tag{2}
$$
In particular $B\pm p^{-1/2}D$ are transported to the same combination on the other line with multipliers $\pm\pi^2/(p^{1/2}t(\pi))$. The same original derivative on the other line occurs in (1), with coefficient precisely $1/f$.

Take a generator $T$ on the $\pi$ line and $S=\bar T$ on the $\bar\pi$ line at a fixed complex embedding. For a function $h$ let $h^\pi_\chi=\sum_{j\ne0}\chi(j)h([j]T)$ and use $S$ for the opposite sum. If $\chi$ is nontrivial, then, with the root of unity and the additive character specified below,
$$
           |B^\pi_\chi|=p^{-1/2}|D^\pi_\chi| .                         \tag{3}
$$
The equality holds at every compatible complex embedding in absolute value. For the tautological primitive $\chi=\omega$ and a marked place $\lambda$ over $\pi$, put $\lambda^c$ for its complex conjugate place over $\bar\pi$. If the original usual primary is infinite then one has on the *same* $\pi$-torsion table
$$
       v_\lambda(D^\pi_\omega)\ge 5-1/(p-1),\qquad
       v_{\lambda^c}(B^\pi_\omega)\ge 3.                              \tag{4}
$$
The second inequality uses the correct inverse tame character on the opposite connected line.

## The differentiated fixed section

With $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\rm real}$ and the reduced Kronecker theta $\Theta$, the [fixed one-sided section](2026-12-13-every-noncentral-entry-of-the-genuine-one-sided-fourier-table-is-a-study-prime-unit-on-the-short-conductor-family.md) is
$$
 S_0(X,Y)=f^{-1}\sum_d t(d)e^{-fY\overline{T_d}/A_\Lambda}\Theta(X+T_d,fY).
$$
The exact old Fourier sign gives $S_0(0,Y)=G(Y)$: theta is symmetric and the old dual sum $f^{-1}\sum_d t(d)K_1(fY,T_d,1)$ equals $G(Y)$. Apply the one-sided distribution formula with variable $x$ and $X=\pi x$. The transform of $G(x+T)$ equals
$$
        \pi t(\pi)^{-1} e^{-X\overline{fY}/A_\Lambda} S_0(X,Y)
$$
for nonzero $Y$, using the actual lifts and the pairing convention of the cited section. Thus the transform of $D(T)$ is $\pi^2 t(\pi)^{-1}$ times $\partial_X S_0(0,Y)-\overline{fY}G(Y)/A_\Lambda$.

In the equianharmonic lattice the logarithmic derivative of the reduced odd theta is the Weierstrass $\zeta$: its possible holomorphic linear correction vanishes by the order-three symmetry. The theta quotient therefore gives the exact identity
$$
     (\partial_2-\partial_1)\Theta(z,w)=(\zeta(z)-\zeta(w))\Theta(z,w).
$$
Using symmetry, differentiate the old sum at $z=fY,w=T_d$. Differentiation of its exponential factor contributes $-\overline{T_d}/A_\Lambda$ in the $z$ derivative. The resulting identity is
$$
 \partial_X S_0(0,Y)-\overline{fY}G(Y)/A_\Lambda
       = f^{-1}\partial G(Y)+E_1^*(fY)G(Y)-H_E(Y).
$$
The old scalar in the last sum is exactly the *completed* $E_1^*(T_d)$. Each $K_1(fY,T_d,1)$ is elliptic in $Y$, with algebraic residues and old translation character. These properties and zero old trace determine the meromorphic function algebraically; the old completed zeta values are algebraic by the CM torsion formula. At $Y=O$ the possible pole of $H_E$ cancels because $\sum t(d)E_1^*(T_d)=fG(O)=0$. Its unit weight is $-1$, so its value there vanishes. The product $E_1^*(fY)G(Y)$ extends continuously with value zero, since $G$ vanishes to order six. Both sides of the first identity in (2) vanish at this frequency by the distribution law or the unit action.

The two transforms compose to $p$ times the identity. Indeed moving $[f/\pi]$ through the alternating pairing introduces its conjugate on the first line, which is just $[f/\bar\pi]$ there. Orthogonality then leaves the identical input point. Since $t(p)=1$, the two scalars $\pi^2/t(\pi),\bar\pi^2/t(\bar\pi)$ have product $p^2$. Applying the first identity in both directions proves the second, and then gives the stated eigencombinations.

## The two genuinely matched marked places

Let $\zeta=e_p(T,S)$ and write $c_{\bar\pi}\in\mathbf F_p^\times$ for $f/\bar\pi$ acting on $T$. Multiplying the reverse formula in (2) by $\chi(j)$ and summing over $Y=[j]T$ gives
$$
 B^\pi_\chi
    =\frac{t(\bar\pi)}{\bar\pi^2}\,
         \chi(-c_{\bar\pi})^{-1}\,\tau_\zeta(\chi)
                       D^{\bar\pi}_{\chi^{-1}},\qquad
 \tau_\zeta(\chi)=\sum_{j\ne0}\chi(j)\zeta^j .                        \tag{5}
$$
The minus sign is due to $e_p(S,T)=\zeta^{-1}$. At the complex embedding $\bar\Omega=u\Omega$ for a six-unit $u$. Conjugation of the old $d$-sum gives $G^c=t(u)^{-1}G$ since $t(\bar d)=\overline{t(d)}$; the rational differential gives the same scalar for $D$. Thus $D^{\bar\pi}_{\chi^{-1}}$ is the conjugate of $D^\pi_\chi$ times a unit of modulus one. Changing either primitive generator changes only a root-of-unity factor in a multiplicative sum. Equation (3) now follows from (5) and $|\tau_\zeta(\chi)|=\sqrt p$. The same argument at the other complex embeddings applies after changing generators and the old embedding.

For clarity about the arithmetic input to (4), the unit-restricted trivial-tame measure of the formal $G$ equals the one-variable CM $p$-adic $L$-function up to an Iwasawa unit and the shift from weight $n$ to $n-1$. Indeed on positive $r\equiv0\bmod p-1$ its moment is $\Omega_p^r\partial^rG(O)(1-\psi(\mathfrak p)^{r+1}/p)$. The old lattice sum is $6f^r r!\Omega_\infty^{-r-1}L(\bar\psi^{r+1},r+1)$ for the derivative. Comparison with [Coates, Liang and Sujatha, Proposition 2.4 and (32)](https://arxiv.org/pdf/0901.3832) gives the unit $6\Omega_p^{-1}\langle f\rangle^r$ in the same differential; these $r$ are dense in $\mathbf Z_p$. A consistent fixed change of differential only changes the corresponding period units. Their factorization (32) and parity therefore give valuation at least four for the unit moment of $\langle x\rangle$ if the whole usual primary is infinite. Its actual derivative resolvent is that moment times the differential unit times $\tau(\omega)$ by the [finite marking formula](2026-12-13-two-small-positive-weight-moments-and-one-tame-jacobi-carry-give-a-quadratic-first-layer-test-for-the-original-ordinary-critical-value.md). This Gauss sum has valuation $1-1/(p-1)$ at the tautological place. This proves the first part of (4). At $\lambda^c$ the character $\omega^{-1}$ is tautological on the opposite line. Thus the $D^{\bar\pi}_{\omega^{-1}}$ in (5) has the same lower bound there. At that place $\tau_\zeta(\omega)$ has valuation $1/(p-1)$ and the displayed denominator has valuation two. This yields the second part of (4). The two oriented inequalities, even together with (3), do not bound the valuation at a growing family's specified Teichmüller embedding by themselves.