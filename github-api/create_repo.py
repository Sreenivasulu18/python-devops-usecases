"""
This Scripts creates a GitHub repository using the GitHub API
It requires a personal access token with the necessary permissions.
"""

import requests 
import json
from dotenv import dotenv_values 

# import sys

config = dotenv_values(r".env")
# print(config.get("github_token"))
# sys.exit(0) 

# Configuration
github_token = config.get('github_token')
user_name = 'sreenivasulu18'
repo_name = 'terraform-python-ec2'
description = 'This repo is to discusss about python usecases'

# GitHub API URL for creating repository in my account
url = f'https://api.github.com/user/repos'

# header and payload 
headers = {
    'Authorization': f'token {github_token}',
    'Accept': 'application/vnd.github+json',
}

# this is the the data we are sending to create the repo 
payload = {
    'name': repo_name,
    'description': description,
    'private': False # Set to true if you want to create a private repository 
}

# make the request to create a repository
response = requests.post(url, headers=headers, data=json.dumps(payload))

# Check the response 
if response.status_code == 201: # 210, created. it means SUCCESS
    print(f'Repoitory {repo_name} created successfully within {user_name}.')
    print(f'Repository URL: {response.json()["html_url"]}')
else:
    print(f'Failed to create repository in {user_name}. Status code: {response.status_code}')
    print(f'Response: {response.text}')
