# 具身智能地图 Embodied AI Map

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](README.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../README.md)
[![WEBSITE](https://img.shields.io/badge/WEBSITE-embodiedaimap.dev-0891b2?style=for-the-badge&labelColor=0e7490)](https://embodiedaimap.dev/zh/)
[![LICENSE](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](../LICENSE)
[![ROBOTS](https://img.shields.io/badge/ROBOTS-%E5%85%BC%E5%AE%B9%E8%A1%A8-d97706?style=for-the-badge&labelColor=92400e)](https://embodiedaimap.dev/zh/robots/)

<a href="https://embodiedaimap.dev/zh/"><img src="../assets/banner-zh.svg" alt="具身智能地图，机械臂的五个关节对应五类项目：模型 12、数据集 3、仿真器 5、框架和工具 9、硬件和 SDK 8" width="100%"></a>

具身智能项目的双语地图：代码、权重、数据和硬件的许可证，以及机器人兼容情况。

从开源项目做起，逐个说明：是什么、还在不在维护、代码、权重、数据和硬件分别能不能商用，能和哪些机器人一起用。

现有 37 个项目。

**推荐从网站开始看**：[embodiedaimap.dev](https://embodiedaimap.dev/zh/) 展示本仓库的项目资料，可以在手机上打开，无需登录。

| 栏目 | 内容 |
| --- | --- |
| [项目](https://embodiedaimap.dev/zh/#projects) | 搜索、筛选，并分别查看代码、权重、数据和硬件的许可 |
| [机器人](https://embodiedaimap.dev/zh/robots/) | 查某款机器人能用哪些模型和仿真平台，每条附来源 |
| [星标榜](https://embodiedaimap.dev/zh/stars/) | 每周记录的星标变化，不代表质量 |
| [本周动态](https://embodiedaimap.dev/zh/weekly/) | 看附来源的开源更新和使用前要留意的事 |

想推荐项目，包括你自己的？[填写推荐表](https://github.com/weijt606/embodied-ai-map/issues/new?template=suggest-project.yml)。不收取费用，所有项目都按[收录规则](CONTRIBUTING.md#收录规则)处理。

## 从机器人开始找

- [Berkeley Humanoid Lite](robots/berkeley-humanoid-lite.md) (开源人形机器人)
- [Koch v1.1](robots/koch-arm.md) (开源机械臂)
- [LeKiwi](robots/lekiwi.md) (开源移动机器人，带一条机械臂)
- [OpenArm](robots/openarm.md) (开源机械臂，可单臂或双臂)
- [SO-101 / SO-100](robots/so-101.md) (开源机械臂)
- [Unitree G1](robots/unitree-g1.md) (商用人形机器人，本体不开源)

## 新增星标榜

从 2027-01-01 开始记录，约一周后公布第一期。

星标反映关注度，不代表质量、安全或适用性。

## 模型

| 项目 | 简介 | 能否商用 | 状态 | 星标数 |
| --- | --- | --- | --- | ---: |
| [openpi (π0 / π0-FAST / π0.5)](https://github.com/Physical-Intelligence/openpi) | π 系列视觉语言动作模型的官方代码，附 ALOHA、DROID、UR5 示例。 | 代码：可商用<br>权重：不明确 | 活跃 | 15,137 |
| [Isaac GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) | 面向多种机器人本体的 VLA 模型，附 SO-100 微调示例和宇树 G1 全身控制流程。 | 代码：可商用<br>权重：有条件 | 活跃 | 8,560 |
| [OpenVLA](https://github.com/openvla/openvla) | 70 亿参数的开源 VLA 模型，用 Open X-Embodiment 数据训练。 | 代码：可商用<br>权重：有条件 | 超过一年没更新 | 7,460 |
| [LingBot-VLA](https://github.com/Robbyant/lingbot-vla) | 用 9 种双臂机器人的真实数据预训练的 VLA 模型。 | 代码：可商用<br>权重：不明确 | 更新放缓 | 1,927 |
| [Wall-X / WALL-OSS](https://github.com/X-Square-Robot/wall-x) | 自变量机器人的具身基础模型和训练代码。 | 代码：可商用<br>权重：不明确 | 活跃 | 1,383 |
| [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) | 宇树的世界模型与动作生成框架，可用于仿真交互和实机决策。 | 代码：不可商用<br>权重：不明确 | 更新放缓 | 1,174 |
| [MolmoAct2](https://github.com/allenai/molmoact2) | 提供 SO-100/101、Franka DROID、双臂 YAM 的现成微调权重。 | 代码：可商用<br>权重：不明确 | 活跃 | 856 |
| [Galaxea G0.5](https://github.com/OpenGalaxea/GalaxeaVLA) | 星海图的 VLA 模型，提供 SO-100/101 现成权重和部署脚本。 | 代码：不可商用<br>权重：不可商用 | 活跃 | 838 |
| [X-VLA](https://github.com/2toinf/X-VLA) | 用少量可学习的提示向量适配不同机器人，已接入 LeRobot。 | 代码：可商用<br>权重：可商用 | 活跃 | 769 |
| [UnifoLM-VLA-0](https://github.com/unitreerobotics/unifolm-vla) | 宇树面向人形机器人操作的 VLA 模型，附 12 个 G1 数据集。 | 代码：不明确<br>权重：不可商用<br>数据：有条件 | 更新放缓 | 663 |
| [Pen spinning in beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) | 控制器不含神经网络的 Dex5s 转笔程序，借助编程智能体编写，只在仿真里测过。仓库还包含与机器人无关的实验，星标数按整个仓库计算。 | 代码：不明确 | 活跃 | 487 |
| [Unitree Dex5s Pen Spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) | 让宇树 Dex5s 灵巧手转笔的强化学习策略，附权重、仿真和实机部署代码。 | 代码：可商用<br>权重：可商用 | 活跃 | 122 |

## 数据集

| 项目 | 简介 | 能否商用 | 状态 | 星标数 |
| --- | --- | --- | --- | ---: |
| [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World) | 智元的双臂操作数据集，约 100 万条轨迹，附 GO-1 模型。 | 代码：不可商用<br>数据：不可商用<br>权重：不可商用 | 更新放缓 | 3,241 |
| [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment) | 把多家机构的机器人数据统一成 RLDS 格式，并提供 RT-1-X 权重。 | 代码：可商用<br>数据：不明确<br>权重：不明确 | 活跃 | 2,207 |
| [DROID](https://github.com/droid-dataset/droid) | 真实场景机器人操作数据集；这个仓库是采集平台代码。 | 代码：不明确<br>数据：可商用 | 超过一年没更新 | 478 |

## 仿真器

| 项目 | 简介 | 能否商用 | 状态 | 星标数 |
| --- | --- | --- | --- | ---: |
| [Genesis World](https://github.com/Genesis-Embodied-AI/genesis-world) | 面向机器人和具身智能学习的仿真平台。 | 代码：可商用 | 活跃 | 30,609 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | 通用物理仿真器，面向机器人等领域的研究和开发。 | 代码：可商用 | 活跃 | 19,507 |
| [Isaac Lab](https://github.com/isaac-sim/IsaacLab) | GPU 加速的机器人学习框架，自带 SO-101、G1 等机器人配置。 | 代码：可商用<br>资产：有条件 | 活跃 | 9,022 |
| [Newton](https://github.com/newton-physics/newton) | 基于 NVIDIA Warp 的 GPU 物理引擎，集成多种求解器。 | 代码：可商用 | 活跃 | 6,323 |
| [ManiSkill 3](https://github.com/mani-skill/ManiSkill) | 基于 SAPIEN 的操作任务仿真和基准。 | 代码：可商用<br>资产：不可商用 | 活跃 | 3,636 |

## 框架和工具

| 项目 | 简介 | 能否商用 | 状态 | 星标数 |
| --- | --- | --- | --- | ---: |
| [LeRobot](https://github.com/huggingface/lerobot) | 覆盖数据采集、训练和部署的机器人学习库，接入多种模型和机器人。 | 代码：可商用 | 活跃 | 29,839 |
| [ROS 2](https://github.com/ros2/ros2) | 机器人通信中间件和工具集；这个仓库是总入口。 | 代码：有条件 | 活跃 | 6,571 |
| [RLinf](https://github.com/RLinf/RLinf) | 面向具身智能和智能体的强化学习训练框架。 | 代码：可商用<br>权重：不明确 | 活跃 | 5,892 |
| [Dora](https://github.com/dora-rs/dora) | 用 Rust 写的机器人数据流中间件。 | 代码：可商用 | 活跃 | 4,161 |
| [StarVLA](https://github.com/starVLA/starVLA) | 模块化的 VLA 模型开发代码库。 | 代码：可商用<br>权重：不明确 | 活跃 | 4,066 |
| [GR00T Whole-Body Control](https://github.com/NVlabs/GR00T-WholeBodyControl) | 人形机器人全身控制平台，包含用于 G1 的 SONIC 控制器。 | 代码：可商用<br>权重：有条件 | 活跃 | 4,053 |
| [XR Teleoperate](https://github.com/unitreerobotics/xr_teleoperate) | 用 XR 设备遥操作宇树人形机器人。 | 代码：可商用 | 活跃 | 1,770 |
| [Unitree RL Lab](https://github.com/unitreerobotics/unitree_rl_lab) | 基于 Isaac Lab 的强化学习环境，支持 Go2、H1 和 G1 29 自由度版。 | 代码：可商用<br>权重：可商用 | 超过一年没更新 | 1,512 |
| [Unitree Dex5-S Vision Teleoperation](https://github.com/unitreerobotics/unitree_dex5s_vision_teleop) | 用普通 USB 摄像头跟踪人手，遥操作宇树 Dex5-S 灵巧手。 | 代码：可商用 | 活跃 | 40 |

## 硬件和 SDK

| 项目 | 简介 | 能否商用 | 状态 | 星标数 |
| --- | --- | --- | --- | ---: |
| [SO-100 / SO-101](https://github.com/TheRobotStudio/SO-ARM100) | 可自己打印和组装的开源机械臂，LeRobot 官方支持。 | 硬件：可商用 | 活跃 | 8,742 |
| [OpenArm](https://github.com/enactic/openarm) | 7 自由度仿人机械臂，提供 CAD、ROS 2 和仿真模型。 | 代码：可商用<br>硬件：有条件 | 活跃 | 3,812 |
| [Koch arm (Low-Cost Robot)](https://github.com/AlexanderKoch-Koch/low_cost_robot) | 使用 Dynamixel 舵机的低成本机械臂。 | 硬件：可商用 | 超过一年没更新 | 3,436 |
| [Berkeley Humanoid Lite](https://github.com/HybridRobotics/berkeley-humanoid-lite) | 使用 3D 打印减速器的开源人形机器人。 | 代码：可商用<br>资产：有条件 | 更新放缓 | 2,500 |
| [Reachy Mini](https://github.com/pollen-robotics/reachy_mini) | 面向开发者的桌面机器人。 | 代码：可商用<br>硬件：不可商用 | 活跃 | 1,761 |
| [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) | 低成本移动操作机器人，LeRobot 已支持。 | 硬件：可商用 | 活跃 | 1,582 |
| [Unitree SDK2](https://github.com/unitreerobotics/unitree_sdk2) | 宇树机器人的官方 C++ SDK；机器人本体不开源。 | 代码：可商用 | 活跃 | 1,511 |
| [K-Bot](https://github.com/kscalelabs/kbot) | 开源人形机器人设计；据报道，公司已于 2025 年 11 月停止运营。 | 代码：不明确<br>硬件：有条件 | 据报道已停止运营 | 417 |

许可证原文、依据和矛盾之处见[许可证明细](licenses.md)。

想按公司、机构或个人查找，见[维护方目录](maintainers.md)。

## 说明

- “能否商用”是我们对许可证的理解，不是法律意见，使用前请读原文。标“可商用”的也要遵守署名等条款。
- 收录标准：代码、权重、数据或硬件设计至少有一项公开。公开不等于开源：有些项目禁止商用，有些没写许可证，请看许可证明细。
- 我们没有逐一追查训练数据和底座模型的许可，只在发现问题时写明。
- 各类项目按星标数排序，不代表推荐，也不代表质量高低。收录也不代表认可。
- 兼容关系只说明文档里写了支持，不代表安全，也不代表我们实测过。机器人可能伤人，上电前请按厂商要求做好防护。
- 状态按仓库默认分支最后一次提交计算：半年内为活跃，半年到一年为更新放缓。
- 星标数和状态更新日期：2027-01-01，每周自动更新。
- 许可证和兼容资料核实日期：2027-01-01。
- 各项目的名称和商标归其所有者，本项目与它们没有隶属或合作关系。
- 完整说明见[免责声明](DISCLAIMER.md)。

发现错误或想推荐项目，见[贡献说明](CONTRIBUTING.md)。本仓库的代码、数据、文字和配图采用 [MIT 许可](../LICENSE)；被收录的项目各有自己的许可证，它们的名称和商标不在此许可范围内，本项目的名称和网站 logo 也不在内，见[免责声明](DISCLAIMER.md)。

引用本项目时，请写明名称、网址 https://embodiedaimap.dev 和访问日期，或使用 [CITATION.cff](../CITATION.cff)。引用许可证或兼容结论时，请同时引用我们附的原始来源。
