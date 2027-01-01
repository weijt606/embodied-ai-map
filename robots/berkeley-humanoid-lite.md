# Berkeley Humanoid Lite: which models run on it?

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](berkeley-humanoid-lite.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/robots/berkeley-humanoid-lite.md)
[![HOME](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**Listed here with a ready checkpoint:** Berkeley Humanoid Lite RL policies.

"Checkpoint available" means weights trained on real or simulated data from this robot (or its series) are public and official docs or scripts name them and show how to run them. It does not mean they will work on your task.

Based on official code and documentation; we have not tested it. "Nothing found" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.

## Models

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| Berkeley Humanoid Lite RL policies | 🟢 Checkpoint available | The repository has trained policies with matching configurations. The docs give the command to run them in MuJoCo; choose a supplied configuration such as policy_humanoid.yaml. The documented training runs in Isaac Lab simulation, and there are steps for the real robot. The policies follow speed commands from a gamepad, not language instructions. | [Link](https://github.com/HybridRobotics/Berkeley-Humanoid-Lite/tree/984741a3623c93b0583ccfdc479f1f8b1c4d900e/configs) |
| ACT (LeRobot) | ⚪ Nothing found | The LeRobot page in the official docs only says "Coming soon". | [Link](https://berkeley-humanoid-lite.gitbook.io/docs/lerobot-integration) |
| GR00T N1.7 | ⚪ Nothing found | We found no mention of Berkeley Humanoid Lite in the official repository. | [Link](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| openpi | ⚪ Nothing found | We found no mention of Berkeley Humanoid Lite in the official repository. | [Link](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ Nothing found | We found no mention of Berkeley Humanoid Lite in the official repository. | [Link](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ Nothing found | We found no mention of Berkeley Humanoid Lite in the official repository. | [Link](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## Simulation platforms

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 Simulation | The project provides its own Isaac Lab training environment. It is installed separately and does not come with Isaac Lab. | [Link](https://berkeley-humanoid-lite.gitbook.io/docs/getting-started-with-software/training-environment) |
| MuJoCo | 🟣 Simulation | An official script runs the trained policies here. The Berkeley Humanoid in MuJoCo Menagerie is a different robot. | [Link](https://berkeley-humanoid-lite.gitbook.io/docs/getting-started-with-software/sim2sim-validation) |

Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).

Checked: 2027-01-01
