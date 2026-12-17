# Skydive4Robotics

[简体中文](README.zh-CN.md) · [Download the interactive lab](https://github.com/kkc-nns/skydive4robotics/raw/refs/heads/main/lab.html) · [Project index](#projects) · [Contribute a run](CONTRIBUTING.md)

**Which robot actually ran Skydive, what did it control, and what counted as a pass?** This guide follows the evidence from a project demo to its interface, simulator clock and scoring rule. Each short commit ID links to the file we checked.

[![Six RoboParty Skydive JSON trials. The scissors rose 99.831 mm, missing the target by 0.169 mm. Two of six passed.](assets/lifts.svg)](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/episodes.csv)

*Move the cutoff to 99.8 mm and three of the six recorded lifts clear it. The published result stays at two.* Download [lab.html](https://github.com/kkc-nns/skydive4robotics/raw/refs/heads/main/lab.html) and open it in a browser to change the cutoff, inspect individual runs and filter projects offline. No install or account required.

## Where to start

| I want to… | Open | Watch for |
|---|---|---|
| Try a robot in the browser | [Single Panda](https://619lyz.github.io/skydive-in-robotics/#sim) · [G1 gripper](https://jinjjm.github.io/graspdock/gripper/) | Use manual controls first. Keep preset trajectories out of agent results. |
| Compare control methods | [One command](#trials) · [Python or a complete plan](#report) · [Buttons and keys](#interface) | One submission can move a fingertip or execute an entire sequence. |
| Inspect a failure | [UR5e placement](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/README.md) | The object center was inside the box. A corner was outside. |
| Find a physical robot console | [Hardware interfaces](#hardware) | Check which driver produced the log and who chose the success label. |

[OpenAI Skydive](https://openai.com/index/meet-skydive/) can see and operate desktop applications. Robotics projects supply the cameras, controls and motion software. Some use third-party clients. A robot can keep moving while the agent thinks, or physics can stop between commands.

## Three ways a result can change

| Question | What the records show | Primary data |
|---|---|---|
| **Did the lift clear the target?** | RoboParty's JSON controls passed **2/6** and buttons **1/6** at 100 mm. Each layout ran once per mode. Other settings may differ, so this comparison cannot isolate the interface effect. | [12 Skydive rows in 24 trials](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/episodes.csv) |
| **Which attempts count?** | The harness passed **2/10** on first attempts, **7/11** over all completed retests and **7/10** on the latest complete retest per task. Only Push T had two completed retests. Prompts and tools changed. | [21 runs](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/reference/history.csv) · [Selection](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/suite.json) |
| **Did review change a score?** | Of 55 SuperServo records, **23** ended in success and **32** timed out. Review changed **9** scores. In group 1, a timeout went from 10 to 100 points. The live outcome still reads timeout. | [55 trials](https://github.com/JIAjindou/SuperServo/blob/564aa7c7802b5e778447dbff1387c023d0076db6/x5/trial_index.csv) |

All three archives cover simulation. We recomputed the summaries from author records. We have not rerun the agents, rescored contacts or tested hardware. The protocols differ, so we keep the results separate.

~~~sh
git clone https://github.com/kkc-nns/skydive4robotics.git
cd skydive4robotics
python3 tools/audit.py             # Offline, Python 3.9+ standard library
python3 tools/audit.py --upstream  # Compare all rows to four files by SHA-256
~~~

[How we count](METHODS.md) · [Trial data](data/trials.json) · [Source hashes](data/sources.json) · [Project data](data/projects.json)

<a id="projects"></a>

## Project index

[Recomputed records](#trials) · [Reported runs](#report) · [Simulation interfaces](#interface) · [Hardware interfaces](#hardware) · [Related work](#context)

**Snapshot · 2026-12-17.** A reported run needs a project source identifying Skydive as the operator. Interface entries document a control surface. They carry no claim of agent success. *Running* means the simulation can advance during deliberation, with no guarantee of wall-clock speed. *Unclear* means we could not establish that behavior from the sources checked.

<!-- catalog:start -->

<a id="trials"></a>

### Recomputed records · 3

| Project · source | Platform | Input · clock | What to check |
|---|---|---|---|
| [RoboParty RUA](https://github.com/Roboparty/skydive-RUA)<br>[`41c1767`](https://github.com/Roboparty/skydive-RUA/blob/41c1767e90a4059b5ad1c386e19810013ac6fb9d/docs/robodojo/README.md) | ARX X5 · RoboDojo | JSON / buttons<br>Running | The clock runs through inference. Each control mode has one attempt per layout. The button trials ran earlier and other conditions may have differed. |
| [Skydive Robot Harness](https://github.com/by-luckk/skydive-robot-harness)<br>[`078a2cd`](https://github.com/by-luckk/skydive-robot-harness/blob/078a2cd803f46bbc3ee52c72218f92b513564f4e/README.md#protocol) | ARX X5 · RoboDojo | commands<br>Paused | One typed command can span many steps. The ten-task suite keeps the latest complete retest per task. The gallery prioritizes a pass. |
| [SuperServo](https://github.com/JIAjindou/SuperServo)<br>[`564aa7c`](https://github.com/JIAjindou/SuperServo/blob/564aa7c7802b5e778447dbff1387c023d0076db6/x5/README.md) | X5 · MuJoCo | jog / waypoints<br>Varies | Look up the live outcome before the reviewed score. The 20-trial schedule draws from the 55 archived records. Depth access and speed vary. |

<a id="report"></a>

### Reported runs · 8

| Project · source | Platform | Input · clock | What to check |
|---|---|---|---|
| [Skydive Linux UR5e](https://github.com/Zeric-W/skydive-linux-ur5e)<br>[`7f775df`](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/README.md) | UR5e · MuJoCo | keys<br>[Running](https://github.com/Zeric-W/skydive-linux-ur5e/blob/7f775df1132dfbd4e30391fd0334d956034537ef/ur5lab/__main__.py#L80-L93) | A Freefall session lifted the part but its corner landed 0.621 mm outside the box. The two successful corrections are offline reconstructions. |
| [SkyRUA](https://github.com/HexaFuture/SkyRUA)<br>[`4e645c2`](https://github.com/HexaFuture/SkyRUA/blob/4e645c2995daa5862994604f36272e7dbb63813b/README.md#L7-L36) | ARX X5 · RoboDojo | Python<br>Paused | The first video shows Skydive solving the cup and digit tasks side by side. The second uses a different agent. Physics waits between code submissions. |
| [Embodive](https://github.com/AnAQwQ/Embodive)<br>[`b45a647`](https://github.com/AnAQwQ/Embodive/blob/b45a647cb11dbb43279af86cb9ede386b54b34a5/README.md#L34-L71) | AgiBot G1 · Isaac Sim | grouping<br>Replay | Skydive assigns blocks to bins from one image. Local code plans every motion. Four timing runs reuse saved decisions. |
| [Armature](https://github.com/arpitg1304/armature)<br>[`dada972`](https://github.com/arpitg1304/armature/blob/dada9723fd9324edb4f8f67e108b1ed7d0d69de7/README.md#L14-L22) | Panda · simulation | plan<br>Execution only | Skydive submitted one plan to sort two cubes. The execution timer excludes planning and typing. The clip is sped up. |
| [Skydive-Humanoid](https://github.com/ShengqianChen/Skydive-Humanoid)<br>[`2302ee6`](https://github.com/ShengqianChen/Skydive-Humanoid/blob/2302ee6cd4be5845a217a14dab52defc28f477fa/README.md) | Unitree G1 · MuJoCo | RGB-D GUI<br>[Paused](https://github.com/ShengqianChen/Skydive-Humanoid/blob/2302ee6cd4be5845a217a14dab52defc28f477fa/server.py#L62-L73) | The can demo shows a head camera and depth view. Each click advances motion. The 50 Hz figure describes body tracking. |
| [GraspDock](https://github.com/jinjjm/graspdock)<br>[`f264629`](https://github.com/jinjjm/graspdock/blob/f264629315c8eb7d4c5140773959ef3445143990/README.md#L13-L27) | Unitree G1 · MuJoCo | GUI<br>Unclear | The author reports a Dex1-1 grasp. Preset sequences replay solved joint trajectories. Keep those apart from manual-mode agent runs. |
| [Skydive in Robotics](https://github.com/619lyz/skydive-in-robotics)<br>[`5ec0550`](https://github.com/619lyz/skydive-in-robotics/blob/5ec0550ab2501aa4d5fa900faa622c9620ab0cc5/README.md#L7-L34) | Panda · MuJoCo | drag / buttons<br>[Running](https://github.com/619lyz/skydive-in-robotics/blob/5ec0550ab2501aa4d5fa900faa622c9620ab0cc5/web/src/simulation.js#L293-L306) | Try a ring or bowl in a browser. The two single-arm recordings play at 3×. Separate practice from scored evaluation. |
| [skydive2robot](https://github.com/Hooraydaydayup/skydive2robot)<br>[`1cf31d3`](https://github.com/Hooraydaydayup/skydive2robot/blob/1cf31d38a41c3aefdbe59c01a988fdbcec0d67f9/README.md) | ARX X5 · RoboDojo | click / hold<br>Unclear | The authors show the arm descending during a hold. The recorded pickup remains incomplete. The mock interface tests input handling. |

<a id="interface"></a>

### Simulation interfaces · 11

| Project · source | Platform | Input · clock | What to check |
|---|---|---|---|
| [PyRUA-Skydive](https://github.com/DAGroup-PKU/PyRUA-Lean/tree/Skydive)<br>[`80838c8`](https://github.com/DAGroup-PKU/PyRUA-Lean/blob/80838c818d8cadf0ca5f4cd409378ab053e77a33/docs/skydive/RECIPE.md) | LIBERO · RoboDojo | pixels / text / keys<br>Unclear | Use the Skydive branch. The 15 Hz figure describes incoming video. Check environment_success after a live episode. Loopback only tests the connection path. |
| [BiGym 2.0 Teleop](https://github.com/swirl-uk/BiGym2)<br>[`b46d090`](https://github.com/swirl-uk/BiGym2/blob/b46d0903c64c1aca48ff61cc5d8876e285144b38/README.md#L41-L71) | Unitree G1 · kitchen | buttons<br>[Running](https://github.com/swirl-uk/BiGym2/blob/b46d0903c64c1aca48ff61cc5d8876e285144b38/docs/teleop.md#L93-L103) | A script drives the mouse in the 3× preview. Use the drawer task to test walking and reaching under the teleop settings. |
| [Humanoid-Use-Agent](https://github.com/QiuQiuCave/Humanoid-Use-Agent)<br>[`ff7662e`](https://github.com/QiuQiuCave/Humanoid-Use-Agent/blob/ff7662e5f048b19fafdbb24a3b522caa84388f1a/docs/skydive.md) | Unitree G1 · kitchen | jog / values<br>Paused | The operator label is a declaration. The documented acceptance test used browser automation. Look for a separate session record. |
| [robo-panda](https://github.com/vegetabledogzy/robo-panda)<br>[`6952f4c`](https://github.com/vegetabledogzy/robo-panda/blob/6952f4c2d143b322d68b7aeb85e13663f18c0066/docs/README.md) | Dual Panda · MuJoCo | drag / jog<br>Unclear | The blind suite fixes the two arms and includes 48 tasks. The published practice recordings use a separate protocol. |
| [SkyDive × DexJoCo](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo)<br>[`90fdd5d`](https://github.com/Liang-ZX/SkyDive-RUA-DexJoCo/blob/90fdd5dcdc00e394a3f0e95d71402a12739349ee/README.md) | Allegro · DexJoCo | keys<br>Unclear | Four-finger control includes a physical undo action. Save the trace and disclose undo use. The scripted lift covers part of a task. |
| [Skydive GUI](https://github.com/gulucaptain/skydive-GUI)<br>[`5fe8a49`](https://github.com/gulucaptain/skydive-GUI/blob/5fe8a495d20258a462dc6dce63c3575e86280185/README.md) | Panda · MuJoCo | touch / GUI<br>[Running](https://github.com/gulucaptain/skydive-GUI/blob/5fe8a495d20258a462dc6dce63c3575e86280185/web/src/simulation.js#L297-L310) | Two fingertip maps supplement the camera views. Record whether they show simulated contacts, external images or no touch data. |
| [Embodied RUA](https://github.com/FBddcz/Embodied-RUA-Skydive)<br>[`ba043a3`](https://github.com/FBddcz/Embodied-RUA-Skydive/blob/ba043a36bbddef157c205bffe87d62a10837cbc6/README.md) | MuJoCo · LIBERO · DexJoCo | GUI<br>Unclear | A single browser console spans arm and hand tasks. Identify which environment supplied the task and the success check. |
| [Skydive Robot Use](https://github.com/MuQY1818/Skydive-Robot-Use)<br>[`1157e22`](https://github.com/MuQY1818/Skydive-Robot-Use/blob/1157e227cc8fb813d83f44d11e5765dcbf3654c7/README.md#L88-L109) | Panda · MuJoCo | keys / buttons<br>Paused | The desktop panel ignores input during motion. Its JSONL files contain evaluation details hidden from the agent. Built-in tests replay fixed inputs. |
| [Taku Live](https://github.com/ryanrahman27/taku-live)<br>[`73288f5`](https://github.com/ryanrahman27/taku-live/blob/73288f5cd1bf2ac64d0038a09751161989b52145/docs/skydive.md) | Taku · MuJoCo | skills<br>Running | The desktop agent chooses the order of local skills. The bundled benchmarks measure scripted execution. |
| [AeroDive](https://github.com/Admire-ljb/AeroDive)<br>[`3a146f4`](https://github.com/Admire-ljb/AeroDive/blob/3a146f4172f051ea25354e8008ee7bf154f183de/README.md) | UAV · TravelUAV | video / commands<br>Unclear | The 3,005 episodes describe the evaluation set. This release supplies a bridge and evaluation design without flight results. |
| [skydive2arm](https://github.com/yijianyi/skydive2arm)<br>[`8bc9e43`](https://github.com/yijianyi/skydive2arm/blob/8bc9e43953c7ab69bc053e7273816c845a130455/README.md) | RM65 · mock | buttons<br>Unclear | The offline page demonstrates 17 scripted steps with simplified geometry. The author explicitly reports no Skydive or hardware test. |

<a id="hardware"></a>

### Hardware interfaces · 3

| Project · source | Platform | Input · clock | What to check |
|---|---|---|---|
| [RoboTenon](https://github.com/Intelligent-Interaction/RoboTenon)<br>[`53d023b`](https://github.com/Intelligent-Interaction/RoboTenon/blob/53d023b75402a572e03cd712a700f0c8ed0ca5ff/extensions/robots/skydive_anything/galbot_g1/README.md) | Galbot G1 | hold<br>Hardware | The authors describe physical motion checks. The fake driver covers the interface and kinematics. Galbot G1 and Unitree G1 are different platforms. |
| [skylive-so-arm101](https://github.com/monicaffy108-alt/skylive-so-arm101)<br>[`61a47dd`](https://github.com/monicaffy108-alt/skylive-so-arm101/blob/61a47dd127acd8cbc0c1a9a4fdf6430698e98283/README.md) | SO-ARM101 | jog / joints<br>Hardware | A macOS panel offers a USB serial backend and a 2D mock. Check the backend before treating a recording as a hardware trial. |
| [UR3 Console](https://github.com/Go-Youngster/-skydive-ur3)<br>[`3cc9d12`](https://github.com/Go-Youngster/-skydive-ur3/blob/3cc9d12b29de32a3462c6a11f5d34e600a1e1268/README.md) | UR3 · Robotiq | jog / step<br>Hardware | The console records camera frames, robot state and user events. The operator chooses the final label. A test pattern is available. |

<a id="context"></a>

### Related work · 6

| Project · source | Platform | Input · clock | What to check |
|---|---|---|---|
| [RoboDojo](https://github.com/RoboDojo-Benchmark/RoboDojo)<br>[`d419d61`](https://github.com/RoboDojo-Benchmark/RoboDojo/blob/d419d611ff7c5541be986c43e63420fa70e792c8/README.md) | Simulation + hardware | evaluator<br>Varies | Start with the task definition and evaluator version. The benchmark separates simulation tasks from physical testing. |
| [RUABench](https://github.com/RLinf/RUABench)<br>[`4defb6d`](https://github.com/RLinf/RUABench/blob/4defb6d2d73bb902bf30eced3d0bfa5df0ecc8fc/README.md) | Isaac Sim | evaluator<br>Varies | Compare the paused protocol with 0.125×, 0.25× and 1× clocks. A shared task name alone does not fix the timing conditions. |
| [Robodive](https://github.com/OpenDCAI/Robodive)<br>[`86b6f09`](https://github.com/OpenDCAI/Robodive/blob/86b6f09d9f0fffb895a50785054b2e6a49805a0c/README.md) | LIBERO · RoboTwin · RoboDojo | streaming<br>Unclear | Check the model columns. The published table evaluates GPT-6.2 Astra and DeepSeek-V4.1-Flash. |
| [StreamRUA](https://github.com/synsis/StreamRUA)<br>[`449cc38`](https://github.com/synsis/StreamRUA/blob/449cc3846a3046a8a8fb07722f4a8d8e5a4aecef/README.md) | LIBERO-Pro · RoboDojo | streaming<br>Varies | The dashboard aligns incoming commands with arm motion. The featured live recordings use DeepSeek-V4.1-Flash-1214. |
| [NanoSkydive](https://github.com/TianyuCodings/NanoSkydive)<br>[`2b945f0`](https://github.com/TianyuCodings/NanoSkydive/blob/2b945f06a3acd4b567d4beb5f7590cbd526807ac/README.md) | MuJoCo | screen<br>Unclear | An independent implementation that can drive a block-sorting environment with a configurable vision model. |
| [RoboSky](https://github.com/phy17/RoboSky)<br>[`feb34c6`](https://github.com/phy17/RoboSky/blob/feb34c6327f550d9dd392b033c4ddeab29eedc60/README.md) | X-Trainer · Isaac Lab | keys / macros<br>Unclear | The two-arm clips use GPT-6.1 Terra. The tower run uses one stack command per reply. |

<!-- catalog:end -->

## Further reading

For background on evaluation and control design, see [RoboDojo](https://arxiv.org/abs/2607.04434), [Show-Harness](https://arxiv.org/abs/2609.10522), [An Unexpected Robot Policy](https://arxiv.org/abs/2609.24170) and [PyRUA-Coder](https://arxiv.org/abs/2612.17172). These papers predate the public Skydive launch.

Thanks to [LambdaHumanoid](https://github.com/LambdaHumanoid/Awesome-skydive-robotics) for the demo and failure index that inspired this project, and [BobQC](https://github.com/BobQC/Awesome-Skydive-for-Robotics) for the guide to control interfaces. We wrote the annotations against the linked primary sources. This independent collection is unaffiliated with OpenAI or the featured teams.
