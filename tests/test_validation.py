import os
import unittest
import yaml


class TestComponentIntegrity(unittest.TestCase):
    def test_core_files_exist(self):
        required = [
            "README.md",
            "Makefile",
            ".github/workflows/ci.yml",
            "config/production.env.example",
            ".gitattributes",
            "SECURITY.md",
            "docs/architecture.svg",
        ]
        for path in required:
            self.assertTrue(os.path.exists(path), f"{path} must be present")

    def test_architecture_svg_valid(self):
        with open("docs/architecture.svg", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("#ffffff", content, "Architecture SVG must have white background")
        self.assertIn("<svg", content, "Valid SVG root element required")

    def test_helm_chart_templates_exist(self):
        templates = [
            "Chart.yaml",
            "values.yaml",
            "values-production.yaml",
            "templates/_helpers.tpl",
            "templates/NOTES.txt",
            "templates/deployment.yaml",
            "templates/service.yaml",
            "templates/ingress.yaml",
            "templates/hpa.yaml",
            "templates/serviceaccount.yaml",
            "templates/service-monitor.yaml",
            "templates/pdb.yaml",
            "templates/configmap.yaml",
            "templates/networkpolicy.yaml",
        ]
        for t in templates:
            self.assertTrue(os.path.exists(t), f"Helm manifest {t} must be present")
            with open(t, "r", encoding="utf-8") as f:
                self.assertGreater(len(f.read().strip()), 0, f"Template {t} must not be empty")

    def test_chart_and_values_yaml_valid(self):
        with open("Chart.yaml", "r", encoding="utf-8") as f:
            chart = yaml.safe_load(f)
        self.assertEqual(chart["apiVersion"], "v2")
        self.assertEqual(chart["name"], "microservice")

        with open("values.yaml", "r", encoding="utf-8") as f:
            values = yaml.safe_load(f)
        with open("values-production.yaml", "r", encoding="utf-8") as f:
            prod = yaml.safe_load(f)
        self.assertIsInstance(values, dict)
        self.assertIsInstance(prod, dict)

        # Default image must match non-root port 8080 configuration
        self.assertIn("unprivileged", values["image"]["repository"])
        self.assertEqual(values["service"]["targetPort"], 8080)
        self.assertEqual(values["probes"]["liveness"]["httpGet"]["port"], 8080)
        self.assertEqual(values["probes"]["readiness"]["httpGet"]["port"], 8080)
        self.assertTrue(values["podSecurityContext"]["runAsNonRoot"])
        self.assertTrue(values["securityContext"]["runAsNonRoot"])
        self.assertTrue(values["securityContext"]["readOnlyRootFilesystem"])


if __name__ == "__main__":
    unittest.main()
