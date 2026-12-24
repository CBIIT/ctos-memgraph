#!/usr/bin/env python

import os
from github_workflows import version_func, get_token

DEFAULT_SECRET = "githubMemgraphBuildAccessToken"


def lambda_handler(event, context):

    event["github_token"] = get_token(secret_name=event.get("secret_name", DEFAULT_SECRET))
    version_func(**event)
