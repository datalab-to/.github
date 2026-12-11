---
# Hugging Face card metadata. Delete this comment block and the keys that don't apply.
# license: other + license_name for our modified OpenRAIL-M; license_link points at the Hub repo's LICENSE.
# base_model: add only once it's confirmed which weights training started from, with base_model_relation.
license: other
license_name: datalab-openrail-m
license_link: LICENSE
library_name: <transformers | onnxruntime | ...>
pipeline_tag: <image-text-to-text | image-to-text>
language: [<iso codes the model is evaluated on>]
tags: [ocr, pdf, layout, document-parsing, <...>]
---

<!--
  The model card of https://huggingface.co/datalab-to/<model>. Its source is MODEL_CARD.md in
  https://github.com/datalab-to/<repo>; edit it there. The "Model card" workflow uploads it as README.md.
-->

<p align="center">
  <img src="<path to the logo in the Hub repo>" alt="Datalab Logo" width="150"/>
</p>
<h1 align="center"><Model name and version></h1>
<p align="center">
  <a href="https://github.com/datalab-to/<repo>"><img src="https://img.shields.io/badge/GitHub-<repo>-black?logo=github" alt="GitHub"></a>
  <a href="https://pypi.org/project/<distribution>/"><img src="https://img.shields.io/pypi/v/<distribution>" alt="PyPI"></a>
  <a href="https://www.datalab.to/pricing?utm_source=hf-<model>&utm_medium=model-card"><img src="https://img.shields.io/badge/Model%20License-OpenRAIL--M-blue.svg" alt="Model License"></a>
  <a href="https://www.datalab.to/community?utm_source=hf-<model>&utm_medium=model-card"><img src="https://img.shields.io/badge/Slack-Join%20the%20community-4A154B?logo=slack&logoColor=white" alt="Slack"></a>
</p>

<One paragraph: what the model is (size, type), what one call returns, and what it reads (languages,
tables, math, handwriting).>

<!-- This card is about the weights. The package's README covers everything else; link to it. -->

## Intended use

- **For:** <document types and settings it is good at>.
- **Not for:** <what it isn't good at>. For the hardest documents or large volumes, use the hosted
  [Datalab API](https://www.datalab.to/?utm_source=hf-<model>&utm_medium=model-card).

## Quickstart

The [`<distribution>`](https://github.com/datalab-to/<repo>) package <what it does for you: downloads
the weights, starts a server, parses the output>:

```shell
pip install <distribution>
<one command that produces output>
```

```python
<the shortest Python example that produces output>
```

## Serving the model without the package

<!-- For models served by vLLM, llama.cpp or MLX. Models that only run inside the package (for
example, a pipeline of ONNX models) say so in one sentence instead and drop this section. -->

Any OpenAI-compatible server works. With vLLM:

```bash
<the tested docker run command, with the exact image tag>
```

Send <the message format>, and sample <the sampling settings>. Use these prompts exactly; the model
was trained on them:

| Task | Prompt | Max tokens |
|---|---|---:|
| <task> | `<exact prompt from the package's code>` | <n> |

<How to parse the output, in two or three sentences, and which package function does it.>

The full guide, with every backend, image sizes and parsing:
[Serving <model> yourself](https://github.com/datalab-to/<repo>/blob/<default branch>/docs/self-hosting.md).

## Variants

<!-- Only when the Hub repo holds more than one model. Each variant is a tag; each package version
pins its tags. -->

| Variant | Tag | Download | What it reads |
|---|---|---:|---|
| `<name>` | `<tag>` | <size> | <scope> |

## Tested versions

<!-- The same table as the README's. Update both in the release PR that changes them. -->

| Backend | Tested version |
|---|---|
| <vLLM / llama.cpp / MLX / ONNX Runtime / transformers> | <exact version or image tag> |

<Known incompatibilities and their workaround, with an upstream issue link.>

## Benchmarks

| | Headline | Text | Tables | Layout |
|---|---:|---:|---:|---:|
| <previous version> | | | | |
| **<this version>** | | | | |

<Benchmark name, link, version and settings (DPI, options). Anything the Hub's evaluation results
show that differs from this table, and why.> Full results, throughput and how to reproduce them:
[benchmarks](https://github.com/datalab-to/<repo>/blob/<default branch>/docs/benchmarks.md).

## Model details

- **Architecture:** <family and parameter count>.
- **Training:** <what it was trained to output, at the level we publish>.
- **Fine-tuning:** for help fine-tuning on your own data, or to use our managed training stack,
  email hi@datalab.to.

## License

<!-- Keep these license terms in step with the Commercial usage section of the README template.
     Check the funding and revenue threshold against this repo's MODEL_LICENSE: it isn't
     $5M for every model (chandra's is $2M). -->

The model weights use a modified OpenRAIL-M license ([LICENSE](LICENSE)): free for research,
personal use, and startups under $5M in funding or revenue, and not for use that competes with the
Datalab API. For broader commercial licensing, see our
[pricing page](https://www.datalab.to/pricing?utm_source=hf-<model>&utm_medium=model-card).
The `<distribution>` code is Apache 2.0.

## Citation

```bibtex
<the repo's citation>
```

## Community

Join the [Datalab Slack community](https://www.datalab.to/community?utm_source=hf-<model>&utm_medium=model-card)
for questions and release news. Report bugs in
[GitHub issues](https://github.com/datalab-to/<repo>/issues).
