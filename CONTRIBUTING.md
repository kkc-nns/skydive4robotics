# Add a project or a run · 投稿指南

A failed or interrupted run is useful. [Open an issue](https://github.com/kkc-nns/skydive4robotics/issues/new?template=record.yml) with a public source, or send a pull request. English and Chinese are both welcome.

欢迎提交失败和中断记录。可以用中文或英文[填写表单](https://github.com/kkc-nns/skydive4robotics/issues/new?template=record.yml)，也可以直接发 PR。请去掉令牌、私人屏幕内容、设备地址和无关人员信息。

## For a run

- Name the operator, client, robot, simulator or physical setup, version and task. Distinguish a live session from replay or scripting.
- State which observations were visible and whether one submission triggers a click, motion primitive, program or full plan.
- Give the seed, layout, prompt, time budget and success rule when available. Did the clock run during inference?
- Include all known attempts, timeouts and interventions. Explain exclusions, retries and any later review. Link the logs and identify who supplied the score. Mark unknowns explicitly.

请说明操作者、机器人、仿真或真机、可见信息、单次动作范围、思考时是否暂停和成功标准。尽量公开首次尝试、重试、超时和人工干预，说明选取规则，最好附日志。缺失信息请标明未知。

## For a pull request

1. Add one entry in [data/projects.json](data/projects.json). Use a full commit SHA and a repository-relative file path. An optional `timing` path can point directly to the clock implementation.
2. Pick `trials` for a data source integrated into the audit, `report` for an attributed Skydive session, `interface` for a simulation console, `hardware` for hardware-facing controls or `context` for adjacent research. Include an English and a Chinese note on the most important limit.
3. Run the following from the repository root with Python 3.9 or later and commit the generated files.

~~~sh
python3 tools/build.py
python3 tools/build.py --check
python3 tools/audit.py
python3 -m unittest discover -s tests
~~~

The tables between the catalog markers in both READMEs, the SVG and the root HTML are generated. Edit the introductions directly and the interactive template in `tools/lab.html`. Keep new datasets separate and document their units and selection rules in [METHODS.md](METHODS.md). For a deliberate change of source revision, update the digest and mapping, run `python3 tools/audit.py --write`, inspect the diff, rebuild, then run `python3 tools/audit.py --upstream`.

For issues and submissions, link original materials instead of uploading third-party media. The upstream authors retain their rights to their code, recordings and documentation.
