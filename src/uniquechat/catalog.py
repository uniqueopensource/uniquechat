"""Discover public local-chat candidates without downloading model files."""
import json
import re
from urllib.parse import urlencode
from urllib.request import urlopen

MODEL_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*")
PIPELINES = {"text": "text-generation", "vision": "image-text-to-text"}
EXPAND = ("gated", "private", "disabled", "tags", "config", "safetensors", "library_name")


def search_models(query, kind):
    """Return up to 30 matching models, never using a saved Hugging Face token."""
    if not isinstance(query, str) or len(query) > 120 or kind not in PIPELINES:
        raise ValueError("Enter a model name of up to 120 characters and select a model type.")
    params = [("pipeline_tag", PIPELINES[kind]), ("sort", "downloads"),
              ("direction", "-1"), ("limit", 100)]
    if query.strip():
        params.append(("search", query.strip()))
    params.extend(("expand", field) for field in EXPAND)
    with urlopen("https://huggingface.co/api/models?" + urlencode(params), timeout=8) as response:
        models = json.loads(response.read(2_000_001))
    results = []
    for item in models:
        repo = item.get("id", "")
        tags = item.get("tags") or []
        if (not MODEL_ID.fullmatch(repo) or item.get("gated") is not False
                or item.get("private") or item.get("disabled")
                or item.get("library_name") != "transformers"
                or not (item.get("safetensors") or "safetensors" in tags)):
            continue
        if kind == "vision" and not ({"smolvlm", "idefics3"} & set(tags)):
            continue
        if kind == "text" and "conversational" not in tags:
            continue
        size = (item.get("safetensors") or {}).get("total")
        results.append({"id": repo, "kind": kind,
                        "parameters": size if isinstance(size, int) and size > 0 else None,
                        "license": next((t[8:] for t in tags if t.startswith("license:")), None)})
        if len(results) == 30:
            break
    return results


def cached_models():
    from huggingface_hub import scan_cache_dir
    from huggingface_hub.errors import CacheNotFound
    try:
        cache = scan_cache_dir()
    except (CacheNotFound, OSError):
        return []
    return sorted(repo.repo_id for repo in cache.repos if repo.repo_type == "model"
                  and MODEL_ID.fullmatch(repo.repo_id)
                  and any(any(f.file_name.endswith(".safetensors") for f in revision.files)
                          for revision in repo.revisions))
