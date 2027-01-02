<div align="center">

<h1>UniqueChat</h1>

**Chat with Hugging Face models on your own computer.**

Attach images and text files, and work offline after the first download.

[Website](https://uniqueoss.com) · [Releases](https://github.com/uniqueopensource/uniquechat/releases) · [Issues](https://github.com/uniqueopensource/uniquechat/issues)

[![PyPI version](https://img.shields.io/pypi/v/uniquechat?logo=pypi&logoColor=white&label=PyPI&color=3775A9)](https://pypi.org/project/uniquechat/)
[![Docker pulls](https://img.shields.io/docker/pulls/uniqueoss/uniquechat?logo=docker&logoColor=white&label=docker%20pulls&color=2496ED)](https://hub.docker.com/r/uniqueoss/uniquechat)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/uniqueopensource/uniquechat/blob/main/UniqueChat.ipynb)
[![Launch Jupyter](https://img.shields.io/badge/Jupyter-launch-F37626?logo=jupyter&logoColor=white)](https://mybinder.org/v2/gh/uniqueopensource/uniquechat/main?urlpath=lab%2Ftree%2FUniqueChat.ipynb)
[![Open in VS Code](https://img.shields.io/badge/VS_Code-open-007ACC)](https://vscode.dev/github/uniqueopensource/uniquechat/blob/main/UniqueChat.ipynb)
[![GitHub stars](https://img.shields.io/github/stars/uniqueopensource/uniquechat?logo=github&label=stars&color=F5B301)](https://github.com/uniqueopensource/uniquechat/stargazers)
[![License](https://img.shields.io/badge/license-MIT-2EA44F)](LICENSE)

</div>

**Windows (PowerShell)**

```powershell
irm https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/install.ps1 | iex
```

**Windows (Command Prompt)**

```bat
powershell -ExecutionPolicy ByPass -c "irm https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/install.ps1 | iex"
```

**macOS and Linux (Terminal)**

```sh
curl -fsSL https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/install.sh | sh
```

Works on a computer without Node.js or Python. Everything it needs comes along. Run it again any time to update.

Then run it. If the command is not found, open a new terminal window first.

```sh
uniquechat
```

## Full-page chat and sharing

[Open full-page UniqueChat](https://unique50101-uniquechat.static.hf.space/index.html) · [Duplicate the Space](https://huggingface.co/spaces/unique50101/UniqueChat) · [Python interface documentation](https://github.com/uniqueopensource/unique-interface#readme)

[Share feedback on the browser demo](https://huggingface.co/spaces/unique50101/UniqueChat/discussions/1), especially on first model load.

Press Enter to send. The full-page composer supports Shift+Enter for a new line. The hosted demo runs in each visitor's browser. Its updated model-picker source is in [demo/huggingface](demo/huggingface). The hosted Space is deployed separately. Duplicate the Space and choose Private for restricted access. In the notebook, use `%pip -q install --upgrade unique-interface` to get the compact chat interface.

## Run the notebook

Open the notebook and run all cells. Once the model loads, type into the black-and-white Unique chat panel. Send, retry the last reply, or clear the conversation. The first model download needs internet. The Jupyter badge launches Binder, a public hosted service. For local files, download [UniqueChat.ipynb](https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/UniqueChat.ipynb) and open it in local JupyterLab. The VS Code badge opens the notebook editor. Select a Python kernel or open the notebook in desktop VS Code to execute it.

Install the notebook extra with `python -m pip install "uniquechat[notebook]"`. In a Python notebook, run:

```python
from uniquechat.notebook import launch_chat

panel = launch_chat()
```

The interface is provided by [Unique Interface](https://github.com/uniqueopensource/unique-interface). The original [cell-based example](https://github.com/uniqueopensource/uniquechat/blob/main/Quickstart.ipynb) is also available.

Choose a Hugging Face model in your browser, attach a file, and chat on your computer. **Once the package and model files are downloaded, the AI can work without internet.**

![Illustrated walkthrough of running the Python script, selecting a model, loading it, and chatting locally](https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/docs/quickstart.gif)

The animation illustrates the interaction with an example reply. An offline copy is included in `docs/quickstart.gif`.

## Run with Docker

Run this command and open `http://127.0.0.1:7860` in Chrome. The named volume keeps downloaded models between runs.

```shell
docker run --rm -p 127.0.0.1:7860:7860 -v uniquechat-models:/cache uniqueoss/uniquechat:0.1.1
```

## Run it

Use Python 3.10–3.13 in a virtual environment. From an extracted source checkout, install with `python -m pip install .`. For a downloaded wheel, use `python -m pip install uniquechat-0.1.0-py3-none-any.whl`. After publication on PyPI, the install command is `python -m pip install uniquechat`.

Save this as `chat.py` and run `python chat.py`:

```python
from uniquechat import launch
launch()
```

No model is selected by default. Search Hugging Face by model name or publisher, filter for text or image chat, and select a result or starter in the dropdown. Click **Download & load model** to start; models already in the local cache can be loaded directly. The catalog shows public, non-gated candidates; the loader checks compatibility and chat-template support. Model licenses and memory requirements vary. The first load needs internet for any missing files and can take several minutes. The chat opens when the model is ready. Type a question, or use the **+** button and then send your prompt. Choose **＋ New chat** to start again or switch models. Previous chats appear in the sidebar, saved with their attachments in this browser on this device. Stop the local server with Ctrl+C.

| Starter model | Inputs | Approximate weight download |
| --- | --- | --- |
| HuggingFaceTB/SmolLM2-135M-Instruct | Text and UTF-8 documents | 270 MB |
| HuggingFaceTB/SmolVLM-256M-Instruct | Text, UTF-8 documents and images | 510 MB |

Text files can be TXT, Markdown, CSV or JSON. Supported images are PNG, JPEG and WebP. Attach up to three files per message. Text files must fit the model's context window, even when smaller than the 32 KiB upload limit. Images are limited to 8 MiB and 16 megapixels each. Model weights, installed dependencies and runtime memory have separate space requirements.

## Run offline

Download a model by loading it once while online. On the same computer, using the same Hugging Face cache, run:

```python
from uniquechat import launch
launch(offline=True)
```

Choose your downloaded model from **Local cache**, or enter its exact ID. Hub search is disabled offline. Offline mode loads model files from the cache and reports missing files. Chat generation runs on your CPU or available CUDA GPU. Prompts and attachments are processed on your computer. The browser connects to a loopback server. The first package installation and model download require internet unless their files have already been supplied locally.

## Skip the picker

```python
from uniquechat import launch
launch("HuggingFaceTB/SmolVLM-256M-Instruct")
```

From a terminal, use `uniquechat` or `uniquechat --offline HuggingFaceTB/SmolLM2-135M-Instruct`. You can enter other Transformers causal chat model IDs with built-in chat templates and safetensors weights. Image chat support targets Idefics3 and SmolVLM. Custom model code, GGUF files and image generation models are outside this version's scope.

## Maintainer release

In PyPI, register or update the Trusted Publisher for `uniquechat` to use GitHub owner `uniqueopensource`, repository `uniquechat`, workflow `release.yml`, and environment `pypi`. Push a version tag matching the package metadata, such as `v0.1.0`. The workflow builds the wheel and source archive, installs the wheel, generates a reply with both starter models using cached weights, uploads to PyPI, and attaches the distributions to a GitHub Release. Manual workflow runs verify the package without publishing.

<!-- CONTRIBUTORS:START -->
<h2>Contributors <a href="https://github.com/uniqueopensource/uniquechat/graphs/contributors"><img src="https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/.github/contributors/count.svg" alt="3" height="20" align="top"/></a></h2>
<p>
  <a href="https://github.com/KPhanindraReddy" title="KPhanindraReddy"><img src="https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/.github/contributors/kphanindrareddy.svg" width="40" height="40" alt="KPhanindraReddy"/></a>
  <a href="https://github.com/claude" title="claude"><img src="https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/.github/contributors/claude.svg" width="40" height="40" alt="claude"/></a>
  <a href="https://github.com/durgeshmatam" title="durgeshmatam"><img src="https://raw.githubusercontent.com/uniqueopensource/uniquechat/main/.github/contributors/durgeshmatam.svg" width="40" height="40" alt="durgeshmatam"/></a>
</p>
<!-- CONTRIBUTORS:END -->
