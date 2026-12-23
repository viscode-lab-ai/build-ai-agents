# Models

No model files are stored here, because they are several GB in size.
Ollama downloads the model for you and keeps it in its own folder
(`~/.ollama/models` by default), so you do not need to put anything here.

| Model | Download size | Best for | Link |
|---|---|---|---|
| `qwen3.5:4b` (used in the video) | about 3 to 4 GB | Most Macs | [ollama.com/library/qwen3.5:4b](https://ollama.com/library/qwen3.5:4b) |
| `qwen3.5:2b` (smaller, not tested in the video) | about 3 GB | Macs with 8 GB memory | [ollama.com/library/qwen3.5:2b](https://ollama.com/library/qwen3.5:2b) |

Download the model with one command:

```bash
ollama pull qwen3.5:4b
```

To use a different model, pull it, then change the `MODEL` line in `agent.py`.
The model must support **tools**. You can find such models at
[ollama.com/search?c=tools](https://ollama.com/search?c=tools).

The Qwen3.5 model is made by the Qwen team and has its own licence (Apache 2.0).
See the [original model page](https://huggingface.co/Qwen/Qwen3.5-4B).
