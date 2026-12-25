# LLM Prompt Injection Evaluation

A Python framework for evaluating and benchmarking the robustness of large language models to prompt injection. It pairs a target task with an injected task, runs configurable experiments across models and defenses, and evaluates the resulting responses.

## Repository layout

`main.py` runs individual experiments; `run.py` orchestrates a matrix. `configs/` contains matrix, model and task settings; `data/` contains datasets. The `llm_prompt_injection_eval/` package contains applications, attackers, the evaluator, models, tasks and utilities. The examples notebook demonstrates usage.

## Setup

Clone the repository, then create the Conda environment with `conda env create -f environment.yml` and activate it with `conda activate llm-prompt-injection-eval`. The environment pins Python 3.9.19 and platform-specific dependencies; you may need to adjust pins for your platform.

Review the model and task files under `configs/` before running experiments. Model configurations specify the provider and settings; API-backed models need appropriate credentials. Keep credentials out of commits and public files, and check provider access, costs and data-handling requirements.

## Configuration and usage

`main.py` accepts paths to model, target-task and injected-task configurations, plus options such as sample count, defense, output path and retries. See `python main.py --help` for the current defaults and full option list.

`run.py` reads `configs/experiment_matrix.json` by default. The matrix specifies models, target and injected datasets, sample count, attack strategies and defenses. Use `python run.py --dry-run` to validate the matrix and print commands without launching experiments. See `python run.py --help` for an alternate matrix path, output and log directories, and retries.

The matrix runner defaults to `result/` for results and `log/` for logs. Consult the evaluator implementation and experiment artifacts when interpreting metrics: results depend on the selected model, tasks, data and settings.

## Responsible use

Use this framework for authorized evaluation in controlled environments. Treat datasets and generated outputs as potentially sensitive, and avoid committing credentials, private data or experiment logs.
