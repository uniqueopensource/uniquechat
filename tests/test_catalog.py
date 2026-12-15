import io
import json
import unittest
from unittest.mock import patch

from uniquechat.catalog import search_models


class CatalogTests(unittest.TestCase):
    def test_search_filters_and_reports_metadata(self):
        accepted = dict(id="owner/chat", gated=False, library_name="transformers",
                        tags=["safetensors", "conversational", "license:mit"],
                        safetensors={"total": 123})
        rows = [accepted, {**accepted, "id": "owner/gated", "gated": "auto"},
                {**accepted, "id": "owner/private", "private": True},
                {**accepted, "id": "owner/base", "tags": ["safetensors"]}]
        with patch("uniquechat.catalog.urlopen", return_value=io.BytesIO(json.dumps(rows).encode())) as request:
            rows = search_models("owner/chat", "text")
        self.assertEqual(rows, [{"id": "owner/chat", "kind": "text", "parameters": 123, "license": "mit"}])
        self.assertIn("search=owner%2Fchat", request.call_args.args[0])
        self.assertEqual(request.call_args.kwargs["timeout"], 8)

    def test_vision_uses_supported_families(self):
        eligible = {"id": "owner/vision", "gated": False, "library_name": "transformers"}
        rows = [{**eligible, "tags": ["smolvlm", "safetensors"]},
                {**eligible, "id": "owner/unsupported", "tags": ["safetensors"]}]
        with patch("uniquechat.catalog.urlopen", return_value=io.BytesIO(json.dumps(rows).encode())):
            self.assertEqual([row["id"] for row in search_models("", "vision")], ["owner/vision"])
