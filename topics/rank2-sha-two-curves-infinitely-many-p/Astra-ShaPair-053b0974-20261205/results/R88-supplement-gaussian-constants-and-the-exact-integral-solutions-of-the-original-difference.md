# Gaussian constants and the integral solutions of the original finite difference

Use the actual opposite division fields and the trace-zero primitive of [R88](R88-the-original-trace-zero-primitive-and-its-exact-two-prime-integrality.md). Write $K=\mathbf Q(i)$, $\mathcal O_K=\mathbf Z[i]$, $p=\pi\bar\pi$, $n=j-1$, and $K_j=K(E'[\bar\pi^j])^{\mu_{p-1}}$. The choice of $p$ is any sufficiently large split study prime allowed there. Put $Q=p^n$ and use the same marked row, clearing $C$, generator $\sigma$, complete tame-fibre sums $A_{r,j}$, weighted sums $D_{r,j}$, and $X_{r,j}=D_{r,j}/Q$. Take $K_1=K$ and $X_{0,1}=0$.

For each depth there is a single class $\bar t_n\in\mathcal O_K/\pi^n$ for which
$$
 E_{r,j}:=D_{r,j}/\bar\pi^n=\pi^n X_{r,j}
           \equiv\bar t_n\pmod{\pi^n\mathcal O_{K_j}}
 \qquad(r\bmod Q).
$$
In particular every finite layer admits an integral solution $Y$ of the actual equation $(\sigma-1)Y=A_{0,j}$ whose difference from $X_{0,j}$ is at most $1/\sqrt2$ at **every** complex embedding, independently of $p$ and $j$. The compatible classes $\bar t_n$ specify the unique constant needed for a compatible integral tower. In the original embedding,
$$
       \lim_n\bar t_n=C\bar\pi\, M'_{d,p}(0)\quad\text{in}\quad
              \mathcal O_{K,\pi}^{\wedge}=\mathbf Z_p.                 \tag{1}
$$
In particular the product on the right belongs to this base ring even if its construction used a completed unramified coefficient ring.

Indeed the full $\bar\pi$-integrality from R88 makes every $E_{r,j}$ globally integral. Also $(\sigma-1)E_{0,j}=\pi^n A_{0,j}$. Since $K_j/K$ is unramified at $\pi$, the invariant ring of $\mathcal O_{K_j}/\pi^n$ under the full cyclic group is $\mathcal O_K/\pi^n$. To see this, localise at all primes above $\pi$. The group permutes these transitively, so an invariant tuple is determined by one entry invariant under its decomposition group. At that prime the extension is unramified. Expansion in powers of the base uniformizer with Teichmüller digits shows successively that the invariant digits are exactly in the base residue field. This proves descent without dividing by a group order and gives the same class at every prime above $\pi$ and for every conjugate $r$.

The exact trace relation for $X$ gives $\operatorname{Tr}_{K_{j+1}/K_j}E_{r,j+1}=pE_{[r],j}$. Consequently $\bar t_{n+1}\equiv\bar t_n\bmod\pi^n$ by tracing the congruence at depth $n+1$ and cancelling $p$. At the original prime R85 identifies $D_{r,j}$ modulo $\pi^n$ with $C\bar\pi^j M'_{d,p}(0)$; removing $\bar\pi^n$, a unit there, gives (1).

Choose a lift $t_n\in\mathbf Z[i]$ of $\bar t_n$ in the centred fundamental square of the lattice $\pi^n\mathbf Z[i]$. Its complex absolute value is at most $p^{n/2}/\sqrt2$. Then
$$
                Y_{r,j}=X_{r,j}-t_n/\pi^n
$$
is integral at every finite place by the displayed congruence, and it satisfies the same difference equation as $X_{r,j}$. All its complex conjugates differ from the corresponding conjugates of $X_{r,j}$ by at most $1/\sqrt2$. In fact **all** integral solutions in $K_j$ at the given index have this form with $t_n$ an arbitrary lift of $\bar t_n$. The difference of two solutions is in $K$; multiplication by $\pi^n$ makes that difference integral, and its reduction is the prescribed class.

For any choice of such lifts, the required transition $\operatorname{Tr}_{K_{j+1}/K_j}Y_{r,j+1}=\bar\pi Y_{[r],j}$ holds exactly when $t_{n+1}=t_n$, since $p/\pi=\bar\pi$. Thus there is a globally integral, trace-compatible tower of solutions with unrestricted constants precisely when the value in (1) is the image of a **single Gaussian integer** under the chosen embedding into $\mathbf Z_p$. Each finite truncation admits a compatible tower by using a lift at its greatest depth in every layer. The independent nearest-lattice choices give the uniform Archimedean bound at individual depths. Finally $\operatorname{Tr}_{K_j/K}Y_{r,j}=-\bar\pi^n t_n$. Imposing zero trace at every depth requires the fixed integer to be zero, which recovers exactly the original condition $M'_{d,p}(0)=0$. Archimedean estimates unaffected by adding a bounded constant at a single depth cannot distinguish the two cases, and produce no assertion of nonvanishing across study primes.


## Verification and use

The complete source is immutable blob `74cdd47b049b285cf15b8c5e482ea47b6f6d7945`. The dedicated overall reviewer wrote the proof; the root independently checked the invariant-ring descent at all primes above $\pi$, the cancellation of exactly one $\pi$ in the layer trace, the simultaneous complex nearest-lattice bound, and the necessity of a single fixed Gaussian integer for an infinite compatible tower. This is an exact comparison for the original object and a limitation on estimates invariant under bounded changes of constants. It does not assert any new prime with finite usual primary component.
