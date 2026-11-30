# The full $U_p$-series of the leading term at the opposite cusp

**会话核验：2026-11-30。** 使用[物理 Fourier 与唯一反旗](R1082-physical-two-cusp-fourier-and-unique-reverse-flag.md)及[三尖点的真实 Teich 归一](R1082-physical-three-cusp-teich-and-igusa-root.md)。根核对完整 nilpotent 纤维、路径标记及两个反边分支；投影始终在完整原数组上进行。

Use the genuine global theta series, the study prime $p>3$, the good-away projector and the tame ray of (F1)–(F3) and (K1)–(K4). Work in the marked array, transporting its tame test when an index is rescaled. Let $B(q)$ denote the residue of the far series $pf|S$ in the parameter $q$ of the descended tame curve, with the common Weil unit suppressed. Under (K2) its coefficient at $b>0$ is the negative of the full sum
$$
 \sum_{w,Q(X)=b}\frac{\phi_w^{(p)}(X)}{|\Gamma_w|}
       \sum_{e:\bar X e\ne e}\iota_e h(w_{\bar X e})\,q_p(t_{X,e}).
 \tag{1}
$$
The notation in the second sum means that $e$ runs over non-eigenlines; a line in the kernel is excluded. At $\bar X=0$ there are no terms. The source includes the same componentwise projection and tame sieve as (K2). Then
$$
                         U_p B=0.                                 \tag{2}
$$
In particular (2) holds for the entire far initial residual form under the bad hypothesis. The proof applies the physical old-space comparison after summing the complete set of admissible lines. It does not require a congruence for the Wilson quotient.

## The dependence on a nonzero nilpotent residue

Suppose $p\mid b$ and $\bar X\ne0$. Then $\bar X$ has rank one, image and kernel the same line $l$, and every $e\ne l$ maps to $l$. The final vertex of every two-edge path in (1) is $w_l$. For each incoming $e$ fix a compatible integral matrix frame and write $v_e$ for a lift of its line. By the single-edge formula of (F3), the scalar $t_{X,e}$ equals $\det(v_e,Xv_e)$ times a unit $\kappa(w,e,l)$ modulo $p^2$. This includes a possible sign and the determinant of the chosen frame. In (F3)'s coordinates the units are exactly the conversion from the upper-right entry to this determinant and the factor $u_A^{-2}$ of the actual cyclic generator. The path $A$ is uniquely $w_e\longrightarrow w\longrightarrow w_l$. Hence its label and every such unit are fixed once $w,e,l$ are fixed, even though the upper-right entry itself depends on $X\bmod p^2$. Tame transports compose along the same path; after the reverse transfer of (F3) the endpoint carries the single transport from $w$ to $w_l$.

Fix a primitive lift $v$ of $l$ and write $c_v=v(-v_2,v_1)$. Choose an integral unit $t_0$ lifting the scalar for which $\bar X=\bar t_0 c_{\bar v}$. There is a traceless integral $Z$ such that
$$
          X=t_0c_v+pZ,\qquad
 \det(v_e,Xv_e)=-t_0\det(v_e,v)^2+p\det(v_e,Zv_e).
$$
The minus sign follows from $c_v u=\det(v,u)v$. For units $a$, one has $q_p(a+pu)=q_p(a)-u/a\bmod p$. After fixing $t_0,v$, the total perturbation from $pZ$ therefore equals the sum over $e\ne l$ of
$$
       \frac{\det(\bar v_e,\bar Z\bar v_e)}
            {\bar t_0\det(\bar v_e,\bar v)^2}.
$$
Each summand is unchanged if its vector $\bar v_e$ is rescaled. Normalize the $p$ vectors by $\det(\bar v_e,\bar v)=1$. They are then exactly $u_0+k\bar v$ for $k\in\mathbf F_p$. The numerator is a polynomial of degree at most two in $k$. Its full sum vanishes because $p>3$. The factor $q_p(-t_0)$ occurs $p$ times and has zero sum as well. Thus the complete inner sum of (1) can be written
$$
              K(w,l)\,\iota_{w,l}h(w_l),\qquad
 K(w,l)=\sum_{e\ne l}
       \bigl(q_p(\kappa(w,e,l))+2q_p(\det(v_e,v))\bigr)\bmod p .
 \tag{3}
$$
This expression is independent of $t_0$, of $Z$, and of the lift $v$ used in the calculation, by the equality with the left side. The full contribution of frame choices survives in $K$. In particular (3) does not assert that $K=0$. Averaging the originally specified stabilizer choices, or making their specified transports on each marked vertex, makes (3) an honest scalar Iwahori function with the original fixed tame type. The identity remains valid for each fixed tame test before recombining the projected arrays.

## The two old Iwahori evaluations

At such $b$, let $\mathcal I(C)$ for an edge function $C(w,l)$ be the coefficient array summing $C(w,\ker\bar X)$ over the original primitive-at-$p$ norm-$b$ inputs. This incidence theta is the ordinary Iwahori theta test. In particular its good Hecke actions are those of the integral weight-two scalar Iwahori module on the coefficient side, as in (B4) and (F1). The condition $p\mid b$ commutes with every good-square correspondence. The rescaling $b=pn$ can be left until after this comparison. If performed beforehand, keep the $\left(\frac p\ell\right)$ in the middle coefficient of the half-integral Hecke recurrence or take good primes split in $\mathbf Q(\sqrt{-p})$ together with the fixed tame splitting conditions. This leaves inertia at $p$ of index at most two.

By the original simultaneous projector we need only the two true old edge functions $h(w)$ and $\iota_{w,l}h(w_l)$. Explicitly the two degeneracy images exhaust the residual original system at Iwahori level: each genuinely new weight-two Steinberg system there has reducible niveau-one inertial semisimplification at $p$, whereas the residual system of $h$ has distinct niveau-two inertial characters even after an index-two restriction. The prime-to-$p$ scalar tame space in question has only the original $h$, and the old Gram matrix has diagonal $p+1$ and off-diagonal $a_p(h)=0$ with the common fixed unit normalization. Thus this argument also holds integrally on the full old marked block. Restricting the good test primes to a fixed tame splitting field does not change the inertia comparison. The replacement takes place on the full array. It is not a conclusion about a single flag or a single projected value on a truncated set of norms.

For the first old function the condition $\bar X\ne0$ just removes the inputs $X=pX'$ from the scalar spherical theta sum. Both the full norm sum and the removed scalar rescaling, with its actual tame transport, vanish by the original old toric vanishing. There is no removed term if $p^2\nmid b$.

For the second old function distinguish the two possible norms.

* If $p\parallel b$, take a basis with $l$ the first line. Then
  $$
     X=\begin{pmatrix}pu&\beta\\p\gamma&-pu\end{pmatrix},
         \quad \beta\gamma\in\mathbf Z_p^\times .
  $$
  Passing to the neighboring lattice by $\operatorname{diag}(1,p)$ carries $X$ to
  $$
     X'=\begin{pmatrix}pu&p\beta\\\gamma&-pu\end{pmatrix}.
  $$
  This integral matrix is primitive and its unique residual kernel is the opposite edge. The construction reverses itself and preserves the norm $b$. At the tame places this is the actual edge isomorphism, with its transported marks. Thus summing $h(w_l)$ gives the same full old evaluation, with direction reversed. There is no extra factor $p$ and no division by $p$.
* If $p^2\mid b$, the same basis has $\beta$ a unit and $p\mid\gamma$. Divide the displayed $X'$ by $p$. The resulting integral $X''$ has norm $b/p^2$ and the upper-right entry condition is exactly that the distinguished reverse edge is a non-eigenline for $\bar X''$, with the convention that the zero matrix has no allowed edges. Conversely each such $X''$ and reverse edge gives the original primitive $X$. This is precisely the integral inverse one-step correspondence with the true scalar $p$ at the tame places. The multiplicity left on $h(w_l)$ is $p+1$ minus the number of residual eigenlines of $X''$. For unit norm it is constant on the entire norm and multiplies an old trace which vanishes. For nonzero nilpotent residue it is $p$, and for zero residue it is zero. This evaluates the full marked second old function modulo $p$ for every $b/p^2$.

There is no positive-definite norm-zero term on the primitive support. These computations prove (2) and keep the signed $137$ test and all previously prescribed tame ray restrictions. In a fixed squareclass calculation one must transport the full imprimitive packet through the original good projector as before. Equation (2) supplies a condition on the leading far component. A bound on its full Serre filtration or the nonvanishing of the original rank-two period does not follow from (2) alone.


## Root clarification on the comparison field

For the old-space comparison above keep the original unscaled index b and its complete marked array. Then the good Hecke operator is the original one before any b=pn substitution, and no study-prime-dependent auxiliary splitting field is required. Only after the projected primitive array is shown to vanish is its p-divisibility support read as U_p B. The alternative rescaling in the text is valid only with its displayed quadratic character retained.
