# Embodied AI Map

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](README.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](zh/README.md)
[![WEBSITE](https://img.shields.io/badge/WEBSITE-embodiedaimap.dev-0891b2?style=for-the-badge&labelColor=0e7490)](https://embodiedaimap.dev/)
[![LICENSE](https://img.shields.io/badge/LICENSE-MIT-16a34a?style=for-the-badge&labelColor=166534)](LICENSE)
[![ROBOTS](https://img.shields.io/badge/ROBOTS-COMPATIBILITY-d97706?style=for-the-badge&labelColor=92400e)](https://embodiedaimap.dev/robots/)

<a href="https://embodiedaimap.dev/"><img src="assets/banner-en.svg" alt="Embodied AI Map, a robot arm with one joint per project category: Models 12, Datasets 3, Simulators 5, Frameworks and tools 9, Hardware and SDKs 8" width="100%"></a>

A bilingual map of embodied AI projects: licences for code, weights, data and hardware, plus robot compatibility.

Starting with open source, it shows what each project is, whether it is maintained, whether its code, weights, data and hardware allow commercial use, and which robots it works with.

37 projects so far.

**We suggest starting on the website:** [embodiedaimap.dev](https://embodiedaimap.dev/) shows the project data in this repository. You can use it on a phone, without signing in.

| Section | What you will find |
| --- | --- |
| [Projects](https://embodiedaimap.dev/#projects) | Search and filter, and check the terms for code, weights, data and hardware separately |
| [Robots](https://embodiedaimap.dev/robots/) | See which models and simulation platforms work with a robot, each with its source |
| [Star gains](https://embodiedaimap.dev/stars/) | Star changes recorded each week, not a quality ranking |
| [Weekly](https://embodiedaimap.dev/weekly/) | Read sourced updates on open projects and what to know before using them |

Know a project that belongs here, including your own? [Suggest it](https://github.com/weijt606/embodied-ai-map/issues/new?template=suggest-project.yml). There is no fee, and the [listing rules](CONTRIBUTING.md#rules-for-listings) apply to every project.

## Start from a robot

- [Berkeley Humanoid Lite](robots/berkeley-humanoid-lite.md) (open-source humanoid)
- [Koch v1.1](robots/koch-arm.md) (open-source arm)
- [LeKiwi](robots/lekiwi.md) (open-source mobile robot with one arm)
- [OpenArm](robots/openarm.md) (open-source arm, one or two arms)
- [SO-101 / SO-100](robots/so-101.md) (open-source arm)
- [Unitree G1](robots/unitree-g1.md) (commercial humanoid, not open hardware)

## Star gain ranking

Recording started on 2027-01-01. The first ranking follows about a week later.

Stars show attention, not quality, safety or fit.

## Models

| Project | What it is | Commercial use | Status | Stars |
| --- | --- | --- | --- | ---: |
| [openpi (π0 / π0-FAST / π0.5)](https://github.com/Physical-Intelligence/openpi) | Official code for the π vision-language-action models, with ALOHA, DROID and UR5 examples. | Code: Yes<br>Weights: Unclear | Active | 15,137 |
| [Isaac GR00T N1.7](https://github.com/NVIDIA/Isaac-GR00T) | A cross-embodiment VLA model with an SO-100 fine-tuning example and a Unitree G1 whole-body workflow. | Code: Yes<br>Weights: With conditions | Active | 8,560 |
| [OpenVLA](https://github.com/openvla/openvla) | A 7B open VLA model trained on Open X-Embodiment data. | Code: Yes<br>Weights: With conditions | No commits for a year | 7,460 |
| [LingBot-VLA](https://github.com/Robbyant/lingbot-vla) | A VLA model pre-trained on real data from 9 dual-arm robot configurations. | Code: Yes<br>Weights: Unclear | Slow | 1,927 |
| [Wall-X / WALL-OSS](https://github.com/X-Square-Robot/wall-x) | X Square Robot's embodied foundation models and training code. | Code: Yes<br>Weights: Unclear | Active | 1,383 |
| [UnifoLM-WMA-0](https://github.com/unitreerobotics/unifolm-world-model-action) | Unitree's world-model-action framework for simulation and on-robot decisions. | Code: No<br>Weights: Unclear | Slow | 1,174 |
| [MolmoAct2](https://github.com/allenai/molmoact2) | Ships fine-tuned checkpoints for SO-100/101, Franka DROID and bimanual YAM. | Code: Yes<br>Weights: Unclear | Active | 856 |
| [Galaxea G0.5](https://github.com/OpenGalaxea/GalaxeaVLA) | Galaxea's VLA model, with an SO-100/101 checkpoint and deployment scripts. | Code: No<br>Weights: No | Active | 838 |
| [X-VLA](https://github.com/2toinf/X-VLA) | Adapts to different robots with a small set of learned prompts; integrated in LeRobot. | Code: Yes<br>Weights: Yes | Active | 769 |
| [UnifoLM-VLA-0](https://github.com/unitreerobotics/unifolm-vla) | Unitree's VLA model for humanoid manipulation, released with 12 G1 datasets. | Code: Unclear<br>Weights: No<br>Data: With conditions | Slow | 663 |
| [Pen spinning in beating-neural-nets](https://github.com/Trinkle23897/beating-neural-nets) | A pen-spinning program for the Dex5s hand whose controller contains no neural network, written with a coding agent and tested only in simulation. The repository also holds experiments unrelated to robots, and its stars cover all of them. | Code: Unclear | Active | 487 |
| [Unitree Dex5s Pen Spin](https://github.com/unitreerobotics/unitree_dex5s_pen_spin) | A reinforcement learning policy that spins a pen with the Unitree Dex5s hand, with a checkpoint, simulation and on-robot deployment code. | Code: Yes<br>Weights: Yes | Active | 122 |

## Datasets

| Project | What it is | Commercial use | Status | Stars |
| --- | --- | --- | --- | ---: |
| [AgiBot World](https://github.com/OpenDriveLab/AgiBot-World) | AgiBot's bimanual manipulation dataset of about 1 million trajectories, with the GO-1 model. | Code: No<br>Data: No<br>Weights: No | Slow | 3,241 |
| [Open X-Embodiment](https://github.com/google-deepmind/open_x_embodiment) | Robot data from many labs in one RLDS format, plus RT-1-X weights. | Code: Yes<br>Data: Unclear<br>Weights: Unclear | Active | 2,207 |
| [DROID](https://github.com/droid-dataset/droid) | A real-world manipulation dataset; this repository holds the collection platform code. | Code: Unclear<br>Data: Yes | No commits for a year | 478 |

## Simulators

| Project | What it is | Commercial use | Status | Stars |
| --- | --- | --- | --- | ---: |
| [Genesis World](https://github.com/Genesis-Embodied-AI/genesis-world) | A simulation platform for robotics and embodied AI learning. | Code: Yes | Active | 30,609 |
| [MuJoCo](https://github.com/google-deepmind/mujoco) | A general-purpose physics simulator for research and development in robotics and other fields. | Code: Yes | Active | 19,507 |
| [Isaac Lab](https://github.com/isaac-sim/IsaacLab) | A GPU-accelerated robot learning framework with configurations for SO-101, G1 and others. | Code: Yes<br>Assets: With conditions | Active | 9,022 |
| [Newton](https://github.com/newton-physics/newton) | A GPU physics engine built on NVIDIA Warp that brings several solvers together. | Code: Yes | Active | 6,323 |
| [ManiSkill 3](https://github.com/mani-skill/ManiSkill) | Manipulation simulation and benchmark built on SAPIEN. | Code: Yes<br>Assets: No | Active | 3,636 |

## Frameworks and tools

| Project | What it is | Commercial use | Status | Stars |
| --- | --- | --- | --- | ---: |
| [LeRobot](https://github.com/huggingface/lerobot) | A robot learning library from data collection to deployment, with support for multiple models and robots. | Code: Yes | Active | 29,839 |
| [ROS 2](https://github.com/ros2/ros2) | Robot middleware and tools; this repository is the entry point. | Code: With conditions | Active | 6,571 |
| [RLinf](https://github.com/RLinf/RLinf) | Reinforcement learning infrastructure for embodied and agentic AI. | Code: Yes<br>Weights: Unclear | Active | 5,892 |
| [Dora](https://github.com/dora-rs/dora) | Dataflow middleware for robots, written in Rust. | Code: Yes | Active | 4,161 |
| [StarVLA](https://github.com/starVLA/starVLA) | A modular codebase for developing VLA models. | Code: Yes<br>Weights: Unclear | Active | 4,066 |
| [GR00T Whole-Body Control](https://github.com/NVlabs/GR00T-WholeBodyControl) | A humanoid whole-body control platform, including the SONIC controller for G1. | Code: Yes<br>Weights: With conditions | Active | 4,053 |
| [XR Teleoperate](https://github.com/unitreerobotics/xr_teleoperate) | Teleoperation of Unitree humanoids with XR devices. | Code: Yes | Active | 1,770 |
| [Unitree RL Lab](https://github.com/unitreerobotics/unitree_rl_lab) | Reinforcement learning environments on Isaac Lab for Go2, H1 and the 29-DoF G1. | Code: Yes<br>Weights: Yes | No commits for a year | 1,512 |
| [Unitree Dex5-S Vision Teleoperation](https://github.com/unitreerobotics/unitree_dex5s_vision_teleop) | Teleoperates the Unitree Dex5-S hand by tracking a human hand with a standard USB camera. | Code: Yes | Active | 40 |

## Hardware and SDKs

| Project | What it is | Commercial use | Status | Stars |
| --- | --- | --- | --- | ---: |
| [SO-100 / SO-101](https://github.com/TheRobotStudio/SO-ARM100) | An open robot arm you can print and assemble, officially supported by LeRobot. | Hardware: Yes | Active | 8,742 |
| [OpenArm](https://github.com/enactic/openarm) | A 7-DoF humanoid arm with CAD, ROS 2 and simulation models. | Code: Yes<br>Hardware: With conditions | Active | 3,812 |
| [Koch arm (Low-Cost Robot)](https://github.com/AlexanderKoch-Koch/low_cost_robot) | A low-cost robot arm using Dynamixel servos. | Hardware: Yes | No commits for a year | 3,436 |
| [Berkeley Humanoid Lite](https://github.com/HybridRobotics/berkeley-humanoid-lite) | An open humanoid robot with 3D-printed gearboxes. | Code: Yes<br>Assets: With conditions | Slow | 2,500 |
| [Reachy Mini](https://github.com/pollen-robotics/reachy_mini) | A desktop robot for developers. | Code: Yes<br>Hardware: No | Active | 1,761 |
| [LeKiwi](https://github.com/SIGRobotics-UIUC/LeKiwi) | A low-cost mobile manipulator supported by LeRobot. | Hardware: Yes | Active | 1,582 |
| [Unitree SDK2](https://github.com/unitreerobotics/unitree_sdk2) | Unitree's official C++ SDK; the robots themselves are not open hardware. | Code: Yes | Active | 1,511 |
| [K-Bot](https://github.com/kscalelabs/kbot) | Open humanoid robot design; the company was reported to have shut down in November 2025. | Code: Unclear<br>Hardware: With conditions | Reported closed | 417 |

For licence names, sources and contradictions, see [licence details](licenses.md).

To browse by company, institution or person, see [maintainers](maintainers.md).

## Notes

- "Commercial use" is our reading of each licence, not legal advice. Read the original first. "Yes" still means following its terms, such as attribution.
- We list projects that publish at least one of these: code, weights, data or hardware designs. Public does not always mean open source: some projects forbid commercial use and some state no licence; see the licence details.
- We do not trace the licences of all training data and base models; we note problems where we found them.
- Projects are sorted by stars. That is not a recommendation or a quality ranking. Listing is not an endorsement.
- Compatibility means the documentation says so. It does not mean safe, or tested by us. Robots can injure people: follow the maker's safety instructions.
- Status comes from the last commit on the default branch: active within six months, slow within a year.
- Stars and status updated: 2027-01-01, refreshed automatically every week.
- Licences and compatibility checked: 2027-01-01.
- Names and trademarks belong to their owners. This project is not affiliated with them.
- See the full [disclaimer](DISCLAIMER.md).

To report a mistake or suggest a project, see [Contributing](CONTRIBUTING.md). The code, data, text and images in this repository are under the [MIT licence](LICENSE). The projects listed have their own licences, and their names and trademarks are not covered by ours. Nor are this project's own names and website logo; see the [disclaimer](DISCLAIMER.md).

To cite this project, give its name, the address https://embodiedaimap.dev and the date you accessed it, or use [CITATION.cff](CITATION.cff). For a licence or compatibility claim, also cite the original source we link to.
