# Unitree G1: which models run on it?

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](unitree-g1.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/robots/unitree-g1.md)
[![HOME](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**Listed here with a ready checkpoint:** SONIC (GEAR-SONIC), SONIC walk (sonic_walk), UnifoLM-VLA-0, UnifoLM-WMA-0.

"Checkpoint available" means weights trained on real or simulated data from this robot (or its series) are public and official docs or scripts name them and show how to run them. It does not mean they will work on your task.

Based on official code and documentation; we have not tested it. "Nothing found" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.

## Models

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| SONIC (GEAR-SONIC) | 🟢 Checkpoint available | NVIDIA released three G1 checkpoints. This is a whole-body controller for motion tracking and teleoperation; it does not follow language instructions by itself. | [Link](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md) |
| SONIC walk (sonic_walk) | 🟢 Checkpoint available | A π0.5 fine-tune for walking only, published from a personal account. LeRobot documents simulation and on-robot steps. 29-DoF version only. The model page says Apache 2.0, while its base model is labelled Gemma. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| UnifoLM-VLA-0 | 🟢 Checkpoint available | The VLA-Base checkpoint was trained on Unitree G1 data, and the official on-robot inference script loads it directly. Your own tasks still need fine-tuning. Weights are non-commercial. | [Link](https://github.com/unitreerobotics/unifolm-vla/blob/ff6c39aeb0454cfb95418c66aef40ca777f935c1/scripts/eval_scripts/run_real_eval_server.sh) |
| UnifoLM-WMA-0 | 🟢 Checkpoint available | The Dual checkpoint was trained on data that includes one G1 task (packing a camera), and the docs give the on-robot command for it. Other tasks need training. Code is non-commercial; the weights licence contradicts itself. | [Link](https://github.com/unitreerobotics/unifolm-world-model-action/blob/3e198de68de55f93f24b3ad623dd499390aaee45/README.md) |
| GR00T N1.7 + SONIC | 🔵 Needs training or fine-tuning | NVIDIA's SONIC workflow covers data collection, fine-tuning and deployment, and needs fine-tuning. NVIDIA also publishes G1 weights for a single apple pick-and-place task, but we found no on-robot steps for them. | [Link](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| π0.5 (LeRobot) | 🔵 Needs training or fine-tuning | LeRobot's G1 guide uses π0.5 as its training example; you supply the data. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| StarVLA | 🔵 Needs training or fine-tuning | The official example covers data conversion, training and deployment, and calls itself a workflow scaffold. Teleoperation and whole-body control come from external projects. | [Link](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/examples/realRobots/UnitreeG1_WholeBody/README.md) |
| openpi | ⚪ Nothing found | G1 is absent from the official README and examples folder. | [Link](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| SmolVLA | ⚪ Nothing found | LeRobot's SmolVLA page does not mention G1. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| OpenVLA | ⚪ Nothing found | Not mentioned in the official README. | [Link](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## Simulation platforms

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 Simulation | Ships several G1 configurations; pairs with Unitree RL Lab for reinforcement learning. | [Link](https://github.com/isaac-sim/IsaacLab/blob/1861999b2eb4625636eb1dc6a79cc680f6683f30/source/isaaclab_assets/isaaclab_assets/robots/unitree.py) |
| MuJoCo | 🟣 Simulation | MuJoCo Menagerie has a G1 model. LeRobot's MuJoCo simulation supports only the 29-DoF version. | [Link](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/unitree_g1) |
| ManiSkill 3 | 🟣 Simulation | Ships G1. | [Link](https://github.com/mani-skill/ManiSkill/tree/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/agents/robots/unitree_g1) |
| Isaac Lab-Arena | 🟣 Simulation | The official tutorial evaluates GR00T N1.6 on a G1 box-moving task in simulation and provides weights for that task. The project README marks it as alpha and says its APIs will change. | [Link](https://github.com/isaac-sim/IsaacLab-Arena/blob/8c8778f7f858e005425e601149ff913e43392a5a/docs/pages/example_workflows/locomanipulation/step_5_evaluation.rst) |
| Newton | 🟣 Simulation | An official example runs pretrained control policies on the G1 (23 and 29 DoF), steered by keyboard. They control motion and do not follow language instructions. | [Link](https://github.com/newton-physics/newton/blob/7b18fb9d2736d6e356b7e657f4fc270021285543/newton/examples/robot/example_robot_policy.py) |

Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).

Checked: 2027-01-01
