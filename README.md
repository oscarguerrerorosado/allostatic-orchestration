# Drive Competition Underlies Effective Allostatic Orchestration

## 📄 Abstract

<p align="center">
  <img src="img/VisualAbstract.jpg" alt="Model Overview" width="70%">
</p>

Living systems ensure their fitness by self-regulating. The optimal matching of their behavior to the opportunities and demands of the ever-changing natural environment is crucial for satisfying physiological and cognitive needs. Although homeostasis has explained how organisms maintain their internal states within a desirable range, the problem of orchestrating different homeostatic systems has not been fully explained yet. In the present paper, we argue that attractor dynamics emerge from the competitive relation of internal drives, resulting in the effective regulation of adaptive behaviors. To test this hypothesis, we develop a biologically-grounded attractor model of allostatic orchestration that is embedded into a synthetic agent. Results show that the resultant neural mass model allows the agent to reproduce the navigational patterns of a rodent in an open field. Moreover, when exploring the robustness of our model in a dynamically changing environment, the synthetic agent pursues the stability of the self, being its internal states dependent on environmental opportunities to satisfy its needs. Finally, we elaborate on the benefits of resetting the model’s dynamics after drive-completion behaviors. Altogether, our studies suggest that the neural mass allostatic model adequately reproduces self-regulatory dynamics while overcoming the limitations of previous models.

## 🧠 Project Description

This repository includes the source code for the publication:

**Drive competition underlies effective allostatic orchestration**
Oscar Guerrero Rosado et al. — *Frontiers in Robotics and AI*, 2022
[https://doi.org/10.3389/frobt.2022.1052998](https://doi.org/10.3389/frobt.2022.1052998)

### 🧩 Components

- **`attractor.py`**
  Core Wilson-Cowan neural mass attractor model. Implements the drive competition mechanism underlying allostatic orchestration.

- **`allostractor_StaticEnv.py`**
  Study 1: Open field test. A synthetic agent navigates a static environment while regulating two competing internal needs (temperature and thirst).

- **`allostractor_DynamicEnv.py`**
  Study 2: Dynamic environment. The temperature gradient shifts over time, testing the agent's robustness under changing environmental conditions.

- **`allostractor_DynamicEnv_Inh.py`**
  Study 3: Criticality-driven decision reset. Extends Study 2 with an inhibition mechanism that resets attractor dynamics after drive completion.

- **`q-var.py`**
  Parameter search script. Systematically varies the competition parameter `q` and noise variance `var` across 121 conditions.

- **`analysis/`**
  Jupyter notebooks for data analysis and figure generation for all three studies.

- **`Sanchez Fibla et al. (2010) replication/`**
  Replication of the [first computational model of allostatic orchestration](https://www.worldscientific.com/doi/abs/10.1142/S0219525910002621), extended with a third drive (energy).

---

## ⚙️ Installation

### ✅ Requirements

- Python 3.x

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Simulations

Each script can be run directly from the command line:

```bash
python allostractor_StaticEnv.py
python allostractor_DynamicEnv.py
python allostractor_DynamicEnv_Inh.py
```

Data saves automatically to a `data/` subfolder relative to the script location.

### ⚙️ Configuration

At the top of each script, the following flags control execution:

| Flag | Default | Description |
|---|---|---|
| `Group_simulations` | `True` | Run full batch of 50 simulations |
| `num_simulations` | `50` | Number of simulations per batch |
| `num_timesteps` | `100000` | Timesteps per simulation |
| `plotting` | `False` | Enable real-time visualization |

### 🔍 Parameter Search

To run the full parameter search across `q` and `var` values:

```bash
python q-var.py
```

This generates 121 conditions (11 values of `q` × 11 values of `var`) with 20 simulations each, saving results to `data/Q-Var/`.

---

## 📊 Analysis

Jupyter notebooks in the `analysis/` folder reproduce all figures from the publication. Run them after generating simulation data with the scripts above.

---

## 🔗 Related Work

This model is extended in subsequent publications:

- [ALIFE 2025](https://direct.mit.edu/isal/proceedings/isal2025/37/49/134044?guestAccessKey=) — Biomimetic self-regulation in intrinsically motivated robots
- [IROS 2025](https://ieeexplore.ieee.org/abstract/document/11246932) — Motivational Cognitive Maps Allow Robot Biomimetic Autonomy

---

## 📬 Contact

For questions or issues, feel free to contact Oscar Guerrero Rosado at guerrerorosado.o@gmail.com





