from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from research import ndl_ocr_probe


class NdlOcrProbeTests(unittest.TestCase):
    def test_extract_records_handles_lists_and_common_wrappers(self) -> None:
        self.assertEqual(
            ndl_ocr_probe.extract_records([{"page": 1}, "text"]),
            [{"page": 1}, {"value": "text"}],
        )
        self.assertEqual(
            ndl_ocr_probe.extract_records({"pages": [{"page": 2}]}),
            [{"page": 2}],
        )
        self.assertEqual(
            ndl_ocr_probe.extract_records({"page": 3}),
            [{"page": 3}],
        )

    def test_page_search_url_encodes_chinese_term_and_pid(self) -> None:
        url = ndl_ocr_probe.build_page_search_url("2574129", "貴登天門")
        self.assertTrue(url.startswith("https://lab.ndl.go.jp/dl/api/page/search?"))
        self.assertIn("f-book=2574129", url)
        self.assertIn("q-contents=", url)
        self.assertIn("size=100", url)
        self.assertNotIn("貴登天門", url)

    def test_metadata_only_does_not_request_ocr_or_page_search(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            with patch.object(ndl_ocr_probe, "save_json", return_value={"pid": "2574127"}) as save:
                with patch.object(ndl_ocr_probe.time, "sleep") as sleep:
                    ndl_ocr_probe.probe(
                        "2574127", output, [], ["四大吉時"], True, False
                    )
            save.assert_called_once()
            self.assertIn("/book/2574127", save.call_args.args[0])
            sleep.assert_not_called()

    def test_skip_ocr_allows_targeted_page_search(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            with patch.object(ndl_ocr_probe, "save_json", return_value={"hits": []}) as save:
                with patch.object(ndl_ocr_probe.time, "sleep"):
                    ndl_ocr_probe.probe(
                        "2574128", output, [], ["宜忌"], False, True
                    )
            self.assertEqual(save.call_count, 2)
            self.assertIn("/book/2574128", save.call_args_list[0].args[0])
            self.assertIn("/page/search?", save.call_args_list[1].args[0])
            self.assertTrue((output / "2574128-metadata.json").exists())

    def test_unreviewed_pid_is_rejected_before_network_access(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(ndl_ocr_probe, "save_json") as save:
                with self.assertRaises(SystemExit):
                    ndl_ocr_probe.probe(
                        "9999999", Path(folder), [], [], True, False
                    )
            save.assert_not_called()


if __name__ == "__main__":
    unittest.main()
