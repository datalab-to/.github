<!--
  README template for model repos (surya, chandra, indra, lift). It gets a reader from landing to a
  first result; longer material goes in docs/. Every datalab.to link carries
  utm_source=gh-<repo>&utm_medium=readme. Delete these comments.
-->

<p align="center">
  <img src="<path to the logo>" alt="Datalab Logo" width="150"/>
</p>
<h1 align="center">Datalab</h1>
<p align="center">
  <strong>State of the art models for document intelligence</strong>
</p>
<p align="center">
  <a href="https://opensource.org/licenses/Apache-2.0"><img src="https://img.shields.io/badge/Code%20License-Apache_2.0-green.svg" alt="Code License"></a>
  <a href="https://www.datalab.to/pricing?utm_source=gh-<repo>&utm_medium=readme"><img src="https://img.shields.io/badge/Model%20License-OpenRAIL--M-blue.svg" alt="Model License"></a>
  <a href="https://www.datalab.to/community?utm_source=gh-<repo>&utm_medium=readme"><img src="https://img.shields.io/badge/Slack-Join%20the%20community-4A154B?logo=slack&logoColor=white" alt="Slack"></a>
  <a href="https://huggingface.co/datalab-to/<model>"><img src="https://img.shields.io/badge/Models-Hugging%20Face-yellow" alt="Models"></a>
</p>
<p align="center">
  <a href="https://www.datalab.to/?utm_source=gh-<repo>&utm_medium=readme"><img src="https://img.shields.io/badge/Homepage-datalab.to-blue" alt="Homepage"></a>
  <a href="https://docs.datalab.to"><img src="https://img.shields.io/badge/Docs-Read%20the%20docs-blue" alt="Docs"></a>
  <a href="https://www.datalab.to/playground?utm_source=gh-<repo>&utm_medium=readme"><img src="https://img.shields.io/badge/Datalab%20Playground-Try%20it-orange" alt="Datalab Playground"></a>
</p>

<hr/>

# <Name>

<One sentence: what it does and where it runs.>

- **<Strength>** - <one line, with a number where there is one>
- <three to six more>

## Try Datalab's Managed Platform

<One short paragraph: when the hosted API is the better choice, and the free tier, with a sign-up
link.>

## Quickstart

```shell
pip install <distribution>
<one command that produces output>
```

<What the first run downloads, and how big it is.>

## Tested versions

<!-- Updated in every release PR that changes them; the same table is in MODEL_CARD.md. Ranges here
match the bounds in pyproject.toml. -->

| | Tested |
|---|---|
| Python | <range> |
| <vLLM image / llama.cpp build / MLX / ONNX Runtime / transformers> | <exact version> |
| Models | Hugging Face `<model>` at `<revision or tag>`, pinned by this version |

## Usage

### Installation

<Extras, from source, platform notes.>

### CLI

<The main commands and options. Long option lists go in docs/.>

### From Python

<The main API, in one or two examples.>

### Output

<The output format, briefly, with a link to the full description.>

## Serving the model yourself

<!-- Models served by vLLM, llama.cpp or MLX only. -->

To run the model on your own server without this package, see
[docs/self-hosting.md](docs/self-hosting.md): tested server commands, the exact prompts, sampling
settings and how to parse the output.

## Benchmarks

<Headline table only, with the benchmark, version and settings.> Full results, throughput and how to
reproduce them: [docs/benchmarks.md](docs/benchmarks.md).

## Troubleshooting

- **<Symptom or error message>.** <Cause and fix.>
- <three to five in total: the problems users actually report>

Something else? Ask in the [Slack community](https://www.datalab.to/community?utm_source=gh-<repo>&utm_medium=readme) or open a [GitHub issue](https://github.com/datalab-to/<repo>/issues).

## License

| Part | Where it comes from | License |
|---|---|---|
| Code (this repository, the `<distribution>` package) | GitHub, PyPI | [Apache 2.0](LICENSE) |
| Model weights | [Hugging Face](https://huggingface.co/datalab-to/<model>) | Modified OpenRAIL-M: [MODEL_LICENSE](MODEL_LICENSE) |

## Commercial usage

<!-- Keep these license terms in step with the License section of the MODEL_CARD.md template.
     Check the funding and revenue threshold against this repo's MODEL_LICENSE: it isn't
     $5M for every model (chandra's is $2M). -->

The code is Apache 2.0. The model weights use a modified OpenRAIL-M license: free for research,
personal use, and startups under $5M in funding or revenue, and not for use that competes with the
Datalab API. To remove the OpenRAIL license requirements, or for broader commercial licensing,
see our [pricing page](https://www.datalab.to/pricing?utm_source=gh-<repo>&utm_medium=readme).

## Citation

```bibtex
<the repo's citation>
```

## Community

Join the [Datalab Slack community](https://www.datalab.to/community?utm_source=gh-<repo>&utm_medium=readme) to ask questions, share what you're building and hear about new releases. Report bugs and request features in [GitHub issues](https://github.com/datalab-to/<repo>/issues).

## Credits

<Open source projects this builds on.>
