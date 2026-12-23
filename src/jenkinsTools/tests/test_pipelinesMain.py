import sys
import urllib3
import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
from requests.exceptions import ConnectionError

from PySide6.QtWidgets import QApplication, QDialog

# Get the parent directory of the current file and add it to sys.path
parent_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(parent_dir))

from ux.pipelinesMain import pipelinesDialog
from JenkinsTools.CreateJenkinsPipeline import CreateJenkinsPipeline
from JenkinsTools.RunJenkinsPipeline import RunJenkinsPipeline


class TestJenkinsIntegration(unittest.TestCase):
    def setUp(self):
        # Use the already running application instance instead of creating a new one.
        app = QApplication.instance()
        if app:
            self.app = app
        else:
            # Fallback for standalone runs where no instance exists yet.
            self.app = QApplication(sys.argv)

        self.dialog = pipelinesDialog()

    def tearDown(self):
        # Safely delete the dialog created for this test.
        if hasattr(self, 'dialog'):
            self.dialog.deleteLater()
            del self.dialog

    @patch('JenkinsTools.CreateJenkinsPipeline.CreateJenkinsPipeline.create_jenkins_pipeline')
    def test_create_action_with_mocked_connection(self, mock_create_pipeline):
        # Set up the mock response
        mock_create_pipeline.return_value = {'crumbIssuer': {'crumb': 'fake-crumb'}}

        # Configure your dialog fields
        self.dialog.ui.UrlLineEdit.setText("http://jenkins")
        self.dialog.ui.UsernameLineEdit.setText("user")
        self.dialog.ui.tokenLineEdit.setText("token")
        self.dialog.ui.jobNameLineEdit.setText("test_job")
        self.dialog.ui.repoLineEdit.setText("http://repo")
        self.dialog.ui.branchLineEdit.setText("main")
        self.dialog.ui.jenkinsfileLineEdit.setText("Jenkinsfile")
        self.dialog.ui.credsIdLineEdit.setText("creds")
        self.dialog.ui.descriptionLineEdit.setText("Description")

        # Run the action
        self.dialog.runAction()
        mock_create_pipeline.assert_called_once()

    def test_create_action_with_empty_required_fields(self):
        # Configure your dialog fields with empty required fields
        self.dialog.ui.UrlLineEdit.setText("")
        self.dialog.ui.UsernameLineEdit.setText("user")
        self.dialog.ui.tokenLineEdit.setText("token")

        with self.assertRaises(ValueError):
            self.dialog.runAction()

    def test_run_action_with_empty_job_field(self):
        # Configure your dialog fields with an empty job field
        self.dialog.ui.UrlLineEdit.setText("http://jenkins")
        self.dialog.ui.UsernameLineEdit.setText("user")
        self.dialog.ui.tokenLineEdit.setText("token")
        self.dialog.ui.JobNameLineEdit_1.setText("")
        self.dialog.ui.jobNameLineEdit_3.setText("test_job")

        with self.assertRaises(AttributeError):
            self.dialog.runAction()

if __name__ == '__main__':
    unittest.main()

