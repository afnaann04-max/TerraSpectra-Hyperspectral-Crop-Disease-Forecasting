import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class TestResearchDocumentation(unittest.TestCase):
    """Check that essential TerraSpectra research documents are available."""

    REQUIRED_DOCUMENTS = [
        "docs/CONSOLIDATED_DATASET_SUITABILITY_COMPARISON.md",
        "docs/FINAL_EXPERIMENTAL_DESIGN.md",
        "research/SWIR/SWIR_DATASET_ACCESS_INVESTIGATION_2026-11-26.md",
    ]

    def test_required_documents_exist_and_are_not_empty(self):
        for relative_path in self.REQUIRED_DOCUMENTS:
            with self.subTest(document=relative_path):
                document = PROJECT_ROOT / relative_path
                self.assertTrue(document.is_file(),
                                f"Missing research document: {relative_path}")
                self.assertGreater(document.stat().st_size, 0,
                                   f"Research document is empty: {relative_path}")


if __name__ == "__main__":
    unittest.main()
