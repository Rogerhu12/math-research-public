# A rotation-order test on the complete parabolic rim

**Proved necessary condition.** Let a smooth rotational metric on a disk have strictly positive Gauss curvature in the interior, a regular pole, and $K(0)=0$, $K_y(0)>0$ at the outer rim, where $y$ increases inward. Suppose its true positive disk has the material half-turn, $C>0$ at its classical rim, and the one-sided regularity of R416 on the smooth arcs considered below. Write $a_*=a(0)$ and use the positive inward convention. The rim primitive and circular curvature are $Q$ and $C$. For each material rotation $\alpha$, set
$$
 g_\alpha(\theta)=Q(\theta+\alpha)-Q(\theta).
$$
At every global maximum $\theta_m$ of $g_\alpha$ one has
$$
 C(\theta_m+\alpha)\ge C(\theta_m).
$$
At each global minimum the inequality reverses. These conditions involve no choice of positive meridian profile. A strict violation for a particular negative donor precludes a full match with every positive disk satisfying the stated hypotheses. They are necessary tests, and do not construct a matching disk.

**Proof.** Normalize the Codazzi primitive $q$ so that its rim value is $Q$. In the actual inward material frame [R399, (4)](../results/R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) gives
$$
 q_y=aA,\qquad q_\theta=a^2B,\qquad AC=K+B^2.
$$
Because the metric is rotational, $q(y,\theta+\alpha)$ is the primitive of the rotated solution, and $q(y,\theta)$ that of the original one. Their difference $w$ obeys [R399, (5)](../results/R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md). They both retain the half-turn, so the averaged-tensor drift in that equation is bounded at the pole regardless of the positions of their reflection axes. The usual maximum principle holds on every strict subdisk, including the regular pole. The traces on shrinking outer cuts converge uniformly to $g_\alpha$; hence $w\le \max g_\alpha$ throughout the disk.

At a maximizing angle let $C_1=C(\theta_m+\alpha)$, $C_0=C(\theta_m)$. Stationarity of $g_\alpha$ gives a common value $B_*$ at both points. Since $w(0,\theta_m)=\max g_\alpha$, its inward derivative obeys
$$
 0\ge w_y(0,\theta_m)=a_* B_*^2(1/C_1-1/C_0).
$$
This gives the assertion if $B_*\ne0$. For $B_*=0$, at either point one has $B(y)=O(y)$ by the one-sided jets of [R416](../results/R416-local-smooth-positive-root-jets-on-smooth-primitive-arcs.md). Thus $q_y(y)=a_*K_y(0)y/C(0)+o(y)$ there. Integrating along the two *fixed material angles* yields
$$
 w(y,\theta_m)-w(0,\theta_m)
 =\tfrac12 a_*K_y(0)(1/C_1-1/C_0)y^2+o(y^2).
$$
The left hand side is nonpositive. The coefficient $a_*K_y(0)$ is positive, which gives the same assertion. Reverse the comparison for minima. In particular the identical comparison with the genuine rotational solution (constant rim primitive) gives $C\ge\sqrt{1-a_y(0)^2}/a_*$ at maxima of $Q$, and $C\le\sqrt{1-a_y(0)^2}/a_*$ at its minima.

**Application checked numerically only.** We tested the complete angular arrays of the standard floating negative-body diagnostic at the frozen seven-angle $p=0$ input. The physical data were taken before its Fourier truncation; the true values retain the numerical angular and meridional discretization errors. The positive-orientation circular trace is $-1/v$, and the primitive solves $Q_\theta=-a_*^2 B^{\rm out}$, consistent with the negative-side sign convention of R407. The independent first numerical circular moment was $-0.04726591$, inside the separately rigorous [negative rim moment interval](2026-12-05-a95a6ced-negative-rim-circular-moments.md).

With 2048 angular nodes on $[0,2\pi)$ and 2000 meridian steps, trigonometric interpolation gave 16384 samples per true material half-period. At the sampled maximizing point for each of 4096 angles $\alpha=(2j+1)\pi/16384$, $0\le j<4096$, all observed $[C(\theta_m+\alpha)-C(\theta_m)]/\sin\alpha$ were positive. The least observed value was approximately $0.1852095$ at $\alpha\simeq1.1295851$. At the observed minimum and maximum of $Q$, respectively, $C$ was approximately $0.59250935$ and $0.80546603$, bracketing the rotational value $0.71633708$. Evenness makes each observed minimum of a rotated difference the reflection of a maximum and reverses its curvature difference. This finite scan found no obstruction for the frozen donor. It does not certify the sign at every true maximizing point, every shift or every discretization scale.

**Reproduction.** Use [the existing negative diagnostic](2026-12-05-a95a6ced-full-turn-coupled-phase-diagnostic.mjs), source Git blob `2a602607194b10d8e1eab8cfd4c1599c9e2edad6`. From the topic directory the following reproduces the local scan without solving a positive disk. It requires Node and Python with NumPy and SciPy. The local run used Node v24.22.3, NumPy 2.3.5 and SciPy 1.17.0. The extracted negative angular JSON had SHA-256 `438d964969a8cebffde08064e30665fd4169bece0fdc32a6c3e1e5fb663bfa12`; this was a local run.

```python
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np
from scipy.signal import resample

source = Path("notes/2026-12-05-a95a6ced-full-turn-coupled-phase-diagnostic.mjs").read_text()
source_digest = hashlib.sha1(
    f"blob {len(source.encode())}\0".encode() + source.encode()
).hexdigest()
assert source_digest == "2a602607194b10d8e1eab8cfd4c1599c9e2edad6"
code = source[:source.index("let O=1+q")]
code += "return {c:Array.from(Yc),b:Array.from(Ym),a,s};}\n"
code += source[source.index("const opt={}"):source.index("if(!vs[which])")]
code += """
const v=vs.angle, H=.32, pot=2/3+v[0];
globalThis.profile=makeProfile(H,pot,[]);
console.log(JSON.stringify(runNeg({H,pot,ep:v.slice(1),nodes:2048,nx:2000,labels:false})));
"""
raw = subprocess.check_output(["node", "--input-type=module", "-"], input=code.encode())
print(hashlib.sha256(raw).hexdigest())
trial = json.loads(raw)
c = np.array(trial["c"])
b = np.array(trial["b"])
a = trial["a"]
harmonics = np.fft.fftfreq(len(c), 1 / len(c))
q_hat = np.fft.fft(-a*a*b)
q_hat[0] = 0
q_hat[1:] /= 1j * harmonics[1:]
q = np.fft.ifft(q_hat).real
size = 16384
theta_step = np.pi / size
q = resample(q, 2*size)[:size]
c = resample(c, 2*size)[:size]
observed = []
for shift in range(1, size//2 + 1, 2):
    maximum = np.argmax(np.roll(q, -shift) - q)
    difference = c[(maximum+shift) % size] - c[maximum]
    angle = shift*theta_step
    observed.append((difference/np.sin(angle), angle, maximum*theta_step))
print(min(observed))
print(c[q.argmin()], c[q.argmax()], np.sqrt(1-trial["s"]**2)/a)
```
