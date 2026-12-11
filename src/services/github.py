import httpx
import main

# This file talks to GitHub. main.py should not know HOW issues are fetched.

/repos/{owner}/{repo}/issues/{issue_number}