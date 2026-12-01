# A nonplanar equator with returns fitted between the original time nodes

The explicit spatial equator has terminal vertical modulation $0.02\cos(3\theta)$ and uses the b11c metric on the outer waist. This computation changes three-dimensional wall positions. It is independent of the closed f105 construction with the fitted 96-mode front.

The native Node producer completed four sequential stages on both walls. Each saved coefficient is bound to its parent and to the spatial basis. The actual coefficient digests and numbers of accepted spatial steps were

| Stage | Accepted steps | SHA-256 |
|---|---:|---|
| 15 radial spans, 5 angular modes, 5 times | 93 | `5bbac969a41a347adfa0842968801cc157223c35296f6f1b4d1334ebf7930235` |
| 15 radial spans, 5 angular modes, 9 times | 104 | `fbf900bf0dfc162b0701e9b346773b6cb395b71a92fe72275aec5678d4b5444e` |
| 30 radial spans, 7 angular modes, 9 times | 61 | `2bc90522cec8652839cbeae257dbb06e494969d1df629e4f526aa6b4dde361f3` |
| Signed Gram and curvature contacts at the 9 times | 106 | `7f378842c41d6d47422f42bfa45a15e97f332beb410d9ed22cf8d7539dafa9dc` |

The last JSON archive SHA-256 was `55ff2edefc4f521754880c4611941cbae49b3db04d52e9a4261e9203b34f75ae`. The fitted wall controls subsequently received a separate physical correction on each of the eight open time intervals of each wall. On interval coordinate $w$ the coefficient is multiplied by $64w^3(1-w)^3$, which preserves the positions and both time derivatives at both original nodes. The 16 corrections have coefficient digest `5e8ec2ee0b11f11cc59c33e13ae9c4bd95090d4ed4b3b8f28381631ae387f265` and combined archive SHA-256 `bb27a2b87ab2acefec686351b7229f05949247e65d61f7b91d6618d5e361c77a`. An independent 31-time observation with 139 radial and 59 angular samples found peak relative Gram error .030669047072575298, largest absolute principal curvature 2.8107093777391103 and least signed root −.057350187094405175.

Six localized physical curvature corrections were then accepted. Each correction is a compactly supported scalar displacement in a fixed world-normal direction. Its scalar Hessian at the chosen material center is rank one, and its value and gradient vanish there. The resulting field identity was `4ba67dab9de47158a8afd7ee1e5018c986446db8a3425ff9d2c4e48056585130` and actual JSON SHA-256 `104e4ff9eba1029a0c56449d2c186c8b1a5a6663708cdc726592f31908f28b5f`. A second, common 31-time, 92-radius, 43-angle wall observation compared the interval-fitted and corrected fields. Their peak Gram error was .030714918902086465 in both cases. Peak curvature moved from 2.8094312170191658 to 2.8066269644262585. The maximum signed curvature-budget deficit on this mesh stayed .1078191707580683. A separate local probe on the original interval-fitted field saw curvature above 2.91. The available samples therefore do not establish a global curvature bound, a normal tube, or a return with small metric error.

The three native commands, run from the topic directory, were

```sh
node scripts/3f95_strong_waist_space_return_checkpoint.cjs RIM
node scripts/3f95_strong_waist_space_return_time_windows.cjs RIM/green-field.json WINDOWS
node scripts/3f95_strong_waist_rim_world_curvature_contacts.cjs RIM/green-field.json WINDOWS/all-windows.json CORRECTED.json
```

The native producer checkpoints each wall and time before assembling the full-stage field. Replays on other arithmetic backends must bind their own actual coefficient digests.
