# Reading a robotics result

[English index](README.md) · [中文索引](README.zh-CN.md) · [Sources and SHA-256](data/sources.json)

## A comparison worth making

Two teams ran a task named `general_pickup`. Both used simulated ARX X5 arms. Look at their clocks before comparing a pass.

| | [RoboParty](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/README.md) | [Skydive Robot Harness](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/README.md#protocol) |
|---|---|---|
| During inference | Physics advances, with the previous pose held on many steps | Physics waits between commands while wall time advances |
| Agent input | Video, arm state and executor feedback | Desktop RGB views, robot state and tools using calibration |
| Action | A direct JSON command or a panel action | A typed command spanning one or more steps |
| Budget in the records | 1,500 steps per layout | 200 steps on this task |
| Sampling | Six layouts per control mode, seed 0 | Layout 0, seed 0, first try and retest |

For example, [RoboParty layout 0](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/episodes.csv) missed with JSON and passed with buttons. [The harness history](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/reference/history.csv) contains two passes for that task. The rows differ along several dimensions. They cannot identify the effect of pausing.

**A useful next experiment** would toggle only the clock in one simulator. Freeze the prompt, action set, renderer, evaluator revision, seed, layout and stop rules. Alternate which condition runs first and start each trial with fresh context. Keep timeouts and interrupted sessions in the log. Report paired outcomes, elapsed wall time and simulated steps separately. This is a proposed experiment.

**建议的下一组对照**是在同一套仿真环境中只切换时钟。固定提示词、动作集、渲染器、判定器版本、种子、布局与终止规则。两组轮流先跑，每次用新会话。保留超时和中断记录，分别报告配对结果、实际耗时与仿真步数。上表两个项目的条件不同，目前无法据此判定暂停本身的影响。

## Data and counting rules

`python3 tools/audit.py` reads only [the normalized observations](data/trials.json). Run it with `--upstream` to fetch four immutable source files, verify each SHA-256 digest, reconstruct the fields below and compare every row. This checks transcription, selection and aggregation. It cannot authenticate a private model session or repeat a physical evaluation.

| Dataset | Unit and extraction | Limits |
|---|---|---|
| [RoboParty pickup](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/episodes.csv) | Each row identifies a layout and control mode. Filter the 24 source rows to Skydive-JSON and Skydive-buttons. Take the evaluator flag from `passed` and the measured displacement from `final_lift_mm`. | The slider counts recorded final displacements at or above a hypothetical cutoff. Peak height, trajectory and the original evaluator flag stay unchanged. Changing a real task goal could also change the agent's decisions. |
| [Harness history](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/reference/history.csv) | One completed attempt. Split on `stage == "first"`. Match each task to its run ID in [suite.json](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/suite.json). Read `success` separately from `score × 100`. | The chosen ten retests are a subset of eleven. Interrupted attempts are absent, the prompts changed and some tasks shared a session. The [gallery](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/guides/gallery.md) uses a different selection rule. |
| [SuperServo X5](https://github.com/JIAjindou/SuperServo/blob/564aa7c7802b5e778447dbff1387c023d0076db6/x5/trial_index.csv) | One historical record per group and method. Count `live_reason`, then compare `live_score` with `reviewed_score` in the same row. | Count each timeout once. The [20-entry schedule](https://github.com/JIAjindou/SuperServo/blob/564aa7c7802b5e778447dbff1387c023d0076db6/x5/README.md) overlaps the archive. Pilot conditions, depth access, layouts, speed and controller revisions vary. Full-state recordings would be needed to rejudge contacts. |

**复算范围**包括 12 条抬升记录、21 次完整尝试和 55 条双臂历史记录。抬升看最终位移，复测按任务和运行编号匹配，双臂记录保留现场状态与复核分。原始分数、假设阈值和人工复核的含义不同。不能把三组分母加起来算总体成功率。

## Project selection

We started with [LambdaHumanoid's collection](https://github.com/LambdaHumanoid/Awesome-skydive-robotics/tree/88e85bcc9ae430c3cce3cfdf8d1f2d3de71b6b0c) and [BobQC's interface guide](https://github.com/BobQC/Awesome-Skydive-for-Robotics/tree/16f421e34f70e1355c9ea9d7667e18efbefaaf89). We searched GitHub and the web for Skydive with robot use, manipulation, real robot, RUA, humanoid and 机械臂, then checked the projects' own files. We include projects with an identifiable robot interface, experiment or relevant evaluation method. Social posts can suggest a lead. A project needs a stable primary file for the index. Forks and renamed copies count once.

Each row describes the selected example at the linked revision. A platform may support additional modes. “Reported” means the project identifies Skydive as the operator, including via third-party clients. Interfaces can be useful even where the only preview is scripted. Adjacent work uses other agents or provides the benchmark itself. The selection favors public artifacts and can miss demonstrations without code or with login restrictions.

**收录范围**以能定位到具体版本的项目资料为准。帖子可用于发现线索，单靠帖子不列入主表。分类只针对链接中的示例，未收录不代表没有相关研究。没有原始记录时，不把脚本、预设轨迹、第三方模型或模拟驱动的结果归为 Skydive 实测。
