#!/usr/bin/env python

import os
from twistlock import version_func


def lambda_handler(event, context):
	version_func(
        secret_name=os.environ.get("TWISTLOCK_SECRET", ""),
        repo_name=event['repo_name'],
        repo_substr=event['repo_substr']
    )

