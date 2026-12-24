#!/usr/bin/env python

import requests
import boto3
from get_github_version import version_func


def lambda_handler(event, context):
	version_func(**event)

