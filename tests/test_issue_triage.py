"""Replay issue events against the Python embedded in issue-triage.yml, without calling GitHub."""

import json
import unittest
from pathlib import Path
from subprocess import CompletedProcess
from textwrap import dedent
from unittest.mock import mock_open, patch

WORKFLOW = Path(__file__).resolve().parents[1] / ".github/workflows/issue-triage.yml"
SCRIPT = dedent(
    WORKFLOW.read_text().split("python3 - <<'PY'\n")[1].split("\n          PY\n")[0]
)
REPORT = """### What kind of bug is it?
Wrong or poor-quality output
### Command or code
```shell
surya_ocr sample.png
```
### Sample input
sample.png
### Raw output
{}
### Anything else?
_No response_
"""


def triage(output, before=None, report=REPORT):
    issue = {
        "number": 1,
        "state": "open",
        "user": {"login": "reporter", "type": "User"},
        "body": report.format(output),
        "labels": [],
    }
    event = {"action": "opened", "issue": issue}
    if before is not None:
        issue["labels"] = [{"name": "needs-info"}]
        event.update(action="edited", changes={"body": {"from": report.format(before)}})
    writes = []

    def github(args, **kwargs):
        if args[2] == "-X":
            writes.append(args[3:])
            return CompletedProcess(args, 0, "")
        if args[2] == "--paginate":
            return CompletedProcess(args, 0, "needs-info\n")
        return CompletedProcess(args, 0, json.dumps(issue))

    env = {
        "GITHUB_EVENT_PATH": "event.json",
        "GH_REPO": "example/repo",
        "EVENT": "issues",
    }
    with (
        patch.dict("os.environ", env),
        patch("builtins.open", mock_open(read_data=json.dumps(event))),
        patch("subprocess.run", side_effect=github),
        patch("builtins.print"),
    ):
        exec(SCRIPT, {})  # noqa: S102 - run the local workflow code with a mocked GitHub API
    return writes


class TriageTest(unittest.TestCase):
    def test_heading_inside_output(self):
        # surya#602 starts its fenced output with a Markdown heading.
        for output in (
            "```text\n### Model: surya\nresult\n```",
            "```text\n### Anything else?\n```",
            "```text\n### Anything else?\n```python\nresult\n```",
            "```text\n    ```\n### Model: surya\nresult\n```",
            "```text\n### Command or code\n```shell\nexample\n```",
            "~~~text\r\n### Model: surya\r\nresult\r\n~~~~",
            "````text\n```\n### Sample input\nnone\n````",
        ):
            with self.subTest(output=output):
                self.assertEqual(triage(output), [])

    def test_later_fields_survive_markdown_in_earlier_answers(self):
        for description in ("```python\nexample", "- ```python\n  example\n  ```"):
            report = REPORT.replace(
                "### Command", f"### What happened?\n{description}\n### Command"
            )
            with self.subTest(description=description):
                self.assertEqual(triage("```text\nresult\n```", report=report), [])
        report = REPORT.replace(
            "surya_ocr sample.png", "```bash\nsurya_ocr sample.png\n```"
        )
        self.assertEqual(triage("```text\nresult\n```", report=report), [])

        for tag in ("json", ""):
            with self.subTest(tag=tag):
                fenced_sample = report.replace(
                    "\nsample.png\n", f"\n```{tag}\n[1,2]\n```\n"
                )
                self.assertEqual(
                    triage("```text\nresult\n```", report=fenced_sample), []
                )

    def test_unclosed_output_before_fenced_notes(self):
        for notes in (
            "```python\nexample\n```",
            "Example:\n\n```python\nexample\n```",
            "  ```python\n  example\n  ```",
        ):
            with self.subTest(notes=notes):
                report = REPORT.replace("_No response_", notes)
                self.assertEqual(
                    triage("```text\nn/a", before="none", report=report), []
                )

    def test_fenced_field_name_is_data(self):
        report = REPORT.replace("surya_ocr sample.png", "### Sample input\nexample")
        self.assertEqual(triage("result", report=report), [])

    def test_missing_output_still_prompts(self):
        for output in (
            "",
            "```text\n```",
            "~~~\nn/a\n~~~",
            "_No response_",
            "```text\nn/a",
            "````text\n```text\nn/a\n```\n````",
            "```text\n```text\nn/a\n```\n```",
        ):
            with self.subTest(output=output):
                self.assertEqual(triage(output, before="none"), [])
                labels, comment = triage(output)
                self.assertIn("labels[]=needs-info", labels)
                self.assertIn("**Raw output**", comment[-1])

    def test_edit_fills_missing_output(self):
        output = "```text\n### Model: surya\nresult\n```"
        self.assertEqual(
            triage(output, before="none"),
            [["DELETE", "repos/example/repo/issues/1/labels/needs-info"]],
        )
        self.assertEqual(triage(output, before=output), [])
