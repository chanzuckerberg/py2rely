# py2rely - The Python Pipeline To Rely On 
[![License](https://img.shields.io/pypi/l/py2rely.svg?color=green)](https://github.com/chanzuckerberg/py2rely/raw/main/LICENSE)
[![PyPI](https://img.shields.io/pypi/v/py2rely.svg?color=green)](https://pypi.org/project/py2rely/)
[![Python Version](https://img.shields.io/pypi/pyversions/py2rely.svg?color=green)](https://www.python.org/)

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

### AI coding agents

You can also let an AI coding agent build and run these commands for you. py2rely ships a skill and MCP server for Claude Code, Codex, and other agents. In Claude Code:

```
/plugin marketplace add chanzuckerberg/py2rely
/plugin install py2rely@py2rely
```

See the [agent guide](https://chanzuckerberg.github.io/py2rely/user-guide/claude-code-mcp/) for Codex and MCP-only setup.

## 📚 Documentation 

For comprehensive guides, usage examples, and API references, visit the [documentation](https://chanzuckerberg.github.io/py2rely/).

## 🤝 Contributing 

This project adheres to the Contributor Covenant [code of conduct](https://github.com/chanzuckerberg/.github/blob/master/CODE_OF_CONDUCT.md).
By participating, you are expected to uphold this code. 
Please report unacceptable behavior to [opensource@chanzuckerberg.com](mailto:opensource@chanzuckerberg.com).

## 🔒 Security

If you believe you have discovered a security vulnerability, please report it responsibly to security@chanzuckerberg.com.
