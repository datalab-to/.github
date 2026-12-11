<!--
  Template for docs/self-hosting.md in repos whose model is served by vLLM, llama.cpp or MLX.
  Take every prompt, size and sampling setting from the package's code, not from the Hub's
  auto-generated "Use this model" snippets. Keep only backends tested with these weights.
  Run every command before publishing. Delete this comment.
-->

# Serving <model> yourself

The `<distribution>` package <starts and talks to an inference server> for you. This page is for
running the model without it: your own <vLLM, llama.cpp or MLX> server, called from your own code.
Everything here matches what `<distribution>` sends; the source is `<path to the inference code>`.

Weights: [`datalab-to/<model>`](https://huggingface.co/datalab-to/<model>) <format, and which
server uses it>.

## Tested versions

| Backend | Tested version | Notes |
|---|---|---|
| vLLM | `vllm/vllm-openai:<tag>` | <known issues with newer images, and the workaround> |
| llama.cpp | `<build>` | |
| MLX | `mlx-vlm==<version>` | |

## Start a server

### vLLM (NVIDIA GPU)

```bash
<the exact docker run command>
```

<Which flags matter and why: context length, image size limits, what not to pass.>

### llama.cpp (CPU, Apple Silicon, CUDA)

```bash
<download and llama-server commands>
```

### MLX (Apple Silicon)

```bash
<install and server commands>
```

## Send a request

<Message format: roles, image before or after the prompt, chat template.>

```python
<a complete OpenAI-client example that runs against the server above>
```

### Prompts

Use these strings exactly, as the package sends them. The model was trained on them, and other
wording gives worse output.

| Task | Prompt | Max tokens |
|---|---|---:|
| <task> | `<prompt>` | <n> |

### Images and sampling

- **Resolution:** <DPI for PDF pages, maximum size, rounding>.
- **Sampling:** <temperature, top_p, and the package's retry behavior>.
- **Structured output:** <JSON schema or grammar, where the package uses one>.

## Parse the output

<The raw output format, with a short example, and the coordinate system.>

<Which package functions parse it, and that installing the package for parsing alone is fine if it
has no heavy dependencies.>
