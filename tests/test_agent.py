import json
import tempfile
import unittest
from pathlib import Path
from agent import generate_pack, load_profile, validate_public_url, AgentError

class WorkflowTests(unittest.TestCase):
    def test_offline_workflow_and_artifacts(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_pack(load_profile(), demo=True, output_dir=tmp)
            self.assertEqual([x['stage'] for x in result['log']], ['planner','researcher','writer','reviewer'])
            self.assertEqual(result['checks']['missing_sections'], [])
            self.assertTrue(result['checks']['requires_human_approval'])
            for name in ('weekly_content_pack.md','planner.md','researcher.md','reviewer_report.md','tool_calls.json','evidence.json'):
                self.assertTrue((Path(tmp)/name).is_file())
            self.assertEqual(len(json.loads((Path(tmp)/'tool_calls.json').read_text())),4)
    def test_private_urls_rejected(self):
        for url in ('http://example.com','https://localhost','https://127.0.0.1','file:///etc/passwd'):
            with self.assertRaises(AgentError): validate_public_url(url)
if __name__ == '__main__': unittest.main()
