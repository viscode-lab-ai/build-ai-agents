# Models

No model files are stored here, because they are several GB in size.
Ollama downloads the model for you and keeps it in its own folder, so you do not
need to put anything here.

| Model | Download size | Link |
|---|---|---|
| `qwen3.5:4b` (used in the video) | about 3 to 4 GB | [ollama.com/library/qwen3.5:4b](https://ollama.com/library/qwen3.5:4b) |

This is the same model as in Episode 1. If you already have it, do not download it again.
If you do not have it yet, use one command:

```bash
ollama pull qwen3.5:4b
```

To use a different model, pull it, then change the `MODEL` line in `agent.py`.
The model must support **tools**. You can find such models at
[ollama.com/search?c=tools](https://ollama.com/search?c=tools).

The Qwen3.5 model is made by the Qwen team and has its own licence (Apache 2.0).
See the [original model page](https://huggingface.co/Qwen/Qwen3.5-4B).
