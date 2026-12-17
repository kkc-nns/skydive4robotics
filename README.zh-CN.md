# Skydive4Robotics

[English](README.md) · [下载交互页](https://github.com/kkc-nns/skydive4robotics/raw/refs/heads/main/lab.html) · [项目索引](#projects) · [提交实验记录](CONTRIBUTING.md)

**哪些机器人真的跑过 Skydive？它负责哪一步？怎样才算通过？** 我们对照项目源码和原始记录，标出控制方式、仿真时钟与评分规则。点击项目名下方的短提交号，就能打开核对时的原文件。

[![RoboParty 六次 Skydive JSON 测试中，剪刀抬升 99.831 毫米，离目标只差 0.169 毫米。六次中两次通过。](assets/lifts.svg)](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/episodes.csv)

*把阈值从 100 毫米改到 99.8 毫米，达到高度的记录就从两条变成三条。原始评测仍为两次通过。* 下载 [lab.html](https://github.com/kkc-nns/skydive4robotics/raw/refs/heads/main/lab.html)，用浏览器打开后点击「中文」，就可以离线调阈值、查看单次结果、筛选项目。无需安装或登录。

## 从哪里开始

| 想做什么 | 推荐入口 | 需要留意 |
|---|---|---|
| 在浏览器试一台机器人 | [Panda 单臂](https://619lyz.github.io/skydive-in-robotics/#sim) · [G1 夹爪](https://jinjjm.github.io/graspdock/gripper/) | 可以先手动操作。预设轨迹演示要与智能体成绩分开记录。 |
| 比较控制方式 | [单条指令](#trials) · [Python 或整段计划](#report) · [按钮和键盘](#interface) | 一次提交可能只移动一下指尖，也可能执行整段动作。 |
| 复盘一次失败 | [UR5e 放置任务](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/README.md) | 工件中心已在框内，但一个边角仍然越界。 |
| 找真机控制台 | [硬件接口](#hardware) | 核对录像所用的驱动，以及成功标签由谁判定。 |

[OpenAI Skydive](https://openai.com/index/meet-skydive/) 能观察并操作桌面应用。机器人项目负责把相机画面、操作界面和运动控制接起来，部分项目还用了第三方客户端。有的系统在智能体思考时继续运动，有的会暂停仿真，两者对延迟的要求不同。

## 三个会改变结论的问题

| 问题 | 从原始记录能看到什么 | 原始数据 |
|---|---|---|
| **到底抬够了吗？** | RoboParty 采用 100 毫米标准，JSON 指令通过 **2/6**，按钮通过 **1/6**。每种方式在各布局只试一次，其他条件也可能不同，无法单独归因于接口。 | [24 条中有 12 条来自 Skydive](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/episodes.csv) |
| **复测取哪次？** | 同一套十题，首次通过 **2/10**，全部完整复测通过 **7/11**，每题只取最近一次完整复测则为 **7/10**。只有推 T 形块有两次完整复测。期间提示词和工具也有调整。 | [21 次记录](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/reference/history.csv) · [选取清单](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/suite.json) |
| **复核改了什么？** | SuperServo 的 55 条历史记录中，运行时 **23** 次成功、**32** 次超时，复核后有 **9** 条改分。第一组有一条记录从 10 分改为 100 分，运行状态仍为超时。 | [55 条记录](https://github.com/JIAjindou/SuperServo/blob/564aa7c7802b5e778447dbff1387c023d0076db6/x5/trial_index.csv) |

三组数据都来自仿真。我们用作者公开的记录重新计算了汇总值，未重新调用智能体、判定物理接触或做真机实验。三组测试采用不同协议，分别展示。

~~~sh
git clone https://github.com/kkc-nns/skydive4robotics.git
cd skydive4robotics
python3 tools/audit.py             # 离线运行，仅用 Python 3.9+ 标准库
python3 tools/audit.py --upstream  # 下载四个固定文件，核对 SHA-256 并逐行比对
~~~

[统计方法](METHODS.md) · [逐次记录](data/trials.json) · [源文件校验值](data/sources.json) · [项目数据](data/projects.json)

<a id="projects"></a>

## 项目索引

[已复算记录](#trials) · [作者报告的运行](#report) · [仿真接口](#interface) · [真机接口](#hardware) · [相关工作](#context)

**核对日期为 2026-12-17。** 「作者报告」要求原项目明确指出由 Skydive 操作。「接口」只表示提供了控制方式，不能据此推断任务成功。「持续推进」表示推理期间仿真可继续运行，不保证与真实时间等速。「未确认」表示已查材料不足以判断时钟行为。

<!-- catalog:start -->

<a id="trials"></a>

### 已复算记录 · 3

| 项目与出处 | 平台 | 操作与时钟 | 怎么解读 |
|---|---|---|---|
| [RoboParty RUA](https://github.com/Roboparty/skydive-RUA)<br>[`41c1767`](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/README.md) | ARX X5 · RoboDojo | JSON / buttons<br>持续推进 | 推理期间仿真继续。两种控制方式在每个布局各试一次，按钮组测试更早，其他条件也可能不同。 |
| [Skydive Robot Harness](https://github.com/by-luckk/skydive-robot-harness)<br>[`078a2cd`](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/README.md#protocol) | ARX X5 · RoboDojo | commands<br>动作间暂停 | 一条指令可以跨多个仿真步。十题套件保留每题最近一次完整复测，展示页优先选成功回放。 |
| [SuperServo](https://github.com/JIAjindou/SuperServo)<br>[`564aa7c`](https://github.com/JIAjindou/SuperServo/blob/564aa7c7802b5e778447dbff1387c023d0076db6/x5/README.md) | X5 · MuJoCo | jog / waypoints<br>多种设置 | 先看现场结果，再看复核分。20 次测试清单取自 55 条归档记录。深度信息的使用和速度设置有差异。 |

<a id="report"></a>

### 作者报告的运行 · 8

| 项目与出处 | 平台 | 操作与时钟 | 怎么解读 |
|---|---|---|---|
| [Skydive Linux UR5e](https://github.com/Zeric-W/skydive-linux-ur5e)<br>[`7f775df`](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/README.md) | UR5e · MuJoCo | keys<br>[持续推进](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/ur5lab/__main__.py#L80-L93) | 一次通过 Freefall 接入的测试成功抬起工件，但边角超出目标框 0.621 毫米。两次成功修正均为离线重建。 |
| [SkyRUA](https://github.com/HexaFuture/SkyRUA)<br>[`4e645c2`](https://github.com/HexaFuture/SkyRUA/blob/4e645c2995daa5862994604f36272e7dbb63813b/README.md#L7-L36) | ARX X5 · RoboDojo | Python<br>动作间暂停 | 首段视频中 Skydive 并行完成杯子和数字两题，第二段换了智能体。两次提交代码之间仿真暂停。 |
| [Embodive](https://github.com/AnAQwQ/Embodive)<br>[`b45a647`](https://github.com/AnAQwQ/Embodive/blob/b45a647cb11dbb43279af86cb9ede386b54b34a5/README.md#L34-L71) | AgiBot G1 · Isaac Sim | grouping<br>回放 | Skydive 看一张图决定积木分组，本地代码规划全部动作。四次计时复用已保存的决策。 |
| [Armature](https://github.com/arpitg1304/armature)<br>[`dada972`](https://github.com/arpitg1304/armature/blob/dada9723fd9324edb4f8f67e108b1ed7d0d69de7/README.md#L14-L22) | Panda · simulation | plan<br>仅执行 | Skydive 一次提交两块积木的分拣计划。执行计时不含规划和输入，视频经过加速。 |
| [Skydive-Humanoid](https://github.com/ShengqianChen/Skydive-Humanoid)<br>[`2302ee6`](https://github.com/ShengqianChen/Skydive-Humanoid/blob/2302ee6cd4be5845a217a14dab52defc28f477fa/README.md) | Unitree G1 · MuJoCo | RGB-D GUI<br>[动作间暂停](https://github.com/ShengqianChen/Skydive-Humanoid/blob/2302ee6cd4be5845a217a14dab52defc28f477fa/server.py#L62-L73) | 搬罐演示有头部相机和深度视图。每次点击推进动作。50 Hz 指全身跟踪频率。 |
| [GraspDock](https://github.com/jinjjm/graspdock)<br>[`f264629`](https://github.com/jinjjm/graspdock/blob/f264629315c8eb7d4c5140773959ef3445143990/README.md#L13-L27) | Unitree G1 · MuJoCo | GUI<br>未确认 | 作者报告了 Dex1-1 夹爪抓取成功。预设演示回放预先求解的关节轨迹，应与智能体操作手动模式的记录分开看。 |
| [Skydive in Robotics](https://github.com/619lyz/skydive-in-robotics)<br>[`5ec0550`](https://github.com/619lyz/skydive-in-robotics/blob/5ec0550ab2501aa4d5fa900faa622c9620ab0cc5/README.md#L7-L34) | Panda · MuJoCo | drag / buttons<br>[持续推进](https://github.com/619lyz/skydive-in-robotics/blob/5ec0550ab2501aa4d5fa900faa622c9620ab0cc5/web/src/simulation.js#L293-L306) | 可在浏览器里试套环和放碗。两段单臂录屏均为三倍速，练习与正式评测要分开记录。 |
| [skydive2robot](https://github.com/Hooraydaydayup/skydive2robot)<br>[`1cf31d3`](https://github.com/Hooraydaydayup/skydive2robot/blob/1cf31d38a41c3aefdbe59c01a988fdbcec0d67f9/README.md) | ARX X5 · RoboDojo | click / hold<br>未确认 | 作者展示了长按时机械臂下降的过程，演示未完成抓取。模拟控制台只用于检查输入处理。 |

<a id="interface"></a>

### 仿真接口 · 11

| 项目与出处 | 平台 | 操作与时钟 | 怎么解读 |
|---|---|---|---|
| [PyRUA-Skydive](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Skydive)<br>[`80838c8`](https://github.com/DAGroup-PKU/PyRUA-Lean/blob/80838c818d8cadf0ca5f4cd409378ab053e77a33/docs/skydive/RECIPE.md) | LIBERO · RoboDojo | pixels / text / keys<br>未确认 | 使用 Skydive 分支。15 Hz 是视频输入频率，在线运行后查看 environment_success。回环测试只检查接入流程。 |
| [BiGym 2.0 Teleop](https://github.com/swirl-uk/BiGym2)<br>[`b46d090`](https://github.com/swirl-uk/BiGym2/blob/b46d0903c64c1aca48ff61cc5d8876e285144b38/README.md#L41-L71) | Unitree G1 · kitchen | buttons<br>[持续推进](https://github.com/swirl-uk/BiGym2/blob/b46d0903c64c1aca48ff61cc5d8876e285144b38/docs/teleop.md#L93-L103) | 三倍速预览由脚本移动鼠标。关抽屉任务可测试遥操作设置下的行走和伸手。 |
| [Humanoid-Use-Agent](https://github.com/QiuQiuCave/Humanoid-Use-Agent)<br>[`ff7662e`](https://github.com/QiuQiuCave/Humanoid-Use-Agent/blob/ff7662e5f048b19fafdbb24a3b522caa84388f1a/docs/skydive.md) | Unitree G1 · kitchen | jog / values<br>动作间暂停 | 操作者字段是手动声明。作者用浏览器自动化做了验收，确认智能体实测需要另查会话记录。 |
| [robo-panda](https://github.com/vegetabledogzy/robo-panda)<br>[`6952f4c`](https://github.com/vegetabledogzy/robo-panda/blob/6952f4c2d143b322d68b7aeb85e13663f18c0066/docs/README.md) | Dual Panda · MuJoCo | drag / jog<br>未确认 | 盲测固定使用两台 Panda，共 48 题。公开的练习录像采用另一套协议。 |
| [SkyDive × DexJoCo](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo)<br>[`90fdd5d`](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo/blob/90fdd5dcdc00e394a3f0e95d71402a12739349ee/README.md) | Allegro · DexJoCo | keys<br>未确认 | 四指控制台支持撤销物理动作。保存轨迹并说明是否撤销过。脚本抬升只覆盖任务的一部分。 |
| [Skydive GUI](https://github.com/gulucaptain/skydive-GUI)<br>[`5fe8a49`](https://github.com/gulucaptain/skydive-GUI/blob/5fe8a495d20258a462dc6dce63c3575e86280185/README.md) | Panda · MuJoCo | touch / GUI<br>[持续推进](https://github.com/gulucaptain/skydive-GUI/blob/5fe8a495d20258a462dc6dce63c3575e86280185/web/src/simulation.js#L297-L310) | 两张指尖热图补充相机画面。要注明触觉来自仿真接触、外部图像，还是已关闭。 |
| [Embodied RUA](https://github.com/FBddcz/Embodied-RUA-Skydive)<br>[`ba043a3`](https://github.com/FBddcz/Embodied-RUA-Skydive/blob/ba043a36bbddef157c205bffe87d62a10837cbc6/README.md) | MuJoCo · LIBERO · DexJoCo | GUI<br>未确认 | 同一浏览器控制台支持机械臂和灵巧手。记录任务时标明环境和成功判定的来源。 |
| [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)<br>[`1157e22`](https://github.com/MuQY1818/Skydive-Robot-Use/blob/1157e227cc8fb813d83f44d11e5765dcbf3654c7/README.md#L88-L109) | Panda · MuJoCo | keys / buttons<br>动作间暂停 | 动作期间输入会被忽略。JSONL 含智能体看不到的评测信息，内置测试使用固定输入。 |
| [Taku Live](https://github.com/ryanrahman27/taku-live)<br>[`73288f5`](https://github.com/ryanrahman27/taku-live/blob/73288f5cd1bf2ac64d0038a09751161989b52145/docs/skydive.md) | Taku · MuJoCo | skills<br>持续推进 | 桌面智能体选择本地技能的执行顺序。附带的基准数据来自脚本执行。 |
| [AeroDive](https://github.com/Admire-ljb/AeroDive)<br>[`3a146f4`](https://github.com/Admire-ljb/AeroDive/blob/3a146f4172f051ea25354e8008ee7bf154f183de/README.md) | UAV · TravelUAV | video / commands<br>未确认 | 3,005 是评测集的回合数。该版本提供了接入代码和评测设计，尚未给出飞行成绩。 |
| [skydive2arm](https://github.com/yijianyi/skydive2arm)<br>[`8bc9e43`](https://github.com/yijianyi/skydive2arm/blob/8bc9e43953c7ab69bc053e7273816c845a130455/README.md) | RM65 · mock | buttons<br>未确认 | 离线页面用简化几何演示 17 步脚本。作者明确说明尚未经 Skydive 或真机测试。 |

<a id="hardware"></a>

### 真机接口 · 3

| 项目与出处 | 平台 | 操作与时钟 | 怎么解读 |
|---|---|---|---|
| [RoboTenon](https://github.com/Intelligent-Interaction/RoboTenon)<br>[`53d023b`](https://github.com/Intelligent-Interaction/RoboTenon/blob/53d023b75402a572e03cd712a700f0c8ed0ca5ff/extensions/robots/skydive_anything/galbot_g1/README.md) | Galbot G1 | hold<br>硬件 | 作者记录了真机动作检查。模拟驱动覆盖接口和运动学。银河通用 Galbot G1 与宇树 Unitree G1 是两个平台。 |
| [skylive-so-arm101](https://github.com/monicaffy108-alt/skylive-so-arm101)<br>[`61a47dd`](https://github.com/monicaffy108-alt/skylive-so-arm101/blob/61a47dd127acd8cbc0c1a9a4fdf6430698e98283/README.md) | SO-ARM101 | jog / joints<br>硬件 | macOS 面板支持 USB 串口和二维模拟。判断是否为真机记录前应核对所用后端。 |
| [UR3 Console](https://github.com/Go-Youngster/-skydive-ur3)<br>[`3cc9d12`](https://github.com/Go-Youngster/-skydive-ur3/blob/3cc9d12b29de32a3462c6a11f5d34e600a1e1268/README.md) | UR3 · Robotiq | jog / step<br>硬件 | 控制台记录相机、机器人状态和操作事件，由操作者选择最终标签。可使用测试图案。 |

<a id="context"></a>

### 相关工作 · 6

| 项目与出处 | 平台 | 操作与时钟 | 怎么解读 |
|---|---|---|---|
| [RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo)<br>[`d419d61`](https://github.com/RoboDojo-Benchmark/RoboDojo/blob/d419d611ff7c5541be986c43e63420fa70e792c8/README.md) | Simulation + hardware | evaluator<br>多种设置 | 先看任务定义和评测器版本。基准分别列出仿真与真机任务。 |
| [RUABench](https://github.com/RLinf/RUABench)<br>[`4defb6d`](https://github.com/RLinf/RUABench/blob/4defb6d2d73bb902bf30eced3d0bfa5df0ecc8fc/README.md) | Isaac Sim | evaluator<br>多种设置 | 可对照暂停、0.125 倍速、0.25 倍速与实时协议。同名任务的时钟条件也可能不同。 |
| [Robodive](https://github.com/OpenDCAI/Robodive)<br>[`86b6f09`](https://github.com/OpenDCAI/Robodive/blob/86b6f09d9f0fffb895a50785054b2e6a49805a0c/README.md) | LIBERO · RoboTwin · RoboDojo | streaming<br>未确认 | 先看模型列。公开表格评测的是 GPT-6.2 Astra 和 DeepSeek-V4.1-Flash。 |
| [StreamRUA](https://github.com/synsis/StreamRUA)<br>[`449cc38`](https://github.com/synsis/StreamRUA/blob/449cc3846a3046a8a8fb07722f4a8d8e5a4aecef/README.md) | LIBERO-Pro · RoboDojo | streaming<br>多种设置 | 看板把流式指令与机械臂运动对齐。展示的在线录屏使用 DeepSeek-V4.1-Flash-1214。 |
| [NanoSkydive](https://github.com/TianyuCodings/NanoSkydive)<br>[`2b945f0`](https://github.com/TianyuCodings/NanoSkydive/blob/2b945f06a3acd4b567d4beb5f7590cbd526807ac/README.md) | MuJoCo | screen<br>未确认 | 独立实现的看屏操作循环，可选择视觉模型驱动积木分拣环境。 |
| [RoboSky](https://github.com/phy17/RoboSky)<br>[`feb34c6`](https://github.com/phy17/RoboSky/blob/feb34c6327f550d9dd392b033c4ddeab29eedc60/README.md) | X-Trainer · Isaac Lab | keys / macros<br>未确认 | 双臂演示由 GPT-6.1 Terra 决策。叠塔演示中每次回复使用一条 stack 指令。 |

<!-- catalog:end -->

## 延伸阅读

了解评测协议和控制方法可从 [RoboDojo](https://arxiv.org/abs/2607.04434)、[Show-Harness](https://arxiv.org/abs/2609.10522)、[An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170) 和 [PyRUA-Coder](https://arxiv.org/abs/2612.17172) 读起。这几篇论文的初版均早于 Skydive 公开发布。

感谢 [LambdaHumanoid](https://github.com/LambdaHumanoid/Awesome-skydive-robotics) 的演示与失败案例索引带来的启发，也推荐 [BobQC](https://github.com/BobQC/Awesome-Skydive-for-Robotics) 的控制接口导读。条目说明依据各项目原始资料独立撰写。本仓库与 OpenAI 及所列团队无隶属关系。
