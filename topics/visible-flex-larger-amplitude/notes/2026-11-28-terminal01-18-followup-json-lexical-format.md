# 已官方终态01–18旧 followups 的完整词法格式整理（RET90）

本页记载2026-11-28的历史排版操作。2026-12-08只收拢重复协议；整份原说明和完整命令由末尾固定链接保留，各科学状态仍按原时间解释。

完整读取19份20261126/27旧followups（包含03b）后，13份本来已紧凑且原字不动；只有02、03、03b、06、11、18六份可删除字符串外ASCII空白，毛减少52,345字节。20261120的三个更早文件没有纳入，也没有写25及26–33的队列、请求、源码或参数。

| 标签 | 实际run/attempt | 官方结论 | 原API updated_at |
|---|---|---|---|
|02|45800076687/1|completed/cancelled|2026-11-26T16:08:26Z|
|03|45811843606/1|completed/failure|2026-11-26T12:21:48Z|
|03b|45820592817/1|completed/success|2026-11-26T18:07:36Z|
|06|45904402595/1|completed/success|2026-11-27T04:00:29Z|
|11|46000835895/1|completed/failure|2026-11-27T12:53:58Z|
|18|46062343475/1|completed/cancelled|2026-11-28T02:05:35Z|

官方success、failure、cancelled均不改写逐步的科学返回或原未知。原失败、未完成父场、取消原因、各步缺输出和实际结论仍在完整来源账及原步骤记录，不由本格式整理补值。

五份对应workflow已整读：SO3-02、axisymmetric-03、normalized-parent-06、parallel11、parallel18的push.paths都只匹配各自actions-request路径。03和03b是同一workflow先后不同请求版本；当前03请求文件的request_id已是03b且followup_file指03b，本批不把它冒充原03的请求。两个旧完整followups仍各保原parent_request_id，原03请求版本由RET64完整历史合同恢复。

本批没有改任何request或workflow，没有dispatch、重新排队、改finish_when_done或假定已终态runner可续接。因此这些followups字节格式变化不匹配上述旧workflow的push触发路径。五份现存request与五份controller也完整读取，仅作为不变来源记录保留。

[完整原说明、命令和身份记录](https://github.com/Rogerhu12/math-research-public/blob/be6684134952b6e97362d8b801c29481af0cbb37/topics/visible-flex-larger-amplitude/notes/2026-11-28-terminal01-18-followup-json-lexical-format.md)
