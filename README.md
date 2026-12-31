# py2rely - The Python Pipeline To Rely On 
[![License](https://img.shields.io/pypi/l/py2rely.svg?color=green)](https://github.com/chanzuckerberg/py2rely/blob/main/LICENSE)
[![PyPI](https://img.shields.io/pypi/v/py2rely.svg?color=green)](https://pypi.org/project/py2rely/)
[![Python Version](https://img.shields.io/pypi/pyversions/py2rely.svg?color=green)](https://www.python.org/)
[![Preprint](https://img.shields.io/badge/preprint-Research%20Square-blue)](https://www.researchsquare.com/article/rs-10374846/v1)

Pythonic to Relion interface for streamlined sub-tomogram averaging on SLURM HPC clusters.

## Introduction

py2rely simplifies and accelerates the execution of RELION-based sub-tomogram averaging (STA) workflows on SLURM-based high-performance computing (HPC) systems. Designed for rapid iteration and evaluation of particle picking strategies, py2rely integrates with existing tilt series alignment from AreTomo and particle coordinate storage from [copick](https://github.com/copick/copick), making it ideal for automated benchmarking and structure validation.

## 💫 Key Features

* ⚙️ Automated job preparation: One-command setup of RELION STA workflows including particle extraction, classification, and refinement.
* 🔄 Copick integration: Seamless import of particle coordinates from copick metadata storage.
* 🧭 Tilt series-aware: Direct input of alignment and metadata from AreTomo processing pipelines.
* 🚀 SLURM-native execution: Jobs are launched, monitored, and managed directly on HPC SLURM environments.
* 🧠 Validation-ready: Quickly test new particle picking algorithms and assess their reconstruction outcomes with minimal setup.
* 🤖 Agentic support: Drive the full workflow from Claude Code, Codex, and other AI coding agents with the bundled skill and MCP server.

## 🚀 Getting Started

### Installation

py2rely is availableon PyPI and can be installed using pip:
```bash
pip install py2rely
```

## 📚 Documentation 

For comprehensive guides, usage examples, and API references, visit the [documentation](https://chanzuckerberg.github.io/py2rely/).
To drive py2rely from Claude Code, Codex, or other AI coding agents, see the [agent guide](https://chanzuckerberg.github.io/py2rely/user-guide/claude-code-mcp/).

## 📄 Citation

If you use py2rely in your research, please use the following BibTeX entry.

```bibtex
@article{schwartz2026py2rely,
  title     = {Automated in situ CryoET Structure Determination with a Self-Configuring Workflow},
  author    = {Schwartz, Jonathan and Ji, Daniel and Ermel, Utz and Hutchings, Joshua and Woldeyes, Rahel and Zhao, Zhuowen and Henkel, Christof and Ali, Mallak and Yu, Yue and Agard, David and Paraan, Mohammadreza and Carragher, Bridget and Kimanius, Dari},
  note      = {Preprint},
  year      = {2026},
  doi       = {10.21203/rs.3.rs-10374846/v1}
}
```

## 🤝 Contributing 

This project adheres to the Contributor Covenant [code of conduct](https://github.com/chanzuckerberg/.github/blob/master/CODE_OF_CONDUCT.md).
By participating, you are expected to uphold this code. 
Please report unacceptable behavior to [opensource@chanzuckerberg.com](mailto:opensource@chanzuckerberg.com).

## 🔒 Security

If you believe you have discovered a security vulnerability, please report it responsibly to security@chanzuckerberg.com.
