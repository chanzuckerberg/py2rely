# Changelog

## [0.8.1](https://github.com/chanzuckerberg/py2rely/compare/py2rely-v0.8.0...py2rely-v0.8.1) (2026-12-31)


### 🐞 Bug Fixes

* default star2copick --suffix to empty ([3583593](https://github.com/chanzuckerberg/py2rely/commit/3583593ef3a68f227e5a0f468339782d34fce090))
* size direct runs from available CPUs and enforce the auto-refine cap ([4092647](https://github.com/chanzuckerberg/py2rely/commit/4092647c39abf6206e145f44b32b75df04ad2c58))
* submitit resource sizing, bin1 --submitit, and star2copick run names ([2ca1c6e](https://github.com/chanzuckerberg/py2rely/commit/2ca1c6eef19259877b0025d51fdc39062abf9dad))
* submitit resource sizing, bin1 --submitit, and star2copick run names ([55a1ca8](https://github.com/chanzuckerberg/py2rely/commit/55a1ca846c950ad94639973b6c6ec275350ab373))


### 📝 Documentation

* update star2copick suffix default in the agent skill ([5dade0f](https://github.com/chanzuckerberg/py2rely/commit/5dade0fcd4384b94f9187037538d1bed6755eeec))

## [0.8.0](https://github.com/chanzuckerberg/py2rely/compare/py2rely-v0.7.1...py2rely-v0.8.0) (2026-12-31)


### ✨ Features

* agent skill and plugin marketplace for Claude Code, Codex, and other agents ([2e1bb19](https://github.com/chanzuckerberg/py2rely/commit/2e1bb19db6c4273f293a78b8e7f0231616329a45))
* agent skill and plugin marketplace for Claude Code, Codex, and other agents ([6848142](https://github.com/chanzuckerberg/py2rely/commit/6848142ad02ac7c1fabe44e83a7743392d9cbdf9))


### 🐞 Bug Fixes

* Add badges for license and PyPI version ([4b0887c](https://github.com/chanzuckerberg/py2rely/commit/4b0887c0394f569c8732d92e435cb121be3e26a8))


### 📝 Documentation

* address review of the agent skill ([e94a6e7](https://github.com/chanzuckerberg/py2rely/commit/e94a6e70c80a78ccf615fe1a49113941795f4d02))
* keep CLAUDE.md as on main and trim the README agent section ([84112ce](https://github.com/chanzuckerberg/py2rely/commit/84112ce676666b875606f05ed6cf2fd36b311921))


### ⚙ Continuous Integration

* build docs on Python 3.12 ([4fce027](https://github.com/chanzuckerberg/py2rely/commit/4fce02748aa5d043a0fa55114369468d6977c346))

## [0.7.1](https://github.com/chanzuckerberg/py2rely/compare/py2rely-v0.7.0...py2rely-v0.7.1) (2026-08-26)


### 🐞 Bug Fixes

* **prepare:** use true per-tilt dose from `_TLT.txt` for pre-exposure ([1ba1d2d](https://github.com/chanzuckerberg/py2rely/commit/1ba1d2d428eac0443e358f8d61b3c5ed3e2f120e))
* **prepare:** use true per-tilt dose from `_TLT.txt` for pre-exposure ([587b51c](https://github.com/chanzuckerberg/py2rely/commit/587b51ce7800cd1ec35166a28494dbd8c1cdaea6))

## [0.7.0](https://github.com/chanzuckerberg/py2rely/compare/py2rely-v0.6.0...py2rely-v0.7.0) (2026-08-25)


### ✨ Features

* **dashboard:** interactive MaskCreate parameter tuner ([da3a99d](https://github.com/chanzuckerberg/py2rely/commit/da3a99d5a931411004720e0749098c028a60030e))
* **dashboard:** interactive MaskCreate parameter tuner ([61bd64b](https://github.com/chanzuckerberg/py2rely/commit/61bd64bd4083d1d1e6a7c790ee1357e666fec38b))


### 🐞 Bug Fixes

* add support for zarr-particle-tools ctf refine and polishing jobs ([5023078](https://github.com/chanzuckerberg/py2rely/commit/50230783d57050cecbdade86f9cf75e5c424de1c))
* add support for zarr-particle-tools ctf refine and polishing jobs ([29fbc41](https://github.com/chanzuckerberg/py2rely/commit/29fbc4159deecebad4b435a8ce07d9ed987b1e8d))
* apply refine3D JSON block in `routines refine3d --parameter` ([2faa9b6](https://github.com/chanzuckerberg/py2rely/commit/2faa9b6225034423d65baf3715f1c682b7242b17))
* better detection of failed RELION jobs / ccpem-pipeliner jobs ([86349db](https://github.com/chanzuckerberg/py2rely/commit/86349dbababe0359e500c50e9ef36e2dccb136be))
* better detection of failed RELION jobs / ccpem-pipeliner jobs ([37a14ff](https://github.com/chanzuckerberg/py2rely/commit/37a14ff0dfdbf7de1cf47a05a648c3e8d73114d0))
* **bin1:** register missing --submitit CLI option ([2207a50](https://github.com/chanzuckerberg/py2rely/commit/2207a5073a90220f316e2a7dd8497fe59bc93d27))
* Fix select routine CLI/bin-factor propagation ([003be9e](https://github.com/chanzuckerberg/py2rely/commit/003be9e185f8081c3e39991ef6d2203150526933))
* MPI and Submitit sizing: GPU tiering, CPU budgets, RELION refine requirements, and [#1308](https://github.com/chanzuckerberg/py2rely/issues/1308) ([f64b6f8](https://github.com/chanzuckerberg/py2rely/commit/f64b6f8c979b41969294fc510fb19774cb18f2d5))
* pass thread (compute) params to bin1 refinement and polishing ([55f8411](https://github.com/chanzuckerberg/py2rely/commit/55f8411637fd0558298b9e39c184e731be896bad))
* select routine CLI/bin-factor propagation ([f3d3b41](https://github.com/chanzuckerberg/py2rely/commit/f3d3b41577463cba2bb37f6b05d5c19cb1c52d7e))
* submitit option missing for bin1 pipeline ([4029bbe](https://github.com/chanzuckerberg/py2rely/commit/4029bbef8e07d16ac676418b25029161e69d12c5))
* use nr_threads from configured params for bin1 3d refinement, bayesian polishing ([2fb2f56](https://github.com/chanzuckerberg/py2rely/commit/2fb2f567ecacdf13e656558e6290632cc5b86fa2))


### 🧹 Miscellaneous Chores

* fix function call, clean up spacing ([005cd46](https://github.com/chanzuckerberg/py2rely/commit/005cd46ecdcf9a0dcf0b84576e73705d4c63af74))

## [0.6.0](https://github.com/chanzuckerberg/py2rely/compare/py2rely-v0.5.0...py2rely-v0.6.0) (2026-06-22)


### ✨ Features

* 2d class average picking onto the web ([fd30d26](https://github.com/chanzuckerberg/py2rely/commit/fd30d26c71180a69fa66c929ae91343bbd86d79f))
* 2d class average picking onto the web ([8e56a42](https://github.com/chanzuckerberg/py2rely/commit/8e56a4211ef8901b6b031d4f76a21ae1338a6cf4))
* Add MCP server for Claude integration ([7aa3118](https://github.com/chanzuckerberg/py2rely/commit/7aa31180a5c2a2c173acdb64b687c3972fa0483a))
* Add polishing pipeline entry point and migrate bin1/polish to submitit ([957f04c](https://github.com/chanzuckerberg/py2rely/commit/957f04c640643f64e3276aa71008b038e40c058b))
* Author query ([c992ca5](https://github.com/chanzuckerberg/py2rely/commit/c992ca5dcc4900a579f21eea3a8bb52a88575c7b))
* begin configuring release please ([5262389](https://github.com/chanzuckerberg/py2rely/commit/52623893a396bec685702a0896b99cf0e36f5b3c))
* Denovo pipeline ([c9ea842](https://github.com/chanzuckerberg/py2rely/commit/c9ea842f01de5b3bf9efca2c0dae8983168b9c1c))
* documentation ([9962280](https://github.com/chanzuckerberg/py2rely/commit/9962280e2932820bac1cba032e12a0ef317d88ea))
* documentation ([37e2b7e](https://github.com/chanzuckerberg/py2rely/commit/37e2b7e7d96dd34d565a59f4c5d469d05bd6f86c))
* Dynamic node request ([a77e2ff](https://github.com/chanzuckerberg/py2rely/commit/a77e2ff3b9d33333b264f83071a5c56a17c80d00))
* Generate Templates Internally with Pyrelion ([6c3e7b6](https://github.com/chanzuckerberg/py2rely/commit/6c3e7b67b188ca2a550e6a43694ddb97c39c925d))
* Lazy imports ([98dd8b1](https://github.com/chanzuckerberg/py2rely/commit/98dd8b166176c8ccebc4258d0d5eeb93e230bfe8))
* relion dashboard for visualizing results in any STA pipeline. ([53d995b](https://github.com/chanzuckerberg/py2rely/commit/53d995be0d630ce8afefc3751cea3701541b9d40))
* remote pytom dependency to generate template ([d558a63](https://github.com/chanzuckerberg/py2rely/commit/d558a639308288c234e94c7d462e8b00ab4db7e2))
* remove tqdm as progress bar dependency ([141b45c](https://github.com/chanzuckerberg/py2rely/commit/141b45cb21dd8412f2af95e8647464a550e8b325))
* renaming to py2rely ([23e4497](https://github.com/chanzuckerberg/py2rely/commit/23e449728629bde1d41e3bfb57202154766a4f9d))
* Slab Picking 2D Class Averaging ([d8e2052](https://github.com/chanzuckerberg/py2rely/commit/d8e2052a728ebf417d3cf20ad3089f8af4b8a59e))
* Slabs ([aead5e3](https://github.com/chanzuckerberg/py2rely/commit/aead5e382e8a63aefa05c618e3a8dabb153a1c3a))
* Starfile export ([9063616](https://github.com/chanzuckerberg/py2rely/commit/9063616c8d3d407b2fa05f7040c4a9cfe5416f8f))
* start configuring documentation ([76b0a93](https://github.com/chanzuckerberg/py2rely/commit/76b0a930ddd8e2902b1cea5e8747ac3133af8995))
* Submitit ([11e7fa7](https://github.com/chanzuckerberg/py2rely/commit/11e7fa74c003733f123d49010b6a65f6dd2f2a83))
* Swap Progress Bar to Rich Click ([1b098c9](https://github.com/chanzuckerberg/py2rely/commit/1b098c9d0ba3103a9315f3a4eb1d0e032cecfdf1))
* web page summarizing results ([304eee8](https://github.com/chanzuckerberg/py2rely/commit/304eee87678db03515304e5fb42148596bdfe5de))
* working demo for the classifier ([bace40c](https://github.com/chanzuckerberg/py2rely/commit/bace40cab3eb882e6102e70a9a47fc28c38435a0))


### 🐞 Bug Fixes

* clean up docs ([bc9670f](https://github.com/chanzuckerberg/py2rely/commit/bc9670f1ab320218f32d3ea80f63a6c4955965e3))
* clean up docs ([ab36794](https://github.com/chanzuckerberg/py2rely/commit/ab3679434bec7746bb820b45fe51a50f528e0e58))
* ensure configs are called for slab workflow ([3fbaeb3](https://github.com/chanzuckerberg/py2rely/commit/3fbaeb306abd886a961c129d991041719acd8d8f))
* ensure configs are called for slab workflow ([8286496](https://github.com/chanzuckerberg/py2rely/commit/82864968e3750d915d40f344efe33442d20ca312))
* ensure consitency for half map usage in sta pipeline ([96d3354](https://github.com/chanzuckerberg/py2rely/commit/96d3354afe9148638e75c5ef4b02b04172946b73))
* ensure consitency for half map usage in sta pipeline ([91b80e8](https://github.com/chanzuckerberg/py2rely/commit/91b80e8dacd3447fa67ff388625dea0d54d04f49))
* reference template ([932acab](https://github.com/chanzuckerberg/py2rely/commit/932acab03b201cdd5bd198e3a39eb52b944cd4ce))
* SLURM walltime request ([a972618](https://github.com/chanzuckerberg/py2rely/commit/a972618a698ce7af1d09e5727035fdf934afe53a))
