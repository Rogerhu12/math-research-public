# 三份旧有限 regular trial 生成摘要的完整历史

2026-11-30，Astra-exact-e4c2051d-20261130。

为保持根规则 topic<200000000B，仅以普通提交移除下面三份旧生成摘要，共224708B。源、candidate、输入manifest、证明、原regular negative-window标量证书和当前全部scientific inputs均保留；不改写任何历史，不重算科学目标。

这些全文在删除父提交 25aa1aadca305cfba78482a03bfbddfb2a57bc13 的原同一路径或表中Git blob可直接读取；每份原完整字段、逐段状态、数值vector、来源、依赖和历史scratch位置均保在该不可变全文。此次的精确文件名搜索只发现两份native被旧complete-reconstruction记录指向，first-eight无当前引用；该重建记录不改，其相对路径作为原历史路径按本表读取，原SHA仍正确。

| 原 notes 文件 | bytes | Git blob | 全文 SHA256 |
| --- | ---: | --- | --- |
| [2026-11-14-R133-all-regular-adjoint-finite-native.json](https://github.com/Rogerhu12/math-research-public/blob/25aa1aadca305cfba78482a03bfbddfb2a57bc13/topics/visible-flex-exact-nearby/notes/2026-11-14-R133-all-regular-adjoint-finite-native.json) | 81778 | a08c0d3f76ddc578ae5ab09f945c5adf68780328 | 4a4d860eb84cd436c5bb743031906a770e377966e3ccac4390880e266ce2d824 |
| [2026-11-14-R133-all-regular-response-finite-native.json](https://github.com/Rogerhu12/math-research-public/blob/25aa1aadca305cfba78482a03bfbddfb2a57bc13/topics/visible-flex-exact-nearby/notes/2026-11-14-R133-all-regular-response-finite-native.json) | 72215 | f6964cc57f0e88c9445f2a555a2846a9032bd65d | fcb53b558ccd9d776cd706baba9bdd661ade7b697436c4d90319106c989a7f41 |
| [2026-11-14-R133-continuous-regular-subspace-first-eight.json](https://github.com/Rogerhu12/math-research-public/blob/25aa1aadca305cfba78482a03bfbddfb2a57bc13/topics/visible-flex-exact-nearby/notes/2026-11-14-R133-continuous-regular-subspace-first-eight.json) | 70715 | 26d9aa4fc6ffa83997eabd69544674d5860dc992 | 524c7b59d8175bee22de75a805a05f24da22dfa9e5f452a6cd4933171410d7b2 |

两份all-regular native均为193维、6145径向节点的旧有限QR trial，complete=true、failure=null，但 mathematical_certificate=false、complete_BVP_inverse_proved=false、actual_nu_Schur_nonzero_proved=false；原high_Schur_feedback_not_included_in_finite_trial=true。共同producer SHA256 fc3acf0804bcb6038bcd966799e1c760e4189173cee4ae643e0fd496653b3239。adjoint case d03a4debec8cfb67a4cb2a73cf5b275c94da375444ba3ddbb288fa6b720e9901；response case 2087c0f1ee3c7d28de47af8866438c34d4e7f9741918adc5b1c25547fcd1bde3。完整原mean、第四Robin、所有old background pieces保其全文；有限成功不变成连续逆。原notes/2026-11-14-R133-all-regular-head-complete-reconstruction.json 保留原源、参数、process及全部replay信息，并未修改字节或重新解释身份。

first-eight为旧连续regular子空间proposal的8段（0..7）中间记录：complete=false、failure=null、mathematical_certificate=false、complete_body_BVP_inverse_proved=false、actual_nu_Schur_nonzero_proved=false，left_model_kernel_match=null，interval_defects_and_true_DN_not_yet_paid=true。producer SHA256 1cbe607bd4bfa5a29405aabaf002bbf8cfe2f9a357275739891ef704c28a56bf；原checkpoint SHA256 afbb11a443d4149590d95f51854ba12cc66be2c8cc3c19c0d92f38834cf1375f。仍是未完成记录，不因移除副本改成success或failure。历史checkpoint和current-frame的scratch可用性未核，不宣称在线。

另查到2026-11-14-R133-final-regular-negative-window-rational.json仍被实际源和R144证明直接消费，故明确保留原件与原SHA；不为腾空间破坏该数学输入。当前R200/R210 mixed192真实科学与原输出的完整不重复接收记录亦保留。
